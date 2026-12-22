# T-1099: recorded outputs

Verbatim outputs of [`in_step.py`](in_step.py), in the order they were produced. [Plan](in-step-plan.md).

## Before scoring

Self-tests (`--test`). Two simulated whales per tag time themselves by each other for 260 rounds; the true pull of the listener is 0, 0.4, 0, 0.4 and 0:

```text
  toy, own clocks: pull -0.015, HR 0-1 s 1.02, given the last rounds 1.03
  toy, only the listener corrects: pull +0.413, HR 0-1 s 1.91, given the last rounds 1.03
  toy, only the other corrects: pull +0.023, HR 0-1 s 0.84, given the last rounds 0.94
  toy, both correct: pull +0.445, HR 0-1 s 1.63, given the last rounds 1.09
  toy, both join: pull -0.057, HR 0-1 s 1.55, given the last rounds 1.58
self-tests passed
```

Gate (`--gate`):

```text
== Anchors: this script's counts and risk rows, and the parents' recorded hazard ratios recomputed
  S19A wearer: silences 1002, starts 959, risk rows 100565, parent's HR 0.775679: pass
  S04 wearer: silences 244, starts 234, risk rows 12406, parent's HR 0.676369: pass
  S19A others: silences 1774, starts 1617, risk rows 103716, parent's HR 0.729940: pass
== Exposure, whether or not a start followed
  latest cue coda began 0.2-1.6 s ago: risk rows 27393, still running 17934, over for less than 2 s 9459, over for longer 0
  latest cue coda began 1.6-4.0 s ago: risk rows 65649, still running 81, over for less than 2 s 28041, over for longer 37527
  cue codas 3682 in 370 blocks; SD of duration 0.390 s, within blocks 0.249 s
  2014-2016 codas that begin within 1.6 s of the previous coda with their own label: 11
GATE: pass
== Exposure, whether or not a start followed
  275 rows of the others left out as one coda with the listener's; 3407 remain, 2571 of them clear
  2999 silences (21 ended within the last round and are left out), 2800 starts, 2190 of them clear
  1150 silences with another start within 1.5 s of the listener's last; offsets in quarter seconds from -1.5 s: 27 48 70 109 153 174 175 146 104 69 46 29; SD 0.631 s
  own rhythm: no interval 509, only one 404, steady 592, middling 490, unsteady 1004
  others' rhythm: no interval 1509, only one 274, steady 328, middling 258, unsteady 630
GATE: pass
```

Simulated listeners on the real silences (`--worlds 18`):

```text
== 18 simulated data sets per world: mean (SD) of the pull and geometric means of hazard ratios
  own clock only: pull -0.033 (0.042); HR 0-1 s own silence only 1.17, + own rhythm 1.05, + pull 1.06, + others' last rounds 1.05 (SD of log 0.05); 1-2 s 1.05, 2-3 s 1.06; clear pairs 0-0.15 s 0.95 (0.23), 0.15-1 s 1.03 (0.07)
  pull 0.25: pull +0.236 (0.046); HR 0-1 s own silence only 1.21, + own rhythm 1.10, + pull 1.04, + others' last rounds 1.04 (SD of log 0.06); 1-2 s 1.07, 2-3 s 1.05; clear pairs 0-0.15 s 1.01 (0.18), 0.15-1 s 1.03 (0.07)
  pull 0.5: pull +0.479 (0.044); HR 0-1 s own silence only 1.28, + own rhythm 1.17, + pull 1.06, + others' last rounds 1.05 (SD of log 0.06); 1-2 s 1.06, 2-3 s 1.03; clear pairs 0-0.15 s 1.01 (0.11), 0.15-1 s 1.04 (0.10)
  aims halfway to the others' next start: pull +0.256 (0.050); HR 0-1 s own silence only 1.27, + own rhythm 1.17, + pull 1.11, + others' last rounds 1.07 (SD of log 0.08); 1-2 s 1.10, 2-3 s 0.98; clear pairs 0-0.15 s 1.03 (0.20), 0.15-1 s 1.07 (0.08)
  aims at the others' next start: pull +0.534 (0.070); HR 0-1 s own silence only 1.23, + own rhythm 1.14, + pull 1.06, + others' last rounds 1.05 (SD of log 0.06); 1-2 s 1.06, 2-3 s 0.98; clear pairs 0-0.15 s 1.02 (0.17), 0.15-1 s 1.04 (0.06)
  joins 30% of current starts after 0.15-1 s: pull -0.023 (0.046); HR 0-1 s own silence only 1.83, + own rhythm 1.67, + pull 1.68, + others' last rounds 1.67 (SD of log 0.05); 1-2 s 1.04, 2-3 s 0.96; clear pairs 0-0.15 s 1.04 (0.14), 0.15-1 s 1.84 (0.07)
  the same with a pull of 0.5: pull +0.459 (0.052); HR 0-1 s own silence only 1.89, + own rhythm 1.74, + pull 1.59, + others' last rounds 1.58 (SD of log 0.06); 1-2 s 0.98, 2-3 s 0.93; clear pairs 0-0.15 s 0.99 (0.14), 0.15-1 s 1.77 (0.08)
  an unheard trigger sets off both, 20% of rounds: pull +0.038 (0.073); HR 0-1 s own silence only 2.35, + own rhythm 2.19, + pull 2.18, + others' last rounds 2.16 (SD of log 0.06); 1-2 s 1.65, 2-3 s 1.60; clear pairs 0-0.15 s 2.65 (0.14), 0.15-1 s 1.91 (0.07)
```
