# GAMA_SIMULATION — capability and Estate interface reference

**Status:** repository-owned technical reference / candidate Estate integration / no admission or release effect.  
**Assessment date:** 2026-12-01.  
**Capability identifier:** `GAMA_SIMULATION` · **Kind:** `COMPUTATIONAL_TOOL`.  
**Implementation home:** `Hybrismannen/Gama`. This is not a fork or distribution of [GAMA Platform](https://gama-platform.org/).

## 1. Purpose

GAMA is a shared, optional computational simulation capability for approved analytical questions. It executes explicit models of dynamic behaviour, spatial environments, agents, resources, institutional interactions and alternative scenarios. Its value is converting a specified question, model and versioned inputs into reproducible, inspectable conditional results. It does not own the analytical question, official source data, the consuming system's domain truth or authority to act.

This repository owns its GAML sources, reusable model components, experiment definitions, runtime adapters, candidate transport contracts, model catalogue and public-safe execution evidence. Upstream GAMA owns the simulation engine. GAMA is neither a first-class agent nor a Piusite, a source gateway, a new governing authority, a universal scenario database or an independent orchestration platform.

## 2. Position in the wider system

The Estate is a governance/applicability boundary, not a GitHub ownership hierarchy. The Director-defined Form & Flöde target containment is Human Director → CDX → FFC → FFOS. Containment is distinct from policy authority, delegation and runtime binding. CDX governs applicable consequential execution; FFC governs Form & Flöde methods and practice; FFOS owns operational control and dispatch. Agent Stable and the reserved Pius domain sit within the FFOS target structure. This does not imply a deployed Pius runtime or that every domain is subordinate to FFOS.

GAMA is an external computational capability consumed through explicit interfaces, not an agent within Agent Stable. No Pius invocation or HCC binding is activated here. Autonomous domain systems retain their own canonical objects, model semantics, approval and adoption paths. A consumer's association with the wider system does not automatically grant it access to GAMA or its data.

```mermaid
flowchart TD
    H[Human Director] --> C[CDX]
    C --> F[FFC]
    F --> O[FFOS]
    O --> A[Agent Stable]
    O --> P[Pius reserved]
    O -. candidate dispatch .-> G[GAMA_SIMULATION]
    D[Independent domain owner] -. approved analytical request .-> O
    S[Source providers] --> B[Bruno / approved acquisition]
    S --> T[FF-Spatial source gateway]
    B --> R[R / statistical processing]
    T --> Q[QGIS / spatial processing]
    R --> I[Validated input bundle]
    Q --> I
    I --> G
    G --> V[R / FF-Spatial / QGIS verification]
    V --> E[Versioned result and evidence]
    E -. review .-> D
    E -. reference and reconciliation .-> O
```

The upper containment graph is a target, not a claim of operational delegation. Dashed edges are candidate or conditional interfaces; arrows in the data path describe the evidenced bounded workflow and do not imply general admission. Non-spatial or already sourced requests may omit acquisition or GIS stages when the request contract permits.

## 3. Responsibility and interface map

| Participant | Owns / performs | Does not acquire by integration |
| --- | --- | --- |
| Human Director | Mandate, scope and acceptance | Replaced by a simulation or agent |
| CDX | Constitutional policy, applicability, runtime assurance | Universal repository administration |
| FFC | Approved methodology, semantic and provenance requirements | Ownership of every technical/domain repository |
| FFOS | Dispatch, work state, reconciliation and references | GAMA models or consumer domain truth |
| Bruno | Execution of approved API request definitions | Authority over provider observations |
| R | Statistical estimation, transformations, calibration and output analysis | Authority to label a synthetic result empirical |
| FF-Spatial | Spatial source registry, versioned geography and derived GIS products | Ownership of original provider facts or simulation semantics |
| QGIS/GDAL | Spatial processing, map production and GIS readback | Source-registry authority |
| GAMA | Executable simulation and result lineage | Canonical observed state, policy or release authority |
| Domain consumer | Baseline, scenario semantics, review and adoption | Automatic write access to another domain |
| GitHub / approved storage | Source versioning and evidence custody, respectively | Permission to publish restricted content |

The relevant domain must choose whether to consume GAMA. A programme-evaluation system may use it as an external computational backend inside its existing scenario responsibility; GAMA does not introduce a new top-level domain engine. Operational scenario and programme scenario meanings remain distinct. Any result adoption must follow the owning domain's command, review and acceptance boundary.

## 4. What GAMA does today

- Main development baseline v0.1: pinned headless GAMA runtime, bounded synthetic service-capacity experiment, repeatable public-context pilot and candidate request/result schemas. See [runtime](runtime.md), [pilot](pilot.md), [development release](release-v0.1.md) and [historical evidence](../evidence/wp04/execution.json).
- Terminal and desktop tooling is being developed in [PR #3](https://github.com/Hybrismannen/Gama/pull/3), separate from the main baseline. The terminal workflow demonstrated actual Bruno, R, QGIS and GAMA interchange; a historical internal GAMA exception escaped numerical acceptance checks and remains tracked in [issue #4](https://github.com/Hybrismannen/Gama/issues/4).
- Spatial Scenario Studio v0.1 demonstrated a graphical municipal context, synthetic static agents and facilities, demand/backlog monitors and cycle-based GIS exports. Its [headless run](https://github.com/Hybrismannen/Gama/actions/runs/46545499397) passed; native desktop display and file creation were operator-demonstrated.
- Spatial Scenario Studio v0.2 is a development candidate: it consumes a checksum-validated upstream `spatial-studio-input/v1` bundle and R-derived population parameters instead of independently retrieving geography. The bounded upstream workflow passed source-to-GAMA and actual QGIS reimport for two municipalities, with 100 cycles and five checkpoints each. It is not a general live geography service. Local v0.2 GUI execution and R checkpoint post-processing acceptance remain outstanding. See the [development branch studio guide](https://github.com/Hybrismannen/Gama/blob/devops/terminal-toolchain/docs/spatial-studio.md).
- Current models use synthetic people, facility locations and behavioural assumptions. Population observations and historical boundaries are separately dated public context; they do not establish population density, actual service provision, travel behaviour or causal inference.

These states are dated observations, not a release ledger. Main, review branches, locally observed evidence, CI passes and production admission must not be conflated.

## 5. How another repository should consume this capability

1. Preserve the requesting domain's exact analytical question, baseline and authority. Select an appropriate model; return NOT_COMPUTABLE or equivalent when required information or a transformation rule is missing.
2. Resolve and validate authorised source inputs upstream. Pin source versions, geographic identity/vintage/CRS, units, denominators, data rights, parameter derivation, assumptions and checksums. No silent fallbacks or unapproved data transfer.
3. Declare the experiment: model and runtime versions/digests, scenario-only overrides, random seeds, horizon, repetitions, resource limits and requested outputs. Use the existing candidate [request schema](../schemas/simulation-request.schema.json) and [result schema](../schemas/simulation-result.schema.json) only after checking fit; neither is an accepted universal or domain contract.
4. Execute in a bounded isolated runtime. Desktop is for operator exploration; headless execution is for repeatable jobs. A future remote/server route requires its own admission, mandate, authentication, revocation and runtime enforcement.
5. Verify the execution log and return status, data integrity, model invariants, uncertainty and applicable independent R/GIS checks. A numerical PASS alone is not clean execution. Preserve failed attempts and evidence.
6. Return versioned result and trace to the originating owner for review. A result is conditional simulation output, never a provider observation, causal proof or automatic change to an approved design. Preserve references rather than duplicate canonical state. Publication is separately governed.

## 6. Reusable capability development (proposed, not delivered)

Develop model/component libraries for population, geography, mobility/network routing, institutions, resource allocation, feedback and behaviour; an experiment laboratory for parameter sweeps, repetitions, calibration and uncertainty; standard verification and export adapters. Use the existing Spatial Scenario Studio as a reference implementation. Do not equate feature coverage with empirical model validity.

The existing four work packages remain the development boundary: WP01 foundation and architecture; WP02 runtime and scientific toolchain; WP03 FFOS and domain integration; WP04 pilot, verification and operational release. No additional work package, new agent or new authority follows from this reference.

## 7. Governance and adoption boundary

The local [CDX anchor](../.cdx/anchor.json) declares CDX 1.0.0; it is not a central admission or verified enforcement point. At this assessment, central registry admission and verified runtime binding were outstanding. See [CDX applicability policy](https://github.com/Hybrismannen/Conductellence-/blob/main/ESTATE-REGISTRY/ESTATE-NAMING-POLICY-v1.md), [runtime integration requirements](https://github.com/Hybrismannen/Conductellence-/tree/main/RUNTIME-INTEGRATION) and [admission review #80](https://github.com/Hybrismannen/Conductellence-/issues/80).

The FFOS capability intake and development dispatch are candidates. Remote dispatch remains HOLD; ProjectHub reference-only and domain review-only interfaces do not grant writes. No central registry modification, production activation, blanket domain integration, Pius runtime activation, policy decision, SPETL effect, licensing grant or visibility change is made by this documentation.

## 8. Source ownership and maintenance

This is the single GAMA-owned explanatory reference for the capability and its intended interfaces. Consumer repositories should link to a reviewed revision rather than copy it or maintain a competing classification. Their own binding contracts, registries and approved decisions remain authoritative; discrepancies must be reconciled by the relevant owner. Update this document when the model/runtime or interface state materially changes. Do not store credentials, private source material, personal data or proprietary models in this public repository; no explicit licence grant is implied. Access-controlled integration evidence remains with its owning system.
