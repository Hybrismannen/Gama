# WP02 — development runtime

## Boundary
Public synthetic fixture only. No FFOS dispatch, CDX runtime decision, live API, external data import, deployment or persistent storage upload. Development markers in request manifests are not authorisation credentials. Simulation is conditional and not a digital twin or empirical finding.

## Version
Selected upstream stable GAMA 2025.06.4, Linux amd64. The first cloud run resolved the upstream image digest, now recorded in runtime/runtime.json and required for development executions. Production trust/acceptance is separate. The first execution exposed an upstream XML element-text format rather than the documented legacy attribute form; the parser was corrected against the pinned upstream XMLWriter source. No upstream binaries redistributed. Sources: https://hub.docker.com/r/gamaplatform/gama/tags and https://gama-platform.org/wiki/HeadlessLegacy .

## Local
Install GAMA Desktop from https://gama-platform.org/download and open models/service_capacity.gaml; select service experiment. The GUI is a development interface only. For the identical headless Linux reference from a machine with Docker and Python 3:
```sh
IMAGE=gamaplatform/gama@sha256:9afb78e9dda5dbda44dafabcbff13a83fb379e11632419f59d9b0ead53bd5f21
docker pull --platform linux/amd64 "$IMAGE"
python3 -m runtime.reference --work outputs/reference --image "$IMAGE"
Rscript integrations/r/summarise.R outputs/reference/metrics.csv outputs/reference/summary.csv
```
The output folder must not already exist. On Apple Silicon Linux/amd64 runs through emulation; native desktop compatibility is separate. No Mac test is claimed.

## Scientific toolchain
QGIS can open examples/synthetic_area.geojson (WGS84). The Python adapter validates the synthetic geography ID/vintage, polygon and population/capacity inputs, then parameterises the GAML experiment. This is aggregate geography transfer, not geometry movement within GAMA or a live FF-Spatial adapter. R consumes the CSV and produces mean backlog and coverage across the two seeds. Two seeds are a smoke test, not statistically adequate calibration. Bruno is not needed because this runtime exposes no HTTP API; defer until WP03.

## Evidence and retention
Request JSON, cases, XML plan, raw engine XML, verified metrics CSV and result JSON are output only. Result includes input checksum and metrics checksum. CI should preserve the outputs as short-lived artifacts, never durable storage. Transfer into approved durable storage requires separate owner acceptance. Replays compare per-step metrics at fixed seeds and capacity; the stock-flow balance must hold. Missing outputs or failed checks stop the run, never fabricate results.
