# WP10–12 design increment

The bounded reference planner enumerates capacity, seed and replay cases without executing an engine. This is a fixture-level experiment laboratory increment, not a general batch runner. Undefined coverage is represented as null, not zero.

Reusable model design: separate demand generation, queue balance and service capacity from spatial allocation and mobility. Preserve existing GAML semantics; introduce modules only after engine lifecycle acceptance. Calibration requires actual observed demand, service and time units. The current population-only context does not calibrate any behaviour. Compare matched seeds, retain failures, document uncertainty and never convert simulated coverage into observed access.

Acceptance outstanding: wire planner into reviewed runtime, add scenario/demand axes, resource budgets and R summaries; demonstrate two composed GAML models and independent empirical assessment where data permit.
