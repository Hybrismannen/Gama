# Headless and scientific toolchain

## Main: reproducible synthetic reference

Prerequisites: Git, Python 3, running Docker, Rscript for summary; Linux/amd64 image requires emulation on Apple Silicon. In the repository root, inspect scripts first and choose a new output directory.

```sh
python3 -m unittest discover -s tests -v
IMAGE=gamaplatform/gama@sha256:9afb78e9dda5dbda44dafabcbff13a83fb379e11632419f59d9b0ead53bd5f21
docker pull --platform linux/amd64 "$IMAGE"
python3 -m runtime.reference --work outputs/reference --image "$IMAGE"
Rscript integrations/r/summarise.R outputs/reference/metrics.csv outputs/reference/summary.csv
```
Inspect logs as well as result state; historical engine exceptions escaped numerical checks. Do not accept results with unexplained errors. See [runtime](../runtime.md) and [audit](../audits/FF-GAMA-AUD-20261201-001.md). In RStudio open the summary script and inspect metrics/summary. Main's reference geography is aggregate context; QGIS can open [synthetic GeoJSON](../../examples/synthetic_area.geojson). Do not infer agent mobility from it.

## Municipal pilot

Follow [pilot guide](../pilot.md) and [release reproduction commands](../release-v0.1.md), using the exact boundary bytes and checksum from [source manifest](../../pilot/source.json). QGIS can inspect the resulting GeoJSON or converted GeoPackage. Population context and geographic vintage are different dates. No actual service-access inference.

## Candidate: integrated terminal and spatial studio

The development branch contains the Bruno collection, R parameter derivation, QGIS stages and GAMA studio. Check [PR #3](https://github.com/Hybrismannen/Gama/pull/3) for exact branch and verification before use. Review [terminal instructions](https://github.com/Hybrismannen/Gama/blob/devops/terminal-toolchain/docs/terminal-toolchain.md) and [studio instructions](https://github.com/Hybrismannen/Gama/blob/devops/terminal-toolchain/docs/spatial-studio.md). Branch links may move; pin the actual reviewed commit. Do not run branch-only commands from main. The complete pipeline is not accepted. Use only approved public inputs, never secrets/private data.
