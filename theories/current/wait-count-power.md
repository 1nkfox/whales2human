# T02 follow-up · How many fresh dates would settle the shorter-wait prefix cue?

**Design calculation, not a finding.** [Plan](../../experiments/wait-count-power-plan.md)
frozen in commit `19ca14f` before any power figure was computed.

## The question and its origin

The merged [#1327](https://github.com/DenisSergeevitch/whales2human/pull/1327)
retired the longer-wait forecast, and left one direction on record: at
600 ms after a call starts, **more clicks so far** went with a **shorter**
wait to the next role-1 start. All 11 fold slopes pointed that way, but
on reused dates, the row-weighted error rose, and the preset gate was
passed in the wrong direction only. The LOG asks for the opposite
prediction on new localized pairs with multiple counts per date. None
are available. This page answers the design question only: how many
fresh dates would a future test need?

## The answer, with its calibration caveat

**The gate used by #1327 is not calibrated at small fresh samples.**
Simulated with no effect at all (β = 0), it passed in **12.5%** of runs
at 6 dates × 3 decisions per date, and above 10% at 4 dates × 5
(10.5%) and 8 dates × 3 or 5 (11.25% each). The pre-frozen reading rule
therefore reports the calibration problem first, not a clean sample-size
table.

Among the cells whose false-pass rate at β = 0 is **5% or less**, the
smallest schedule reaching 80% at the observed slope scale (β = −0.10
log-seconds per click, mean observed −0.132) is:

**12 fresh dates with at least 20 scored decisions each** — 84.0%
pass, false-pass 3.5% at β = 0. Fewer dates do not reach it: 8 dates ×
20 decisions give 72.0% with a false-pass of 4.5%. 12 × 20 is inside the
simulated range; do not read the 24-date rows as extrapolation-free.

In #1327's screened sample only 1 of 11 dates reached 20 scored
decisions (65); the other ten gave 1 to 11 (median 3). So 12 dates at
that rate means far more recording than the current sample.

## Pass rate by schedule and true effect

400 replicates per cell, seed 1328, same draws across β. Pass = date-equal
log-wait error saving ≥ 1% **and** negative count slope in ≥ 2/3 of
folds. Blank cells are not shown here; the full 96-row table is in the
[output](../../experiments/wait-count-power/README.md).

| Dates | Decisions/date | β = 0 (false pass) | β = −0.05 | β = −0.10 | β = −0.15 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 3 | 7.75% | 9.75% | 13.00% | 16.00% |
| 4 | 20 | 5.50% | 19.25% | 46.75% | 75.50% |
| 6 | 3 | **12.50%** | 16.25% | 19.75% | 28.25% |
| 6 | 20 | 5.00% | 23.75% | 55.75% | 86.50% |
| 8 | 3 | **11.25%** | 18.00% | 26.00% | 36.00% |
| 8 | 5 | **11.25%** | 23.00% | 39.25% | 54.50% |
| 8 | 20 | 4.50% | 24.75% | 72.00% | 94.75% |
| 12 | 10 | 3.75% | 23.50% | 61.75% | 87.75% |
| 12 | 20 | 3.50% | 31.75% | **84.00%** | 99.75% |
| 16 | 10 | 2.50% | 27.75% | 72.50% | 95.25% |
| 16 | 20 | 1.75% | 30.00% | 89.75% | 99.50% |
| 24 | 10 | 2.50% | 30.25% | 81.75% | 99.75% |
| 24 | 20 | 0.25% | 34.00% | 98.00% | 100.00% |


Under the null the **sign gate alone** (≥ 2/3 folds negative) passed in
37% to 52% of runs; the pass rule is rescued only by the error-gain gate.
The omitted permutation-tail gate from #1327 would make a passing run
still rarer; it is not simulated here and that is a limit, not a fix.

## What this assumes, and what it cannot say

- The pool is the 110 `screen` decisions on 11 reused dates, redrawn
  with replacement; the residual SD is 1.4203 log-seconds from the pool
  base fit (pool-median imputation; planning estimate 1.4238). Simulated dates share one covariate distribution — no
  between-date heterogeneity is modelled, so the quoted power is likely
  optimistic for real fresh dates.
- The effect sizes are scenarios from the same data (−0.10 is the
  observed mean −0.132 rounded toward zero), not independent estimates.
- β applies to the prefix click count at 600 ms with #1327's baseline
  (log visible duration, log time since B's last start, log previous B
  interval, log B's last coda count, starts in the prior 10 s). A
  different baseline or fixture changes the answer.
- A fresh date must still meet #1327's frozen conditions: preassigned
  role, marked next start within 10 s, no active B, no competing start.
  The count distribution in the pool (3: 63, 5: 24, 4: 9, others ≤ 5) is
  carried by the redraw.
- No new observations, no wearer certification, no causal reading. This
  note moves no progress check.

## Replay

See [experiments/wait-count-power/README.md](../../experiments/wait-count-power/README.md).
The script first re-derives #1327's screened result (n = 110, 11 dates,
date-equal MSE 3.690514977 → 3.285086812, 11/11 negative slopes) and
stops if it does not match. An independent loop implementation
(`check_power.py`, own seed 777) reproduced the 12 × 20 cell at 81.2%
against 84.0% (difference −2.7 points, 2 SE 5.4).
