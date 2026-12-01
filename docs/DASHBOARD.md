# GAMA dashboard

Snapshot: 2026-12-01; source inspected at 6682451629d0e3ea517aa4a7bed45393fd39c002. This is a maintained Markdown dashboard, not live telemetry. Update alongside evidence and WP state changes; never infer completion from a merge or green unit test.

| Capability | State | Evidence / next action |
|---|---|---|
| Main v0.1 | Bounded development | [Release](release-v0.1.md) |
| Engine integrity | HOLD | [Issue #4](https://github.com/Hybrismannen/Gama/issues/4) |
| Terminal integration | Candidate; acceptance pending | [PR #3](https://github.com/Hybrismannen/Gama/pull/3) |
| Spatial studio v0.2 | Candidate; local and R acceptance pending per audit | [Audit](audits/FF-GAMA-AUD-20261201-001.md) |
| CDX | Anchor declared; NOT_VERIFIED | [Anchor](../.cdx/anchor.json) |
| Production dispatch | HOLD | [Estate interface](estate-capability.md) |
| Evidence custody | Pending | [WP04 receipt](../evidence/wp04/execution.json) |

## Dev Ops 2

16 WPs registered; 0 accepted. EO01 activated; four streams have source increments or discovery records. No background execution claimed. [Parallel plan](devops/FF-GAMA-DEV-002/README.md) · [Machine status](devops/FF-GAMA-DEV-002/WP-REGISTER.json).

| Stream | Current state | Next |
|---|---|---|
| Shared | BUILD | Initial source pins recorded; cross-repo reconciliation incomplete |
| S01 | BUILD / TEST pending | [PR #8](https://github.com/Hybrismannen/Gama/pull/8) — fail-closed diagnostic increment |
| S02 | BUILD / TEST pending | [PR #9](https://github.com/Hybrismannen/Gama/pull/9) — bounded reference validator |
| S03 | BUILD | [PR #7](https://github.com/Hybrismannen/Gama/pull/7) — wiki and tutorial; Mac acceptance pending |
| S04 | BUILD / HOLD | [PR #10](https://github.com/Hybrismannen/Gama/pull/10) — archive inventory; binary transfer pending |
| S05 | Waiting for verified outcomes | Acceptance and closeout |

[GitHub Actions](https://github.com/Hybrismannen/Gama/actions) · [Open issues](https://github.com/Hybrismannen/Gama/issues) · [PRs](https://github.com/Hybrismannen/Gama/pulls). These are live links, not a live embedded status feed.

## EO01 increment 02

Terminal run [46653083237](https://github.com/Hybrismannen/Gama/actions/runs/46653083237) FAIL; synthetic reference [46653083281](https://github.com/Hybrismannen/Gama/actions/runs/46653083281) PASS. S01 isolation candidate f03678d6 pending actual verification; S02 experiment planner 0e23f8cb; S04 inventory c3160dd9 now six archives, custody HOLD. No accepted WPs.
