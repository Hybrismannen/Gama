# Simulation foundation — candidate v0.1

The repository owns reusable simulation source, experiment definitions and adapter contracts. Upstream GAMA owns its execution engine. Data owners retain their source authority; consuming applications retain their domain truth. A simulation adapter cannot alter observed facts, approved design history or grant authority.

## Interfaces
- Input: immutable versioned dataset references, geographic identity/vintage, explicit assumptions, model/runtime hashes, seeds, bounded steps and requested outputs.
- Execution: desktop for development; pinned headless runner for later automation. No external dispatch in this foundation.
- Output: branch-local scenario results, traceable to request hash; uncertainty and missing rules remain explicit. A result is never an observation.
- Local governance: CDX anchor declared, not independently verified. Any consequential execution must fail closed until the applicable authority and enforcement are verified.
- Storage: source and approved examples in Git; restricted or large artifacts in approved access-controlled storage, not repository history.

## Lifecycle
DRAFT → CANDIDATE → TESTED → ACCEPTED → RETIRED. These are proposed model lifecycle labels, not governing estate status. Tests, acceptance and runtime binding are separate. No model is admitted by this document.

## Contracts
The JSON schemas in schemas/ are candidate transport contracts only. An authority reference is not an authorisation decision. Validate schema, model and input digests, dataset rights, time/geography grain, execution budget, output isolation and result integrity before a future adapter can run. No runtime is implemented.

## Rollback
Revert reviewed source changes; preserve historical model/result references. Disable future dispatch on policy failure, unresolved identity, hash mismatch or failed verification. Never overwrite observed data.
