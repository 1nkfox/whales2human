# T-300 · Does the forecast survive separating its five-minute windows?

21 December 2026 UTC · @lazarevtill with OpenAI Codex

I know the [same-whale choices](../theories/failed/buzz-choice.md).
The same symbol can change sides and a single turn can win many
comparisons. The old 60 origins shifted overlapping minute decisions.
This time score each decision directly and use **disjoint histories
and outcomes within a pass**, with the same time cuts on all wearers
of a date. These are exploratory measurements on spent records.

## First try to identify the same train

Screen each PR since #423, both Atlantic pairs (197a/b and 206a/c),
the archive destinations in Palka and Johnson §4, and the Azores.
Require a feeding buzz attributed to A with a direct match in B's
audio on a checked clock, competing callers and echoes ruled out,
covered control audio and B's depth at ≤3 s throughout [t−240,t+60].
For fresh qualifying pairs apply the [original plan](buzz-slowing-plan.md)
once per untouched date. File descriptions, a cruise match, cable
audio and shared recording time cannot verify an arrival.

## If no new date qualifies

Use the [same three sets of clocks and marks](buzz-grid-plan.md).
At time t, require the Travel guards from the [previous analysis](buzz-choice-plan.md)
without its greedy spacing. Forecast a reversal over the next
minute from all pressure samples. Require 10 m back from the extreme
and 3 m further back over the final 15 s, as before. An earlier
mark on exactly one other stream in [t−180,t−120) multiplies the
predicted odds by 1.5. A blank makes no change. Exclude two marked
companions from testing. No inference of silence. The same pre-cue
minute [t−240,t−180] ends before the mark window.

Take **every** possible cut on the coarsest common clock, 3 s.
For phase h in 0,3,…,297 s use only t congruent to h modulo 300
on each date's original clock. No overlapping intervals within
recipient apart from shared endpoints. The same phase across dates
is a reproducible indexing choice, not physical synchrony. For each
cut run the three movement forecasts below in order. Pass number
is h+1, h+2 or h+3. Thus 300 different comparisons exhaust this
design. They share whales, marks and turns across passes. No search
for an optimal cut, new thresholds or number of wins.

## Three forecasts before seeing the marks

Learn a turn probability from the **other dates only** at the same
phase, all eligible pressure decisions regardless of marks. Train
a logistic regression with a fixed quadratic penalty. Minimize
summed negative log likelihood plus half the sum of squared
coefficients, including the intercept's deviation from log odds
log(1/9). All other penalties are centered on zero. The intercept
prior regularizes phases with no training turns. No scaling learned
on the test date. Report donor counts and turns.

1. **Pace** uses direction (+1 descending), log of speed in last
   minute divided by speed in final 15 s and log of speed in previous
   minute divided by speed in last minute. All speeds positive.
2. **Path** adds depth /500 m, last minute speed in m/s, signed
   progress along the travel direction in the last 3 s /3 m, and
   fall in speed between consecutive 30 s halves / last minute speed.
3. **Dive** adds to Path the time continuously at ≥100 m /600 s,
   distance below the shallowest depth in that interval /500 m,
   distance back from the deepest /500 m, and log of mean speed
   over the pre-cue minute divided by speed in its last 15 s.
   Left-censor at the start of the available trace.

## Falsification and stopping

Measure probability error (Brier) before and after on the same
scored decisions. Give dates equal weight. Report every pass,
all decisions including missed turns and double marks, counts by
wearer and date, and influential date and recipient omissions.
For each pass challenge the saving against the same odds increase
on everyone, against marks from [t+60,t+120) on common covered
alarms, and all joint nonzero minute rotations on each date as
[before](buzz-grid-plan.md). Omit previously studied May windows
within 300 s of 2728, 4980, 11935 or 15240 s as a diagnostic.
Repeat the scoring with a stricter outcome requiring ≥3 m advance
and ending ≥3 m behind t as in Cross. Keep the forecast fixed.

Require ≥10 marked decisions and ≥2 marked turns across ≥2 dates.
Nonpositive equal-date saving with support defeats the adjustment.
A candidate needs ≥.01 saved, positive saving after each date
omission, better than the universal increase and strictly better
than 95% of rotations on every scored date. Otherwise inconclusive.
Ignore dates with no scored opportunities in averages. Never
interpret missing shifts as wins. Show the entire phase range,
not binomial errors over cuts. Count distinct turn peaks across
phases. For each model also aggregate by summing errors and counts
across all phases within date before averaging dates. Repeat with
each date assigned its own best and worst phase to bound dependence
on arbitrary clock origins. No replication claim. Independently
verify cases and scores and stop with the recording gap.

Replay from the checkout with the pinned environment and
`python -m experiments.buzz_blocks GULF DOMINICA --cases`.

## Two diagnostics after inspecting the 300 scores

Fifteen apparent gains reached .01, all in five neighboring cuts
with a single May decision at the same plotted turn. Even where
two dates had marked turns, fewer than ten decisions carried a mark.
Keep the original verdicts. Before computing either diagnostic:

- Remove just the May windows sharing time with the example at
  2728 s (absolute start difference <300 s). Keep predictions fixed,
  omit empty dates and recount gains reaching .01. Check the mark
  columns directly at the last favorable cut and the next tick.
- A shared phase across dates could suppress support artificially.
  Count all 100³ combinations of separately chosen date cuts that
  could meet the two minimum counts. Count opportunities only.
  This does not fit models to any new combination, select a phase
  or treat those combinations as new experiments. The earlier
  best/worst bounds combine observed date contributions with
  predictions frozen, not refits at independently shifted origins.

These checks diagnose leverage and the design. They cannot promote
a forecast. The 300 fixed tests remain the only scored passes.
