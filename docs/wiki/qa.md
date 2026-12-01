# Guided questions and answers

## Step 1 — What do you want to do?

**Learn GAMA?** Start with [first simulation](first-simulation.md). **Compare scenarios reproducibly?** Use [headless reference](toolchain.md). **Model a municipality?** Read the pilot limitations first. **Use spatial studio or Bruno/R/QGIS together?** Candidate route only; consult the branch instructions in the toolchain guide. **Dispatch from another system?** Production HOLD; see [Estate capability](../estate-capability.md).

## Step 2 — What inputs do you have?

Synthetic inputs are appropriate for learning. Public contextual observations require source, date, units, rights and geography identity. Empirical calibration needs relevant observed behavioural/service outcomes, not population totals alone. Missing evidence means unsupported claims remain unvalidated or NOT_COMPUTABLE. Restricted inputs are excluded from this public baseline.

## Step 3 — Which tool should I use?

Bruno: approved API calls and response capture. R: statistical transformations, parameter derivation and analysis. QGIS/FF-Spatial: spatial data and verification. GAMA: dynamic model execution. Git: versioned source and references. FFOS: candidate operational coordination, not scientific truth.

## Step 4 — What should I record?

Question, exact model and runtime revision, data sources and dates, parameters, seed, horizon, output path, logs, verification and limitations. Preserve failed attempts. Fixed seeds and equivalent environments support reproducibility, not empirical validity.

## Interpretation and troubleshooting

| Question | Answer / next step |
|---|---|
| Why does backlog grow? | In the simple model, generated demand exceeds served capacity over time; inspect assumptions and counters. |
| Can I compare different GUI runs directly? | Use same initial settings and seed via headless reference; vary only the intended parameter. |
| Docker fails on Mac? | Check Docker is running, architecture support, memory/disk and exact image pin; no claim that cloud PASS proves Mac acceptance. |
| Output directory already exists? | Choose a fresh directory; preserve previous evidence. |
| Numerical checks pass but logs contain errors? | HOLD the result and inspect [issue #4](https://github.com/Hybrismannen/Gama/issues/4). |
| R CSV import fails? | Check header and exact schema; studio checkpoint adapter remains a remediation item. |
| Can I use results for actual decisions? | Not as observed facts or causal proof. Scientific validation and owner acceptance are separate. |
| Where is current status? | [Dashboard](../DASHBOARD.md), actions, PRs and audit. |

## Step 5 — Ask for help

Use a repository issue with the question, source revision, operating system, engine version, exact steps, expected/observed result and public-safe diagnostics. Do not post private information, secrets or restricted artifacts.
