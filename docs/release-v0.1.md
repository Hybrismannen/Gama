# GAMA v0.1 — development baseline / WP04

Programme FF-GAMA-DEV-001, four work packages, FFOS-DEVOPS-OM-001 v1.1, L3. This release record covers a bounded development baseline only. It is not production deployment, central Estate admission, CDX runtime acceptance, a calibrated digital twin, or permission to operate on live project data.

## Verified capabilities
- WP01: local declarations, foundation and candidate schemas verified.
- WP02: GAMA 2025.06.4 pinned Linux/amd64 image, Python runtime adapter and R summary; actual headless reference execution and fixed-seed replay PASS (run 46532032752).
- WP03: pinned FFOS adapter, independently tested domain review candidate, local result reconciliation; live dispatch, canonical domain adoption and trusted authority/revocation resolution HOLD.
- WP04: municipal public-context pilot PASS; 90 runs, 1800 records, 30/30 matched capacity comparisons; independent R/Python summary, GDAL-readable WGS84 GeoPackage containing one feature. Model inputs are hypothetical and geography is context-only, not a calibrated accessibility model.

## Reproduce / operate
See [runtime guide](runtime.md) and [pilot guide](pilot.md). Obtain pinned public boundary from pilot/source.json, verify SHA-256, pull pinned image, install Python 3, Rscript and GDAL tools. Use a fresh output directory and do not load non-public datasets. Run:
```sh
python3 -m unittest discover -s tests -v
python3 -m pilot.run --boundary /path/to/swe-adm2.geojson --work outputs/pilot
ogr2ogr -f GPKG -nln uppsala_scenario_context -a_srs EPSG:4326 outputs/pilot/uppsala-scenario-context.gpkg outputs/pilot/uppsala-scenario-context.geojson
ogrinfo -ro -al -so outputs/pilot/uppsala-scenario-context.gpkg
```
Alternatively run the bounded workflows on the source revision where they exist. No long-running server, credentials or automated external effects. GAMA Desktop and QGIS can be used for manual inspection; neither desktop application was tested. Do not feed the result into Actual or accepted Design state.

## Independent replay
[Second pilot run](https://github.com/Hybrismannen/Gama/actions/runs/46534597150) completed successfully, matching the first execution byte-for-byte for all eight deterministic artifacts including metrics and summary. The archived CSV SHA-256 also matches the first execution. GIS container file bytes are not asserted deterministic. This is repeatability within the pinned development model, not empirical validation.

## Evidence and limits
[Exact pilot execution](https://github.com/Hybrismannen/Gama/actions/runs/46534196767), [artifact](https://github.com/Hybrismannen/Gama/actions/runs/46534196767/artifacts/15431109404), [durable log-derived summary](../evidence/wp04/summary.csv), [evidence manifest](../evidence/wp04/execution.json). Artifact retention 7 days; raw metrics and GeoPackage are not yet in approved permanent storage. The population observation is public and the boundary data is CC0; repository software licence remains undecided. No upstream binaries redistributed. Source and manifest allow regeneration, not guarantee byte equality of environment-specific GeoPackage files.

No empirical service observations or network travel data were supplied. Spatial accessibility is NOT_COMPUTABLE. Ten-seed ranges are exploratory, not inferential intervals. The pilot has population context (2025) and thematic boundary vintage (2017); no crosswalk or spatial analysis is claimed.

## Release / rollback
Development source may be merged only at the tested revision with public-safe changes and CI checks. Owner review of external domain candidate PRs, central CDX/FFOS admission, trusted live mandate/effect resolution, SPETL evidence, durable store and explicit production acceptance remain required before live operation. Revert reviewed source via PR to roll back, retain evidence and historical commit references; no live service or canonical records are modified by this release. Director production acceptance remains pending.
