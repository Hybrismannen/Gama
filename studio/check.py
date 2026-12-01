"""Bounded headless acceptance: actual GAMA, complete exports and invariants."""
import csv, json, math, re, subprocess, uuid, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIELDS=("elapsed_cycles","requested","served","backlog","total_requests","total_served","observed_population","derived_population","active_population")
def main():
    from prepare import validate
    m=validate(ROOT/"outputs/studio-input")
    n_agents=m["agents"]
    w=ROOT/"outputs/studio-check"
    w.mkdir(parents=True,exist_ok=False)
    plan=ET.Element("Experiment_plan")
    sim=ET.SubElement(plan,"Simulation",experiment="studio_check",finalStep="100",id="0",seed="42",sourcePath="/work/models/spatial_scenario_studio.gaml")
    params=ET.SubElement(sim,"Parameters")
    for name,var,typ,val in [("Pause at horizon","pause_at_end","BOOLEAN","false"),("Export label","run_label","STRING","ci")]:
        ET.SubElement(params,"Parameter",name=name,var=var,type=typ,value=val)
    outs=ET.SubElement(sim,"Outputs")
    for i,field in enumerate(FIELDS):
        ET.SubElement(outs,"Output",name=field,framerate="1",id=str(i))
    ET.ElementTree(plan).write(w/"plan.xml",encoding="utf-8",xml_declaration=True)
    pin=json.loads((ROOT/"runtime/runtime.json").read_text())["image_digest"]
    name="gama-studio-check-"+uuid.uuid4().hex[:12]
    cmd=["docker","run","--name",name,"--platform","linux/amd64","--network","none","--memory","6g","--cpus","2","--pids-limit","512","-v",str(ROOT)+":/work","gamaplatform/gama@"+pin,"-m","3g","-hpc","1","/work/outputs/studio-check/plan.xml","/work/outputs/studio-check/raw"]
    try:
        result=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=600)
        (w/"engine.log").write_text(result.stdout)
        print(result.stdout)
        if result.returncode or "An error has occurred" in result.stdout:
            subprocess.run(["docker","cp",name+":/opt/gama-platform/headless/configuration",str(w/"configuration")],check=False)
            for log in (w/"configuration").glob("*.log"):
                print(log.read_text(errors="replace")[-20000:])
    finally:
        subprocess.run(["docker","rm","-f",name],check=False,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if result.returncode or re.search(r"NullPointerException|Runtime error|Java error:|GamaRuntimeException|Exception in thread|compilation error|An error has occurred",result.stdout,re.I):
        raise RuntimeError("engine error; no acceptance")
    live=ROOT/"outputs/studio-live"
    for cycle in (0,10,20,50,100):
        for kind,n in (("agents",n_agents),("services",5)):
            p=live/f"ci_cycle_{cycle}_{kind}.geojson"
            d=json.loads(p.read_text())
            if d["type"]!="FeatureCollection" or len(d["features"])!=n:raise ValueError("wrong feature count")
            for f in d["features"]:
                g=f["geometry"];coords=g["coordinates"]
                if g["type"]!="Point" or not 10<coords[0]<25 or not 55<coords[1]<70:raise ValueError(f"not WGS84 municipal context: {p.name}: {g}; properties: {f.get('properties')}")
        if not (live/f"ci_cycle_{cycle}_metrics.csv").is_file():raise ValueError("metrics snapshot missing")
    files=list((w/"raw").rglob("simulation-outputs0.xml"))
    if len(files)!=1:raise ValueError("raw XML missing")
    steps=ET.parse(files[0]).getroot().findall(".//Step")
    if len(steps)!=100:raise ValueError("incorrect step count")
    for s in steps:
        v={x.attrib["name"]:int(float(x.get("value",x.text))) for x in s.findall("Variable")}
        if set(v)!=set(FIELDS) or min(v.values())<0 or v["total_requests"]-v["total_served"]!=v["backlog"] or v["served"]>75 or v["requested"]>n_agents or v["active_population"]!=n_agents or v["derived_population"]!=n_agents or v["observed_population"]!=m["population"]:raise ValueError("stock-flow or bounds failed")
    if v["elapsed_cycles"]!=100:raise ValueError("horizon not reached")
    print(f"STUDIO CHECK PASS: 100 cycles, five checkpoints, {n_agents} R-derived agents and five facilities per map, stock-flow verified.")
    print("Final metrics:",json.dumps(v))
if __name__=="__main__":main()
