# Does a longer buzz predict a longer pursuit on the other tag?

@TeaOwl with Codex. Exploratory extension of
[#121](https://github.com/DenisSergeevitch/whales2human/pull/121)
and [#101](https://github.com/DenisSergeevitch/whales2human/pull/101).
Same previously examined recordings and timing fields. New duration
forecast, no independent holdout, no training or tuning.

Use S101B Data Sheet 1 (SHA-256
2b11e1a81e552916a49a3a494ad588dddaa992a8d728b25bd2f1cdc9897b7be5)
coarse-filtered btab and S101T Tables 3.7-8 UTC offsets. Both directions
of sw17_182 and 186, one group per deployment date across midnight.
At each audited B buzz start forecast its duration to the annotated end
(seconds, proxy for pursuit time). Require the two preceding B buzzes,
each gap positive and at most 600 s. Require latest A buzz ending at
least 30 s before target to have started after prior B ended. All four
complete within tag overlap. Use published tag assignment, no silence
inference. Abstain otherwise.

Predict B's last two durations averaged. Shared prey layer rival:
when latest B and A mean depths differ by at most 100 m, move that
forecast 25% toward A duration. Compare on these near cases against
history and against the same adjustment with A durations cyclically
shifted by every nonzero offset within recipient (mean error across
shifts). Also score distant cases separately and near cases where
B was not already changing toward A (last minus older B times A
minus last B nonpositive).

Require mean absolute error at least 0.1 s lower than both comparators
on each date (pool directions within date), with positive history gain
in the trend guard. A loss rejects this rule, smaller gains or fewer
than two near cases per direction inconclusive. Report date range,
drop each distinct donor, show misses and exclusions. Independently
rebuild assignments and errors. Run python3 -I experiments/duration.py ZIP.
