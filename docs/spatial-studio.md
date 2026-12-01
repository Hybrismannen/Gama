# Spatial Scenario Studio v0.2 — externally bound inputs

GAMA is the simulation consumer, not a source gateway. Prepare a reviewed `spatial-studio-input/v1` bundle in the upstream spatial producer. Required files: manifest.json, municipality.geojson, municipality.gpkg, r-parameters.csv, parameters.csv. The consumer verifies hashes, geographic identity, provenance scope, R-derived agent count and cross-file consistency, then installs the inputs. No network request or fixed population fallback is performed in GAMA. The previous installed bundle is archived under outputs/studio-input-archive; existing snapshots are retained.

Close the active experiment before changing the inputs. From this repository:
```sh
python3 studio/prepare.py --bundle /absolute/path/to/producer/bundle
```
Refresh the GAMA project and launch models/spatial_scenario_studio.gaml, experiment spatial_studio. Source population and R-derived agents are exposed in monitors, with active agents reported independently. The simulation parameter is a synthetic scenario override; reload after changing it. The geographical source is a separately dated municipal context; the population is an official aggregate, not a density distribution. Facility count, capacity, demand and resident locations remain hypothetical. No real institution, travel, accessibility or empirical calibration claim. Default five facilities, 15 service units per facility, probability 0.30, horizon 100; use a distinct Export label on each run. Prior v0.1 `session` files are not changed by the installer. The default v0.2 label is `bound_session`; reusing it overwrites those snapshots.

Outputs: per label, cycles 0,10,20,50,100 or final horizon. Two GeoJSON layers and metrics CSV. Open in QGIS; boundary and GeoPackage are in outputs/studio-input. Inspect manifest for exact input dates, sources and checksums. Treat as SCENARIO_CALCULATED only. No live canonical write, admission or deployment.

Verification: consumer contract tests are separate from end-to-end live execution by the upstream producer. studio/check.py expects a validated installed bundle and tests that the actual GAMA active population equals the R-derived count and that all checkpoints exist, plus stock-flow and coordinate ranges. Historical v0.1 verified run 46545499397 used a standalone direct-download path and fixed 250 agents; its recorded evidence is unchanged. Upstream launcher warning and reference-model issue #4 remain separate.
