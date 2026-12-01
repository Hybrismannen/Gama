# Build a simple simulation — learning exercise

Use an isolated copy of the main service-capacity GAML model; do not overwrite the canonical model.

1. State the question: how does hypothetical service capacity change queued demand?
2. In GAMA open the reference model and identify `global`, `species resident`, `init`, `reflex service_cycle`, and `experiment service`.
3. Trace one cycle: demand is generated, added to backlog, served up to capacity, then cumulative totals update.
4. Save your own model copy under a distinct filename/model identifier in a separate learning project. Compile; fix diagnostics before running.
5. Establish a baseline: 60 synthetic residents, probability 0.30, capacity 12. Compare capacity 24 after reset. Use the same seed and horizon for controlled comparisons via the pinned headless reference (GUI runs are exploratory).
6. Check total_requests - total_served = backlog and served <= capacity. Record assumptions, source, settings and logs.
7. For a new mechanism, specify expected behaviour and a failure case first; change one rule at a time and verify it. This exercise is not empirical calibration.

[First simulation](first-simulation.md) · [Headless reference](toolchain.md). Exact Mac UI operation not independently verified. No new model library claimed.
