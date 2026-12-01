"""Prepare the exact public municipal context for GAMA Desktop; no private data."""
import argparse, hashlib, json, shutil, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--boundary",type=Path,help="Existing full SWE ADM2 GeoJSON from the terminal run")
    a=p.parse_args()
    cfg=json.loads((ROOT/"pilot/source.json").read_text())
    out=ROOT/"outputs/studio-input";out.mkdir(parents=True,exist_ok=True)
    (ROOT/"outputs/studio-live").mkdir(parents=True,exist_ok=True)
    b=a.boundary
    if b is None:
        b=out/"swe-adm2.geojson"
        if not b.exists():
            with urllib.request.urlopen(cfg["boundary"]["url"],timeout=120) as r:
                data=r.read(30_000_001)
            if len(data)>30_000_000:raise ValueError("boundary too large")
            if hashlib.sha256(data).hexdigest()!=cfg["boundary"]["sha256"]:raise ValueError("download checksum mismatch")
            b.write_bytes(data)
    data=b.read_bytes()
    if hashlib.sha256(data).hexdigest()!=cfg["boundary"]["sha256"]:raise ValueError("boundary checksum mismatch")
    d=json.loads(data)
    if d["type"]!="FeatureCollection" or len(d["features"])!=290:raise ValueError("unexpected source geography")
    fs=[f for f in d["features"] if f["properties"]["shapeName"].strip().casefold() in ("uppsala","uppsala kommun")]
    if len(fs)!=1 or fs[0]["geometry"]["type"] not in ("Polygon","MultiPolygon"):raise ValueError("Uppsala geometry missing/ambiguous")
    f=fs[0]
    f["properties"].update({"municipality_code":"0380","boundary_year":2017,"population_context":cfg["population"],"population_date":cfg["population_date"],"role":"CARTOGRAPHIC_CONTEXT_ONLY"})
    p=out/"municipality.geojson"
    p.write_text(json.dumps({"type":"FeatureCollection","features":[f]},ensure_ascii=False)+"\n")
    (out/"provenance.json").write_text(json.dumps({"source":cfg["boundary"],"prepared_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"scope":"PUBLIC_GEOGRAPHIC_CONTEXT_ONLY"},indent=2)+"\n")
    print("Prepared:",p)
    print("Map exports:",ROOT/"outputs/studio-live")
if __name__=="__main__":main()
