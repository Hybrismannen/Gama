"""Extract only the public population record from the actual Bruno report."""
import json,sys,csv,hashlib
from pathlib import Path
URL="https://api.kolada.se/v3/data/kpi/N01951/municipality/0380/year/2025"
def extract(report):
    doc=json.loads(report.read_text())
    groups=doc if isinstance(doc,list) else [doc]
    results=[x for g in groups for x in g.get("results",[])]
    if len(results)!=1:raise ValueError("expected one Bruno response")
    x=results[0];r=x["response"]
    if r["status"]!=200 or x.get("error") or x["request"]["url"]!=URL:raise ValueError("API request failed or changed")
    body=r["data"] if "data" in r else r["body"]
    if isinstance(body,str):body=json.loads(body)
    rows=body["values"] if "values" in body else body["data"]
    matches=[v["value"] for row in rows if str(row["municipality"])=="0380" and row["kpi"]=="N01951" and str(row["period"])=="2025" for v in row["values"] if v["gender"]=="T"]
    if len(matches)!=1 or matches[0]!=249726:raise ValueError("public baseline absent or changed; require reviewed successor, no fallback")
    return int(matches[0])
if __name__=="__main__":
    report,out=map(Path,sys.argv[1:])
    pop=extract(report)
    out.write_text(json.dumps({"municipality_code":"0380","year":2025,"population":pop,"source_url":URL,"bruno_report_sha256":hashlib.sha256(report.read_bytes()).hexdigest()},indent=2)+"\n")
    print("Bruno live Kolada response validated:",pop)
