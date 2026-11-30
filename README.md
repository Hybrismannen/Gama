# GAMA simulation infrastructure

Development repository for reproducible simulation models and adapters for the upstream [GAMA Platform](https://gama-platform.org/). This repository is not a fork or distribution of GAMA.

**Status:** development foundation with a candidate reference model and headless toolchain; no production integration or digital-twin certification.

## Purpose

Maintain versioned model source, explicit simulation assumptions, input/output contracts, repeatable experiments and verification. Simulation outputs are conditional model results, not observations or proof of causation.

## Repository guide

- `docs/` — public-safe architecture and operating notes
- `schemas/` — candidate machine-readable contracts
- `registry/` — candidate model catalogue
- `tests/` — foundation and runtime-adapter checks
- `models/` and `experiments/` — synthetic reference model and experiment
- `runtime/` — headless execution adapter
- `examples/` — synthetic geography fixture
- `integrations/r/` — result analysis
- [Runtime guide](docs/runtime.md) — local and cloud operation, limitations
- `.cdx/` — local governance declaration (not runtime verification)

## Publication boundary

Public visibility is not an open-source licence. No upstream binaries, private project information, credentials, personal data or proprietary models may be committed here without explicit rights and publication review. No licence is granted by this scaffold; licensing decision remains pending. Internal integration records remain in access-controlled locations.

No network service, remote dispatch, scheduled execution or automated external effect is enabled by this foundation.
