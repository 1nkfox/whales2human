# Matched replies and the tag wearer: counts before scoring

Printed by `matched_wearer.py` at the commit that adds this file, before any model was fitted on real data. Inputs as in [the plan](matched-wearer-plan.md).

Self-tests (`--test`):

```text
synthetic null world: 1600 intervals, matched cue codas 609, Delta -0.041 (HR m 1.022, u 1.065)
synthetic match world: 1600 intervals, matched cue codas 576, Delta 0.393 (HR m 1.371, u 0.925)
self-tests passed
```

Gate (`--gate`):

```text
S19A: intervals 1002, starts 959, dates 14
S04: intervals 244, starts 234, dates 2
other codas sharing an end time with the previous one: 0
Primary rule: cue codas ending inside retained silences: S04: matched 37, unmatched 97, unknown 0; S19A: matched 455, unmatched 381, unknown 0; W clicks 3-4: matched 8, unmatched 61, unknown 0; W clicks 5: matched 478, unmatched 260, unknown 0; W clicks 6-40: matched 6, unmatched 157, unknown 0
Secondary rule (click count): cue codas ending inside retained silences: S04: matched 40, unmatched 94, unknown 0; S19A: matched 491, unmatched 345, unknown 0; W clicks 3-4: matched 8, unmatched 61, unknown 0; W clicks 5: matched 515, unmatched 223, unknown 0; W clicks 6-40: matched 8, unmatched 155, unknown 0
permutation units (tag x cluster with a known-status cue coda): 75
evidence floor (>= 50 matched and >= 50 unmatched cue codas): met
```

Matched cue codas follow 5-click wearer codas in 478 of 492 cases, so matching here is mostly a 5-click coda answered by a 5-click coda of the same rhythm. The pre-registered strata by the wearer coda's click count compare matched and unmatched cues after wearer codas of the same length.
