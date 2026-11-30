# Terminal toolchain — WP02/WP03 residual acceptance

One terminal entry point runs all four actual engines in sequence, using a public aggregate baseline and synthetic simulation assumptions. No new work package, live dispatch or production admission.

## macOS (local)
Prerequisites: Git, Homebrew, Docker engine running, a supported Node.js (22 recommended), Python 3 and Rscript. The bootstrap installs missing Node/R/Python via Homebrew, checks Docker, then invokes the same runner as CI. It does not modify existing Bruno, RStudio, QGIS or GAMA desktop applications.
```sh
git clone https://github.com/Hybrismannen/Gama.git
cd Gama
bash terminal/bootstrap-macos.sh
```
For a pre-existing clean checkout, fetch the reviewed revision instead of cloning over it. Inspect the scripts before executing. Apple Silicon uses Linux/amd64 emulation for the two Docker engines. Disk space, memory and local Docker operation are prerequisites. Native GUI installation/verification remains separate.

```sh
bash terminal/run.sh outputs/my-run
```
The output directory must be new. No source fixture is silently substituted when the live API is unavailable or changed.

## Flow
1. Bruno CLI 4.3.0 runs the versioned `terminal/bruno/` collection against the read-only Kolada v3 N01951 municipality 0380 year 2025 endpoint, checks HTTP 200, saves JSON report. Python verifies exact municipality, indicator, year and unique total (249726); change requires review.
2. Fetch exact public ADM2 GeoJSON, verify checksum; actual PyQGIS loads the layer, selects Uppsala, joins the API population and writes/readbacks GeoPackage plus CSV. 2017 geography remains cartographic context only.
3. Rscript validates the QGIS feature record and computes the synthetic agent abstraction (round(population/1000)=250). Not behavioural calibration.
4. Python creates a disposable pilot workspace and feeds the R-derived values to the pinned GAMA headless runner; 90 simulations, R summary, independent Python checks.
5. Actual PyQGIS loads and writes the simulation context GeoPackage. Final receipt includes checksums for all handoffs and recorded container references. No empirical accessibility or canonical write.

## Desktop inspection (optional)
- Bruno: open `terminal/bruno` as a collection.
- RStudio: open `terminal/calibrate.R` or `pilot/summarise.R`, using files in the chosen output directory.
- QGIS: open `qgis-input.gpkg` and `qgis-results.gpkg` from that run directory. On Mac: `open -a QGIS /absolute/path/to/qgis-results.gpkg` if QGIS is installed.
- GAMA Desktop: right-click User models → Import → GAMA Project; select the cloned repository root (contains `.project`), select `FF-GAMA`, leave Copy projects into workspace unchecked, finish, and open `models/service_capacity.gaml` and the service experiment. This links the actual Git working tree. Native GUI import is not yet locally verified. The terminal execution uses the upstream pinned container, not the native desktop process.

## Scope and evidence
CI verifies the terminal runner in Linux. Local Mac execution is only verified when its own receipt has been inspected. No private FF-Spatial assets or QGIS bridge jobs used, no canonical UDL/FFOS writes, no secrets. No automatic source update or background task. Full outputs remain local or short-lived CI artifacts. This is a bounded public-data experiment, not a fully calibrated digital twin.
