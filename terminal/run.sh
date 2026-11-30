#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
for c in docker node npx Rscript python3 curl git; do command -v "$c" >/dev/null || { echo "Missing dependency: $c" >&2; exit 1; }; done
docker info >/dev/null
OUT="${1:-outputs/terminal-$(date -u +%Y%m%dT%H%M%SZ)}"
mkdir -p "$(dirname "$OUT")"; mkdir "$OUT"
OUT="$(cd "$OUT" && pwd)"
GAMA_IMAGE="$(python3 -c 'import json; print("gamaplatform/gama@"+json.load(open("runtime/runtime.json"))["image_digest"])')"
QGIS_TAG="qgis/qgis:3.44.16-noble"
docker pull --platform linux/amd64 "$GAMA_IMAGE"
docker pull --platform linux/amd64 "$QGIS_TAG"
QGIS_IMAGE="$(docker image inspect --format '{{index .RepoDigests 0}}' "$QGIS_TAG")"
case "$QGIS_IMAGE" in qgis/qgis@sha256:*) ;; *) echo "Invalid QGIS image pin"; exit 1;; esac
printf '%s\n' "$QGIS_IMAGE" > "$OUT/qgis-image.txt"
(cd terminal/bruno && npx --yes --package @usebruno/cli@4.3.0 bru run --reporter-json "$OUT/bruno-report.json")
python3 terminal/extract.py "$OUT/bruno-report.json" "$OUT/population.json"
curl -fsSL --max-time 120 'https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/SWE/ADM2/geoBoundaries-SWE-ADM2.geojson' -o "$OUT/swe-adm2.geojson"
python3 - "$OUT/swe-adm2.geojson" <<'PY'
import hashlib,sys
assert hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()=="32a33e84a294b7dfdc95977d71fd141c6bf3815acc6f4122a9364ef03580dcde"
PY
qgis_stage() {
  docker run --rm --platform linux/amd64 --network none --memory 3g --cpus 2 --user "$(id -u):$(id -g)" -e QT_QPA_PLATFORM=offscreen -e HOME=/tmp -v "$OUT:/work" -v "$ROOT/terminal/qgis_stage.py:/qgis_stage.py:ro" --entrypoint /usr/bin/python3 "$QGIS_IMAGE" /qgis_stage.py "$1" /work
}
qgis_stage input
Rscript terminal/calibrate.R "$OUT/qgis-input.csv" "$OUT/r-parameters.csv"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp -R pilot models runtime "$STAGE/"
python3 - "$OUT/r-parameters.csv" "$STAGE/pilot/source.json" <<'PY'
import csv,json,sys
from pathlib import Path
with open(sys.argv[1]) as s: rows=list(csv.DictReader(s))
assert len(rows)==1
p=Path(sys.argv[2]);c=json.loads(p.read_text());c["population"]=int(rows[0]["population"]);c["assumptions"]["agents"]=int(rows[0]["agents"]);c["population_source"]="https://api.kolada.se/v3/data/kpi/N01951/municipality/0380/year/2025";c["population_extraction"]="Bruno live API -> QGIS feature -> R parameter derivation";p.write_text(json.dumps(c,indent=2)+"\n")
PY
(cd "$STAGE" && python3 -m pilot.run --boundary "$OUT/swe-adm2.geojson" --work "$OUT/simulation")
qgis_stage output
python3 - "$OUT" "$(git rev-parse HEAD)" "$GAMA_IMAGE" <<'PY'
import json,sys,hashlib
from pathlib import Path
w=Path(sys.argv[1]);res=json.loads((w/"simulation/pilot-result.json").read_text())
assert res["verification_state"]=="PASS" and res["checks"]["runs"]==90
names=["bruno-report.json","population.json","qgis-image.txt","qgis-input.gpkg","qgis-input.csv","r-parameters.csv","simulation/metrics.csv","simulation/summary.csv","simulation/pilot-result.json","qgis-results.gpkg"]
e={"state":"PASS","scope":"BOUNDED_PUBLIC_DEVELOPMENT","source_commit":sys.argv[2],"gama_image":sys.argv[3],"qgis_image":(w/"qgis-image.txt").read_text().strip(),"stages":["BRUNO_LIVE_HTTP","QGIS_INPUT","R_PARAMETER_DERIVATION","GAMA_HEADLESS","R_ANALYSIS","QGIS_OUTPUT"],"artifacts":{n:hashlib.sha256((w/n).read_bytes()).hexdigest() for n in names},"production_authorization":False}
(w/"terminal-receipt.json").write_text(json.dumps(e,indent=2)+"\n");print(json.dumps(e,indent=2))
PY
echo "Verified output: $OUT"
