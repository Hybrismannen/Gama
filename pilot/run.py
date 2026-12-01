"""Municipal capacity pilot. Public aggregate context, synthetic behaviours only."""
import argparse,csv,hashlib,json,math,shutil,subprocess,sys
import xml.etree.ElementTree as ET
from pathlib import Path
from runtime.reference import metric_value,FIELDS
from runtime.engine_gate import run_engine

ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def get_config():return json.loads((ROOT/"pilot/source.json").read_text())
def select_boundary(path,cfg):
    if sha(path)!=cfg["boundary"]["sha256"]:raise ValueError("boundary checksum mismatch")
    d=json.loads(path.read_text())
    if d["type"]!="FeatureCollection" or len(d["features"])!=290:raise ValueError("ADM2 identity/count mismatch")
    fs=[f for f in d["features"] if f["properties"]["shapeName"].strip().casefold() in ("uppsala","uppsala kommun")]
    if len(fs)!=1 or fs[0]["geometry"]["type"] not in ("Polygon","MultiPolygon"):raise ValueError("Uppsala geometry missing/ambiguous")
    return fs[0]
def build_plan(w,cfg):
    a=cfg["assumptions"];plan=ET.Element("Experiment_plan");cases=[]
    for p in a["probabilities"]:
        for cap in a["capacities"]:
            for seed in a["seeds"]:
                k={"id":str(len(cases)),"probability":p,"capacity":cap,"seed":seed}
                cases.append(k)
                s=ET.SubElement(plan,"Simulation",experiment="service",finalStep=str(a["steps"]),id=k["id"],seed=str(seed),sourcePath="/work/service_capacity.gaml")
                ps=ET.SubElement(s,"Parameters")
                for name,var,typ,val in [("Population","population","INT",a["agents"]),("Capacity","capacity","INT",cap),("Demand probability","demand_probability","FLOAT",p)]:
                    ET.SubElement(ps,"Parameter",name=name,var=var,type=typ,value=str(val))
                outs=ET.SubElement(s,"Outputs")
                for i,field in enumerate(FIELDS):ET.SubElement(outs,"Output",name=field,framerate="1",id=str(i))
    ET.ElementTree(plan).write(w/"plan.xml",encoding="utf-8",xml_declaration=True)
    (w/"cases.json").write_text(json.dumps(cases,indent=2)+"\n")
    return cases
def parse(w,cfg,cases):
    a=cfg["assumptions"];rows=[]
    for k in cases:
        fs=list((w/"raw").rglob("simulation-outputs"+k["id"]+".xml"))
        if len(fs)!=1:raise ValueError("missing/duplicate case "+k["id"])
        steps=ET.parse(fs[0]).getroot().findall(".//Step")
        if len(steps)!=a["steps"]:raise ValueError("incorrect step count")
        prev_req=prev_served=0
        for n,s in enumerate(steps):
            vals={v.attrib["name"]:metric_value(v) for v in s.findall("Variable") if v.attrib["name"] in FIELDS}
            if set(vals)!=set(FIELDS) or min(vals.values())<0 or vals["requested"]>a["agents"] or vals["served"]>k["capacity"]:raise ValueError("metric constraint")
            if vals["total_requests"]-vals["total_served"]!=vals["backlog"]:raise ValueError("stock-flow balance")
            if n and (vals["total_requests"]-prev_req!=vals["requested"] or vals["total_served"]-prev_served!=vals["served"]):raise ValueError("cumulative delta")
            prev_req,prev_served=vals["total_requests"],vals["total_served"]
            rows.append({**k,"step":n,**vals})
    with (w/"metrics.csv").open("w",newline="") as s:
        writer=csv.DictWriter(s,fieldnames=["id","probability","capacity","seed","step",*FIELDS]);writer.writeheader();writer.writerows(rows)
    finals=[r for r in rows if r["step"]==a["steps"]-1]
    # Compare capacity alternatives within each seed/demand when demand paths match.
    checks=0
    for p in a["probabilities"]:
        for seed in a["seeds"]:
            g=sorted([r for r in finals if r["probability"]==p and r["seed"]==seed],key=lambda r:r["capacity"])
            if len(g)!=len(a["capacities"]):raise ValueError("missing sensitivity cell")
            if len({r["total_requests"] for r in g})==1:
                if any(x["backlog"]<y["backlog"] for x,y in zip(g,g[1:])):raise ValueError("capacity monotonicity")
                checks+=1
    return {"runs":len(cases),"records":len(rows),"paired_capacity_checks":checks,"pairing_total":len(a["probabilities"])*len(a["seeds"])}
def main():
    p=argparse.ArgumentParser();p.add_argument("--boundary",type=Path,required=True);p.add_argument("--work",type=Path,required=True);args=p.parse_args()
    w=args.work.resolve();w.mkdir(parents=True,exist_ok=False)
    cfg=get_config();feature=select_boundary(args.boundary,cfg)
    feature["properties"].update({"municipality_code":cfg["municipality_code"],"population_context_2025":cfg["population"],"geometry_vintage":2017,"role":"CARTOGRAPHIC_CONTEXT_ONLY"})
    (w/"uppsala-context.geojson").write_text(json.dumps({"type":"FeatureCollection","features":[feature]},ensure_ascii=False)+"\n")
    shutil.copyfile(ROOT/"pilot/source.json",w/"source.json");shutil.copyfile(ROOT/"models/service_capacity.gaml",w/"service_capacity.gaml")
    cases=build_plan(w,cfg);pin=json.loads((ROOT/"runtime/runtime.json").read_text())["image_digest"]
    w.chmod(0o777)
    # Separate engine processes prevent experiment lifecycle overlap. Preserve each case's evidence.
    plan=ET.parse(w/"plan.xml").getroot()
    raw=w/"raw";raw.mkdir()
    receipts=[]
    for sim in plan:
        case=sim.attrib["id"]
        stage=w/"isolated"/case
        stage.mkdir(parents=True)
        stage.chmod(0o777)
        shutil.copyfile(w/"service_capacity.gaml",stage/"service_capacity.gaml")
        single=ET.Element("Experiment_plan");single.append(sim)
        ET.ElementTree(single).write(stage/"plan.xml",encoding="utf-8",xml_declaration=True)
        cmd=["docker","run","--rm","--platform","linux/amd64","--network","none","--memory","6g","--cpus","2","--pids-limit","512","-v",str(stage)+":/work","gamaplatform/gama@"+pin,"-m","3g","-hpc","1","/work/plan.xml","/work/raw"]
        try:
            gate=run_engine(cmd,stage,120)
        except Exception:
            (w/"engine-verification.json").write_text(json.dumps({"status":"FAIL","failed_case":case,"completed_cases":receipts},indent=2)+"\n")
            raise
        shutil.copytree(stage/"raw",raw/case)
        receipts.append({"case":case,**gate})
    (w/"engine-verification.json").write_text(json.dumps({"status":"PASS","strategy":"ISOLATED_ENGINE_PER_CASE","cases":receipts},indent=2)+"\n")
    check=parse(w,cfg,cases)
    subprocess.run(["Rscript",str(ROOT/"pilot/summarise.R"),str(w/"metrics.csv"),str(w/"summary.csv")],check=True,timeout=60)
    # Independent Python validation of R summary and paired data.
    with (w/"metrics.csv").open(newline="") as s:finals=[r for r in csv.DictReader(s) if int(r["step"])==cfg["assumptions"]["steps"]-1]
    with (w/"summary.csv").open(newline="") as s:summary=list(csv.DictReader(s))
    if len(summary)!=9:raise ValueError("missing sensitivity cells")
    for row in summary:
        g=[r for r in finals if float(r["probability"])==float(row["probability"]) and int(r["capacity"])==int(row["capacity"])]
        cov=[int(r["total_served"])/int(r["total_requests"]) for r in g]
        b=[int(r["backlog"]) for r in g]
        if len(g)!=10 or any(not math.isclose(float(row[k]),v,abs_tol=1e-10,rel_tol=0) for k,v in {"mean_coverage":sum(cov)/10,"min_coverage":min(cov),"max_coverage":max(cov),"mean_backlog":sum(b)/10}.items()):raise ValueError("R summary mismatch")
    feature["properties"]["scenario_epistemic_state"]="SCENARIO_CALCULATED"
    feature["properties"]["scenario_metrics"]=json.dumps(summary,separators=(",",":"))
    (w/"uppsala-scenario-context.geojson").write_text(json.dumps({"type":"FeatureCollection","features":[feature]},ensure_ascii=False)+"\n")
    evidence={"status":"COMPLETED","verification_state":"PASS","scope":cfg["scope"],"epistemic_state":"SCENARIO_CALCULATED","runtime":pin,"checks":check,"source_geometry_sha256":cfg["boundary"]["sha256"],"population_context":cfg["population"],"population_date":cfg["population_date"],"spatial_accessibility":"NOT_COMPUTABLE","empirical_calibration":"NOT_PERFORMED","artifacts":{n:sha(w/n) for n in ("source.json","service_capacity.gaml","plan.xml","cases.json","metrics.csv","summary.csv","uppsala-context.geojson","uppsala-scenario-context.geojson")}}
    (w/"pilot-result.json").write_text(json.dumps(evidence,indent=2)+"\n")
    print(json.dumps(evidence,indent=2));print((w/"summary.csv").read_text())
if __name__=="__main__":main()
