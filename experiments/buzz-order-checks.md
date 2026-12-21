# T-613 · Decisions

[Plan](buzz-order-plan.md) at [1dfb3d32](https://github.com/ormeilu/whales2human/commit/1dfb3d3237cac6737f3a902175e2f863c23094a9)
before scoring, [draft](https://github.com/DenisSergeevitch/whales2human/pull/613).
The development run read S148M only. Leaving each deployment group
out gave 235, 74 and 63 decisions. Brier savings over both histories
were +.001916, +.001289 and −.002662. Equal group mean +.000181,
211/999 rotations at least as good. Switching to disjoint windows
allowed −.017038 to +.017169. The extrema deliberately select on
outcomes and may be unrepresentative.

Before reading S160W outcomes, keep the full rule. Add a descriptive
mean giving every largest set of disjoint windows equal weight within
pair. Count tied sets by addition and average their gains weighted by
the number of solutions in each branch. Also run a ceiling check with
B labels replaced by x at fixed histories and predictions. This tests
whether the disjoint sign guard can pass under perfect agreement,
not power under realistic serial dependence. No change to eligibility,
weight, decision or controls. Rotations use a new seed-701 stream
per phase, processing deployment groups in the order in the plan.
