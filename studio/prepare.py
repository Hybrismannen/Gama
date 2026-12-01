"""Consume a verified external spatial bundle. No API calls or hardcoded population."""
import argparse,csv,hashlib,json,math,os,shutil,tempfile,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES=("municipality.geojson","municipality.gpkg","r-parameters.csv","parameters.csv")
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def validate(bundle):
    m=json.loads((bundle/"manifest.json").read_text())
    if m.get("schema")!="spatial-studio-input/v1" or m.get("scope")!="PUBLIC_CONTEXT_SYNTHETIC_AGENTS" or m.get("geography_role")!="CARTOGRAPHIC_CONTEXT_ONLY" or m.get("crs")!="EPSG:4326" or m.get("production_authorization") is not False:raise ValueError("Invalid bundle scope")
    if set(m["artifacts"])!=set(FILES):raise ValueError("Artifact set mismatch")
    for n in FILES:
        if (bundle/n).is_symlink() or sha(bundle/n)!=m["artifacts"][n]:raise ValueError("Artifact hash mismatch: "+n)
    pop,agents,scale=(m[k] for k in ("population","agents","agent_scale"))
    if any(type(x) is not int for x in (pop,agents,scale)) or not 1<=pop<=2000000 or scale not in (1000,2000,5000) or not 1<=agents<=2000 or agents!=round(pop/scale):raise ValueError("Invalid R parameters")
    if m["sources"]["population"]["indicator"]!="N01951" or m["sources"]["population"]["provider"]!="Kolada" or m["r_parameters_sha256"]!=m["artifacts"]["r-parameters.csv"]:raise ValueError("Invalid source linkage")
    if (bundle/"parameters.csv").read_text()!=f"{pop},{agents}\n":raise ValueError("GAMA parameter handoff mismatch")
    with (bundle/"r-parameters.csv").open(newline="") as s:rows=list(csv.DictReader(s))
    if len(rows)!=1:raise ValueError("R result cardinality")
    r=rows[0]
    if r["municipality_code"]!=m["municipality_code"] or int(r["population"])!=pop or int(r["agents"])!=agents or int(r["year"])!=m["population_year"] or int(r["agent_scale"])!=scale:raise ValueError("R result mismatch")
    d=json.loads((bundle/"municipality.geojson").read_text())
    if d["type"]!="FeatureCollection" or len(d["features"])!=1:raise ValueError("Invalid geography")
    f=d["features"][0];p=f["properties"]
    if f["geometry"]["type"] not in ("Polygon","MultiPolygon") or p["municipality_code"]!=m["municipality_code"] or p["municipality_name"]!=m["municipality_name"] or p["population_context"]!=pop or p["population_year"]!=m["population_year"] or p["boundary_year"]!=m["boundary_year"] or p["model_agents"]!=agents or p["role"]!=m["geography_role"]:raise ValueError("Geography/parameter join mismatch")
    return m
def install(bundle,root=ROOT):
    m=validate(bundle)
    base=root/"outputs";base.mkdir(exist_ok=True)
    target=base/"studio-input";archive=base/"studio-input-archive"
    if target.is_symlink():raise ValueError("Input target may not be a symlink")
    with tempfile.TemporaryDirectory(dir=base) as temp:
        stage=Path(temp)/"bundle";stage.mkdir()
        for n in (*FILES,"manifest.json"):shutil.copyfile(bundle/n,stage/n)
        validate(stage)
        old=None
        if target.exists():
            archive.mkdir(exist_ok=True)
            old=archive/uuid.uuid4().hex;target.rename(old)
        try:stage.rename(target)
        except Exception:
            if old is not None:old.rename(target)
            raise
    (base/"studio-live").mkdir(exist_ok=True)
    print("GAMA INPUT READY:",m["municipality_code"],m["municipality_name"],"population",m["population"],"R agents",m["agents"])
    print("Input:",target)
    if old:print("Previous input preserved:",old)
    return m
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--bundle",type=Path,required=True,help="Externally prepared spatial-studio-input/v1 bundle")
    a=p.parse_args();install(a.bundle.expanduser().resolve(strict=True))
if __name__=="__main__":main()
