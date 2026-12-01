# FF-GAMA-DEV-002 — parallel execution

Director requested development using FFOS DevOps 1.1 and parallel clustering. Planning record, L3 programme, no production authority. [Framework](https://github.com/Motherpher/FFOS/tree/main/docs/operations/devops) · [Predecessor audit](../../audits/FF-GAMA-AUD-20261201-001.md). GAMA repository maintainer coordinates; external source owners retain authority. Planning source 6682451629d0e3ea517aa4a7bed45393fd39c002; full cross-repository freeze remains WP05.

## Streams

| Stream | Work | Start condition |
|---|---|---|
| Shared | WP05 | Start source reconciliation; publish relevant pins incrementally |
| S01 | WP06, WP07, WP15 | Inspect runtime and terminal candidate; isolate fixes |
| S02 | WP09–12 | Design contracts and component fixtures while engine work proceeds |
| S03 | WP13, WP14, WP20 documentation | User wiki, dashboard and desktop guides now; design studio against versioned interfaces |
| S04 | WP08, WP16–18 | Urgent evidence triage, rights and applicability discovery now; no live writes or dispatch |
| S05 | WP19, WP20 release | Integrate tested revisions and obtain actual applicable decisions |

Each stream uses PLAN → DESIGN → BUILD → TEST → RELEASE → LEARN proportionately. Start independent tasks together; dependencies below are acceptance prerequisites, not barriers to design. Use scoped branches/PRs; avoid concurrent edits to the same files, coordinate contract version changes, integrate in dependency order, preserve failed attempts. WP05 records shared source pins. WP08 artifact expiry recorded in prior audit is 7–8 Dec 2026; verify actual retention promptly. WP20 documentation is continuous, release remains separate. No automatic background execution or new agent.

## Register

| WP | Outcome | Stream | Level | Acceptance prerequisites | Definition of done |
|---|---|---|---|---|---|
| WP05 | Source reconciliation and baseline freeze | SHARED | L2 | None for triage | Exact source pins, contradictions, dependency register; preserve historical records. |
| WP06 | GAMA runtime remediation | S01 | L2 | WP05 | Clean reference/pilot execution, error injection rejected, logs retained. |
| WP07 | Statistical checkpoint and terminal integration | S01 | L2 | WP05, WP06 | Header-aware R, five studio checkpoints reconciled, six-stage terminal run at one pin. |
| WP08 | Durable evidence and provenance | S04 | L3 | None for triage | Immediately assess expiring artifacts; authorized complete bundle restore and checksum readback. |
| WP09 | Universal simulation contracts | S02 | L2 | WP05, WP06, WP07 | Versioned model-specific validation, resource limits, path safety and negative tests. |
| WP10 | Reusable GAML model library | S02 | L2 | WP09 | Two reference models reuse independently tested components. |
| WP11 | Experiment laboratory | S02 | L2 | WP09, WP10 | Bounded repeatable batch, seed ledger and R aggregation with failures retained. |
| WP12 | Scientific verification and calibration | S02 | L2 | WP07, WP11 | Model-specific methodological assessment; unsupported empirical claims marked unvalidated. |
| WP13 | Spatial Scenario Studio v0.3 | S03 | L2 | WP09, WP12 | Two approved geographies and configurations, verified spatial checkpoints and isolation. |
| WP14 | Unified local scientific workbench | S03 | L2 | WP07, WP13 | Actual Mac receipt and inspection across four applications; no cloud substitution. |
| WP15 | Headless execution and portability | S01 | L2 | WP08, WP13, WP14 | Pinned isolated execution; local/cloud semantic equivalence and failure recovery. |
| WP16 | CDX applicability and runtime binding | S04 | L3 | WP05, WP09 | Actual authority disposition and fail-closed consequential enforcement; rights decision. |
| WP17 | FFOS dispatch integration | S04 | L3 | WP08, WP15, WP16 | Authorised traceable dispatch, cancellation, idempotency, revocation and receipts. |
| WP18 | Domain consumption and adoption | S04 | L3 | WP12, WP16, WP17 | One owner-approved request-to-review cycle without unauthorized canonical writes. |
| WP19 | Independent system acceptance | S05 | L3 | WP05, WP06, WP07, WP08, WP09, WP10, WP11, WP12, WP13, WP14, WP15, WP16, WP17, WP18 | Independent evidence-based dispositions; no concealed critical failure. |
| WP20 | Release, documentation and closeout | S05 | L3 | WP19 | Living user docs from start under S03; final release disposition, recovery and learning. |

[Machine register](WP-REGISTER.json) · [Dashboard](../../DASHBOARD.md) · [User wiki](../../wiki/README.md).

## Verification and release

Use source-linked per-WP evidence and actual dispositions; maintain separate implemented/tested/merged/released/deployed/accepted states. CDX and domain approvals independently govern actual effects; refer to canonical controls. Rights approval, storage authority and Mac operator evidence are external dependencies. Rollback by reviewed revert of scoped source changes, disabling affected execution routes, preserving historical records; no destructive evidence cleanup. Final learning records actual bottlenecks and residual risks. Initial state PLAN; no WP execution claimed.
