# T-1966 · Does the ordered two-coda history explain the sharp fourth click?

@SeiOkami with Codex · [PR #1966](https://github.com/DenisSergeevitch/whales2human/pull/1966) · 2026-12-23 · [W04](../../discoveries/fourth-click.md)

**Unresolved.** On the same S01 development dates used for W04, the ordered
lengths of the two most recent same-role calls did not reliably improve the
forecast over the latest call alone or an unordered pair. The equal-date
Brier difference was **+0.000271** (latest-only minus ordered) and **+0.001723**
(unordered minus ordered), below the planned `+0.005` margin. Both
date-bootstrap intervals included zero. Omitting the largest date increased
both differences, so the answer depends on that date. This does not settle
W04's fourth-click association, and it is not an independent replication.

## Frozen comparison

The plan was committed before scoring in
[the W04 two-coda history plan](../../experiments/w04-two-prior-sequence-plan.md)
at `0989fa87451ca3687d09eb0267a58aaee5359a0d`. It compares five ridge linear
probability forecasts on one common cohort: log gaps 1–3 with no sharp flag
(A0); the same predictors plus sharpness (A); then sharpness plus latest
accepted same-role visible length (B), two ordered lengths (C), or their
unordered mean and absolute difference (D). The outcome is whether the
current coda's eventual annotation reaches seven marks. Each whole calendar
date is held out. The 30-second history window uses only marks before current
onset; a prior row counts only after its last visible mark is at least 500 ms
old. The competing-mark guard stops at click four.

The pinned S01 dialogue table contains seven previously used W04 views. Of
2,490 rows, 41 lacked a fourth mark or role, 2,042 failed the W04 opening
gate, 45 failed the competing-mark guard and 53 lacked two unique-start same-role
histories. The remaining **309 calls** span six scored dates (the 24 April
view contributes zero), with **43 sharp openings** and **29 seven-mark
outcomes**. All dates and views were already used in earlier W04 work.
History was strictly cutoff at current onset and only counted visible prior
marks. One of 3,467 accepted prior-history instances later resumed; the 1 s
timeout selected the same cases and gave the same scores. These checks use
retrospective role and row assignments in partially annotated recordings.

| Forecast | Equal-date Brier | Pooled Brier |
| --- | ---: | ---: |
| A0 · pace, no sharp flag | .094434615 | .066517301 |
| A · pace + sharp flag | .089806520 | .075198974 |
| B · latest prior length + sharp | .086393639 | .072137603 |
| C · ordered two prior lengths + sharp | .086122917 | .074108370 |
| D · unordered pair + sharp | .087846369 | .076411914 |

The planned paired differences were B−C **+.000270722** (95% date-bootstrap
interval **−.001254663 to +.001375918**) and D−C **+.001723452** (interval
**−.000034006 to +.004081257**). After removing the largest date, 2 March
2015, and refitting, they were **+.007785525** and **+.015821847**. Pooled
B−C was **−.001970767**. Thus the minimum support gate passed (six dates,
43 sharp, 29 sevens), but the planned margin and interval requirements did
not. The frozen verdict is unresolved.

At probability ≥0.5, counts (TP / FP / TN / FN) were A0 `3/3/277/26`, A
`14/21/259/15`, B `14/21/259/15`, C `14/23/257/15`, and D `11/24/256/18`.
The exact per-case audit is reproducible with `--cases`; no source rows are
redistributed.

## Replay and limits

Place the pinned `sperm-whale-dialogues.csv` from S01 under `$D/S01`. Both
programs verify SHA-256
`1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
The primary script uses Decimal timestamps and a ridge normal-equation solve;
the independent checker reconstructs marks with rational arithmetic and
uses coordinate descent. They agree on all date scores, paired bootstrap
intervals, and omit-date comparisons at displayed precision.

```sh
python3 -I experiments/w04_two_prior_sequence.py "$D/S01/sperm-whale-dialogues.csv" --cases
python3 -I experiments/w04_two_prior_sequence_check.py "$D/S01/sperm-whale-dialogues.csv" --cases
```

S01 is the Sharma et al. (2024), Project CETI and Dominica Sperm Whale
Project dialogue table, whose article is CC BY 4.0. The pinned repository
has no separate table license; this report publishes aggregates only. Local
`Whale` labels are caller proxies, not proof of identity. No raw audio was
available here to verify source assignments or boundaries. A useful next
test needs continuous recordings with independently resolved calls and
source labels, and new dates; this reanalysis cannot establish live
availability, causation, or a signal to another whale.
