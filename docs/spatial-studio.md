# FF-GAMA Spatial Scenario Studio v0.1

Candidate interactive model; public municipal context, synthetic people and service facilities. Uppsala boundary from the pinned CC0 geoBoundaries SWE ADM2 source (2017); no current geometry or empirical locations. The population context is 249,726 on 2025-12-31, not a population density distribution. The 250 model agents and five randomly located facilities are invented, not sampled people or real institutions. Residents are static and assigned to their nearest synthetic facility using straight-line model distance. Orange dots represent new demand in the current cycle, not individual queue or travel status. Facility queues are aggregate requests. There is no road network, travel trajectory, travel-time/catchment analysis or empirical accessibility estimate. Do not treat snapshots as forecasts or evidence about individual residents.

## Desktop
Close the existing experiment. Pull the branch and run from the repository root:
```sh
python3 studio/prepare.py
```
Or use the verified full boundary from a previous terminal run with `--boundary /path/to/swe-adm2.geojson`. In GAMA refresh FF-GAMA, open `models/spatial_scenario_studio.gaml` and launch **spatial_studio** (not studio_check). Select parameters before initialising/reloading. Use a unique Export label for each scenario; do not reuse labels if you want to preserve earlier snapshots. Only use simple alphanumeric labels. The model stops changing at the horizon and requests pause there. Default 100 completed cycles. Run baseline and alternative with a fresh simulation and same seed if making matched comparisons; no automatic paired claim for desktop sessions.

Map: light grey municipality; blue residents without new demand; orange residents with new demand; green synthetic facility without backlog, red facility with backlog; facility text = queue size. Displays show service dynamics and cumulative coverage. No visual inspection of native desktop is claimed until the operator opens it.

## Outputs
Ignored local directory `outputs/studio-live/`: per label and completed cycle 0,10,20,50,100 (or final horizon), agent GeoJSON, facility GeoJSON, metrics CSV. Open both GeoJSON layers in QGIS; boundary in `outputs/studio-input/municipality.geojson`. Baseline/alternative labels permit side-by-side comparison. Same label rewrites files. Snapshots are georeferenced WGS84, subject to runtime validation. R can read the metric snapshots. This is separate from WP04 historical evidence and model; no historical hashes rewritten.

## Verification
`studio/check.py` runs the separate bounded studio_check experiment on the existing pinned container, verifies 100 cycles, five exports, features, coordinate ranges, and stock-flow. Captures engine output and rejects known runtime-error signals rather than trusting exit status only. The existing GAMA issue #4 remains open; this candidate avoids changing globals within resident ask, but does not repair or certify the historical model. Headless checks do not prove GUI display or every error condition. No production authorization or new work package.

## First headless result
[Run 46545499397](https://github.com/Hybrismannen/Gama/actions/runs/46545499397) succeeded at commit `1a88b4422729c3cf0a4ddc41ed11aca90ab5fd80`: 100 cycles, five checkpoints, 250 agents and five facilities per map, stock-flow and coordinate-range checks passed. Total requests 7529; served 4962; backlog 2567. [Actual map bundle](https://github.com/Hybrismannen/Gama/actions/runs/46545499397/artifacts/15439125643), expires 2026-12-08. Two earlier checks failed (headless BOOLEAN parameter enum, then coordinate validation), corrected with explicit EPSG:4326 input and parameter type. Known launcher `mkdir: missing operand` persists; no matching Java runtime exception in successful log. Exact polygon containment, native GUI rendering and QGIS reimport of these new exports are not separately verified. Historical model issue #4 remains open.
