# Counts before scoring

Committed before any model was fitted, and before anyone printed where the faint codas fall relative to wearer starts. [Plan](own-cycle-2018-robust-plan.md). Commands: `own_cycle_2018_robust.py "$D" --gate` and the independent `own_cycle_2018_robust_check.py "$D" --gate`. The two scripts print the same thresholds, pick counts, group counts, screen counts, previous-gap cuts and level counts.

## Arm A: faint click groups in the 19 clips

| | Count |
| --- | ---: |
| Picks at the faint threshold T_f | 3,376 |
| Unmarked picks (more than 50 ms from every annotated row) | 551 |
| Groups of 3–15 picks within 3 s | 42 |
| Loud (median level at or above the wearer threshold T_w; #404's subject, not added) | 3 |
| Faint | 39 |
| Faint groups flagged as echoes of an annotated row | 0 |
| Faint groups that match an annotated coda's rhythm | 8 |
| **Validated faint codas** | **8** |

The validated codas come from three clips: sw140a_Coda_3 (1), sw140a_Coda_15 (3) and sw140b_Coda_27 (4). The other faint groups sit in sw140a_Coda_15 (11 more), sw140b_Coda_25 (3), sw140b_Coda_27 (8 more), sw143a_Coda_4 (1) and sw143a_Coda_7 (8). T_f comes from the tag pool in sw140b_Coda_14 and in sw143a clips 1, 2, 4, 6 and 9, which have fewer than 20 annotated other-voice clicks. In sw140a_Coda_15 it is 0.0046, far below the other recordings (0.021–0.148), so that clip yields most of the unmarked picks.

**How strict the screens are, on the 241 annotated other-voice codas.** The echo rule would flag 1 of them against another annotated coda in the same clip. The repertoire rule keeps 215 (89%), matching another annotated coda's rhythm. So the repertoire screen also rejects about one real coda in nine, and it is the screen that decides here: it rejected 31 of the 39 faint groups, the echo screen none.

## Datasets

| | Added rows | Intervals | Events | Activity clusters | E_rot |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primary (T-738) | 0 | 244 | 234 | 28 | 58.64 |
| Arm A, validated faint codas | 8 | 244 | 234 | 26 | 57.68 |
| Arm A worst case, every faint group | 39 | 246 | 234 | 24 | 61.11 |

Adding the validated faint codas reduces the activity clusters from 28 to 26. The retained intervals and events stay the same. The worst case retains two more intervals, both censored. Every dataset meets the evidence floor (100 events and E_rot of at least 30).

## Arm B: previous-gap levels

Cuts at 3.100 s and 4.334 s, identical in the primary and Arm A datasets.

| Level | Previous gap | Intervals | Events |
| --- | --- | ---: | ---: |
| 0 | at most 3.100 s | 76 | 75 |
| 1 | 3.100–4.334 s | 75 | 70 |
| 2 | over 4.334 s | 74 | 70 |
| 3 | none: the first wearer coda of its clip, or one that starts before the previous wearer coda ends | 19 | 19 |

**Power, as in the plan.** At most 8 validated faint codas can add cue starts. The decision rests on rotations and T-465's gates, because the primary's clip interval already includes 1.
