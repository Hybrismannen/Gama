# GAMA — simulation infrastructure

Development repository for reproducible simulation models and adapters for the upstream [GAMA Platform](https://gama-platform.org/). This repository is not a fork or distribution of GAMA.

**Development baseline v0.1 — bounded experimental use.** Verified headless GAMA runtime, repeatable synthetic simulations, Python/R scientific toolchain and a public-data municipal capacity pilot. No production dispatch, central Estate admission or calibrated digital-twin certification.

## User portal — start here

| I want to… | Go to |
| --- | --- |
| Learn GAMA step by step | [User wiki](docs/wiki/README.md) |
| Run my first model | [Desktop walkthrough](docs/wiki/first-simulation.md) |
| Ask a question / choose a workflow | [Guided Q&A](docs/wiki/qa.md) |
| Run reproducible experiments | [Headless and toolchain guide](docs/wiki/toolchain.md) |
| See current capabilities and development | [Dashboard](docs/DASHBOARD.md) |
| Understand parallel Dev Ops 2 | [Programme register](docs/devops/FF-GAMA-DEV-002/README.md) |

## Estate position and consumer reference

**GAMA_SIMULATION** is a candidate shared computational tool, not an agent or domain authority. [Read the capability and Estate interface reference](docs/estate-capability.md) for the architecture, responsibilities, consumption workflow, current verification boundaries and planned modelling development. Domain systems retain their own canonical state; production dispatch and central CDX admission are not yet established.

**Latest programme audit:** [FF-GAMA-AUD-20261201-001](docs/audits/FF-GAMA-AUD-20261201-001.md) — bounded experimental capability demonstrated; production HOLD.

## What it does
- Execute agent-based GAML models with a pinned GAMA 2025.06.4 container.
- Version inputs, assumptions, seeds and model source; verify result balances and fixed-seed replays.
- Process simulation metrics in Python and R.
- Export geographic context and scenario results for QGIS/GDAL.
- Maintain bounded integration contracts for orchestration and domain review, without changing authoritative source data.

## Start here
| Task | Guide |
| --- | --- |
| Understand architecture | [Architecture](docs/architecture.md) |
| Install / run desktop or headless | [Runtime guide](docs/runtime.md) |
| Execute municipal pilot | [Pilot guide](docs/pilot.md) |
| Review release and limitations | [Development release record](docs/release-v0.1.md) |
| Inspect actual pilot results | [Verified summary](evidence/wp04/summary.csv) and [execution evidence](evidence/wp04/execution.json) |

## Repository guide
`models/` GAML; `experiments/` reference experiment; `runtime/` headless adapter and image pin; `pilot/` municipal experiment; `integrations/r/` statistics; `schemas/` candidate contracts; `registry/` model catalogue; `tests/` validation; `evidence/` public-safe summaries and manifests. Governance hooks are declarations, not production authorisation.

## Publication boundary
Public visibility is not an open-source licence. No upstream binaries, private project information, credentials, personal data or proprietary models may be committed here without explicit rights and publication review. No licence is granted by this scaffold; licensing decision remains pending. Internal integration records remain access-controlled.

Simulation outputs are conditional model results, not empirical observations, causal proof or recommendations for actual municipal resource allocation. No network service, remote dispatch, scheduled execution or automated external effect is enabled by this baseline.
