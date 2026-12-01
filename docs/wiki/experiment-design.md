# Design a reproducible experiment

1. Define a question and identify which parameter changes. Example: capacity 12 versus 24 with 60 synthetic residents and demand probability 0.30.
2. Hold population, probability, horizon and initial conditions constant. Use seeds 42 and 73 for the existing reference fixture; repeat each fixed-seed case.
3. Inspect experiments/reference.json. The reference has 8 cases and 160 cycles. Do not edit the canonical fixture for a learning exercise; use a separate reviewed copy.
4. Execute the pinned reference using [toolchain guide](toolchain.md). Stop on any engine error, even if numerical metrics exist.
5. In R inspect final backlog and coverage per capacity and seed. Coverage is total served / total requests; undefined if no requests. Two seeds are only a smoke test.
6. Record exact model, runtime, seed, inputs, logs and limitations. A scenario difference is conditional, not empirical causal proof.

The general experiment laboratory remains under development; this tutorial uses the existing bounded reference.
