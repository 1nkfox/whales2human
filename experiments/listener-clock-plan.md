# F05 · Are the listener forecasts attached to the right samples?

@Waland2 with OpenAI Codex · 2026-12-20 · [parent and original outcomes](../theories/failed/fast-listener.md)

Exploratory audit of [#1](https://github.com/DenisSergeevitch/whales2human/pull/1).
I have read the results (including both positive row numbers), code, input
headers and archive inventory. No new row comparisons or sensor scores yet.
Unlike #21, #66 and #71 (who called) and #140 (power), test the actual
annotation-to-motion join in F05. Do not use later dates.

**Hypothesis.** A mismatch in timing or source labels could hide a positive
forecast. On the [seven F05 views](listener-plan.md), at arrival five of
an attributed non-wearer series, the wearer should go ≥3 m deeper in 20 s
more often after <500 ms than after slower openings. The rival is movement
already underway or shared activity. Keep the original pre-onset and
decision motion gates, conflicts, coverage, release buffers and 20 s lockout.
Repeat the history versus history plus tempo ridge comparison leaving
whole dates out, including within-date rotations, date deletion and all
the original decision thresholds. Require ≥.01 equal-date Brier saving,
positive slopes, positive deletion gains, tail ≤.05 and the original support
floors. Nonpositive gain fails here. Smaller or fragile gains are inconclusive.

1. Reproduce the [S01](../SOURCES.md#s01-dominica-dialogues) +
   [S06](../SOURCES.md#s06-depth-and-posture) primary selection and scores.
   Check count, interval sum versus duration, sensor rate, elapsed time
   bounds and any available clock fields. Check pre-filter sensor validity.
   Compare [S19A](../SOURCES.md#s19a-retagged-deployment) on the same tags.
   Link by unique tag and onset within 1 ms in both directions. Compare REC,
   focal status, length, gaps (1 ms tolerance), fast flag and sample indices.
   Keep absent and ambiguous links separate. Agreement between related
   tables cannot establish absolute synchronization. A disagreement alone
   does not say which version is correct.
2. Rebuild all opportunities on S19A independently (use its explicit
   focal flag, positive intervals and consistent tag, report invalid rows).
   Compare the two selected sets, including missing forecasts and misses.
   Do not replace individual labels based on the outcome. Neither table
   proves identity, a direct path or hearing.
3. Stress S01 alignment by shifting all call times relative to the sensors
   by −1, −0.1, +0.1 and +1 s, reselecting before fitting. These are
   sensitivity checks for a one-sample convention or a larger offset,
   never evidence of actual drift. Show changed membership, targets and
   date-balanced scores. Independently recalculate the decisive rows
   directly from raw samples. No tuning on any date.

A discrepancy needs a source locator and a demonstrated consequence to
qualify as a consequential error. Only independently grounded corrections
could overturn F05. Otherwise retain the negative or limited verdict and
seek synchronized audio and movement on new dates.

From the root with the [listener dependencies](README.md#listener-depth),
the seven primary MATs, S01 dialogues and the pinned S19A CSV in D:

```sh
python3 -I experiments/listener_clock.py "$D" --details
```
