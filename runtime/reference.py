"""Generate and validate the bounded synthetic GAMA reference experiment."""
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from runtime.engine_gate import run_engine

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("requested", "served", "backlog", "total_requests", "total_served")
IMAGE_TAG = "gamaplatform/gama:2025.06.4"

def metric_value(variable):
    # GAMA 2025.06.4 XMLWriter writes element text, not the legacy value attribute.
    raw = variable.get("value", variable.text)
    if raw is None or not re.fullmatch(r"[+-]?\d+(?:\.0+)?", raw.strip()):
        raise ValueError("missing or non-integral GAMA metric: " + variable.attrib["name"])
    return int(raw.strip().split(".")[0])

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load_fixture():
    path = ROOT / "examples/synthetic_area.geojson"
    doc = json.loads(path.read_text())
    if doc.get("type") != "FeatureCollection" or len(doc.get("features", [])) != 1:
        raise ValueError("one synthetic area required")
    f = doc["features"][0]
    p = f["properties"]
    if p["area_id"] != "SYN-001" or p["vintage"] != "synthetic-v1":
        raise ValueError("not allowlisted synthetic geography")
    rings = f["geometry"]["coordinates"]
    if f["geometry"]["type"] != "Polygon" or len(rings) != 1 or len(rings[0]) < 4:
        raise ValueError("invalid polygon")
    ring = rings[0]
    if ring[0] != ring[-1] or any(len(pt) != 2 or not (-180 <= pt[0] <= 180 and -90 <= pt[1] <= 90) for pt in ring):
        raise ValueError("invalid WGS84 polygon")
    if type(p["population"]) is not int or type(p["capacity"]) is not int or not (1 <= p["population"] <= 10000 and 0 <= p["capacity"] <= 10000):
        raise ValueError("invalid population or capacity")
    return p

def prepare(work, image):
    if not re.fullmatch(r"gamaplatform/gama@sha256:[0-9a-f]{64}", image):
        raise ValueError("immutable image digest required")
    work.mkdir(parents=True, exist_ok=False)
    p = load_fixture()
    cfg = json.loads((ROOT / "experiments/reference.json").read_text())
    if cfg["scope"] != "SYNTHETIC_DEVELOPMENT_ONLY" or cfg["population"] != p["population"] or cfg["capacities"][0] != p["capacity"]:
        raise ValueError("fixture mismatch")
    if not 1 <= cfg["steps"] <= 100 or not 0 <= cfg["demand_probability"] <= 1 or len(cfg["seeds"]) > 4 or len(cfg["capacities"]) > 4:
        raise ValueError("experiment exceeds development budget")
    model = work / "service_capacity.gaml"
    shutil.copyfile(ROOT / "models/service_capacity.gaml", model)
    plan = ET.Element("Experiment_plan")
    cases = []
    for capacity in cfg["capacities"]:
        for seed in cfg["seeds"]:
            for replay in (0, 1):
                case = {"id": str(len(cases)), "capacity": capacity, "seed": seed, "replay": replay}
                cases.append(case)
                sim = ET.SubElement(plan, "Simulation", experiment="service", finalStep=str(cfg["steps"]), id=case["id"], seed=str(seed), sourcePath="/work/service_capacity.gaml")
                ps = ET.SubElement(sim, "Parameters")
                for name, var, typ, val in [("Population", "population", "INT", cfg["population"]), ("Capacity", "capacity", "INT", capacity), ("Demand probability", "demand_probability", "FLOAT", cfg["demand_probability"])]:
                    ET.SubElement(ps, "Parameter", name=name, var=var, type=typ, value=str(val))
                outs = ET.SubElement(sim, "Outputs")
                for i, field in enumerate(FIELDS):
                    ET.SubElement(outs, "Output", name=field, framerate="1", id=str(i))
    ET.ElementTree(plan).write(work / "plan.xml", encoding="utf-8", xml_declaration=True)
    ref = lambda id, version, path: {"id":id,"version":version,"sha256":digest(path)}
    request = {"schema_version":"0.1","simulation_id":cfg["id"],"model":ref("service-capacity","0.2",model),"runtime":{"id":"gama-linux-amd64","version":"2025.06.4","sha256":image.split("sha256:")[1]},"datasets":[ref("synthetic-area","synthetic-v1",ROOT/"examples/synthetic_area.geojson")],"geography":ref("SYN-001","synthetic-v1",ROOT/"examples/synthetic_area.geojson"),"parameters":{"population":cfg["population"],"capacities":cfg["capacities"],"demand_probability":cfg["demand_probability"]},"random_seeds":cfg["seeds"],"steps":cfg["steps"],"authority_ref":"DEVELOPMENT_FIXTURE_ONLY","mandate_ref":"WP02_SYNTHETIC_ONLY","project_ref":"REFERENCE_FIXTURE","output_contract":"reference-csv-v0.1","epistemic_state":"SCENARIO_CALCULATED"}
    (work / "request.json").write_text(json.dumps(request, indent=2)+"\n")
    (work / "cases.json").write_text(json.dumps(cases, indent=2)+"\n")
    return request, cases

def parse_outputs(work, request, cases):
    all_rows = []
    for case in cases:
        candidates = list((work / "raw").rglob("simulation-outputs"+case["id"]+".xml"))
        if len(candidates) != 1:
            raise ValueError("missing or duplicate output for case "+case["id"])
        root = ET.parse(candidates[0]).getroot()
        steps = root.findall(".//Step")
        if len(steps) != request["steps"]:
            raise ValueError("incorrect step count for case "+case["id"])
        prior_req = prior_served = 0
        for n, step in enumerate(steps):
            vals = {v.attrib["name"]: metric_value(v) for v in step.findall("Variable") if v.attrib["name"] in FIELDS}
            if set(vals) != set(FIELDS) or min(vals.values()) < 0:
                raise ValueError("invalid metrics")
            if vals["requested"] > request["parameters"]["population"] or vals["served"] > case["capacity"]:
                raise ValueError("capacity or population constraint failed")
            if vals["total_requests"] - vals["total_served"] != vals["backlog"]:
                raise ValueError("stock-flow invariant failed")
            if n and (vals["total_requests"] - prior_req != vals["requested"] or vals["total_served"] - prior_served != vals["served"]):
                raise ValueError("cumulative invariant failed")
            prior_req, prior_served = vals["total_requests"], vals["total_served"]
            all_rows.append({**case,"step":n,**vals})
    for capacity in request["parameters"]["capacities"]:
        for seed in request["random_seeds"]:
            seq = lambda replay: [tuple(r[f] for f in FIELDS) for r in all_rows if r["capacity"] == capacity and r["seed"] == seed and r["replay"] == replay]
            if seq(0) != seq(1):
                raise ValueError("fixed-seed replay failed")
    out = work/"metrics.csv"
    with out.open("w", newline="") as stream:
        writer=csv.DictWriter(stream, fieldnames=["id","capacity","seed","replay","step",*FIELDS]); writer.writeheader(); writer.writerows(all_rows)
    result={"schema_version":"0.1","simulation_id":request["simulation_id"],"request_sha256":digest(work/"request.json"),"status":"COMPLETED","epistemic_state":"SCENARIO_CALCULATED","artifacts":[{"id":"metrics.csv","version":"0.1","sha256":digest(out)}],"verification_state":"PASS","diagnostics":["synthetic fixture only; no empirical validation","fixed-seed replay and stock-flow checks passed"]}
    (work/"result.json").write_text(json.dumps(result, indent=2)+"\n")
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--image", required=True)
    parser.add_argument("--prepare-only", action="store_true")
    args=parser.parse_args()
    work=args.work.resolve()
    request,cases=prepare(work,args.image)
    if args.prepare_only: return
    pin = json.loads((ROOT / "runtime/runtime.json").read_text())["image_digest"]
    if args.image != "gamaplatform/gama@" + pin:
        raise ValueError("runtime does not match observed development pin")
    work.chmod(0o777)
    cmd=["docker","run","--rm","--platform","linux/amd64","--network","none","--memory","6g","--cpus","2","--pids-limit","512","-v",str(work)+":/work",args.image,"-m","3g","-hpc","1","/work/plan.xml","/work/raw"]
    gate=run_engine(cmd,work,600)
    (work/"engine-verification.json").write_text(json.dumps(gate,indent=2)+"\n")
    print(json.dumps(parse_outputs(work,request,cases),indent=2))

if __name__=="__main__":
    main()
