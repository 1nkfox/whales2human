# T-1085 recorded outputs · Does it matter whether the other whale's coda has ended?

[Plan](coda-end-plan.md) · [scorer](coda_end.py) · [#1085](https://github.com/DenisSergeevitch/whales2human/pull/1085). Outputs are verbatim.

## Gate, before scoring

`python3 -I experiments/coda_end.py "$D" --gate`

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
```

## Power, before scoring

`python3 -I experiments/coda_end.py "$D" --power 200 --procs 6`

```text
== 200 simulated data sets per world: share with p <= 0.05, by direction
  nothing matters: end edge, more starts while running 0.04, fewer 0.01, mean z +0.06; release edge, more 0.01, fewer 0.03, mean z -0.10
  locked to the start, HR 1.9 then 0.73: end edge, more starts while running 0.03, fewer 0.03, mean z +0.02; release edge, more 0.01, fewer 0.01, mean z -0.05
  locked to the end, HR 1.9 then 0.73: end edge, more starts while running 0.96, fewer 0.00, mean z +4.01; release edge, more 0.00, fewer 0.16, mean z -1.39
  the same, the end noticed 0.3 s late: end edge, more starts while running 0.93, fewer 0.00, mean z +3.69; release edge, more 0.00, fewer 0.31, mean z -1.76
  joining locked to the end, no holding back: end edge, more starts while running 0.73, fewer 0.00, mean z +2.83; release edge, more 0.03, fewer 0.05, mean z -0.25
  joining locked to the start, holding back 0.73 to the end: end edge, more starts while running 0.14, fewer 0.00, mean z +1.46; release edge, more 0.01, fewer 0.19, mean z -1.39
  long codas come in busy bouts: end edge, more starts while running 0.03, fewer 0.04, mean z -0.16; release edge, more 0.03, fewer 0.03, mean z +0.04
  25% of cue codas are the listener's own: end edge, more starts while running 0.04, fewer 0.01, mean z +0.09; release edge, more 0.00, fewer 0.40, mean z -2.15
  40% of overlapping starts missed: end edge, more starts while running 0.00, fewer 0.56, mean z -2.46; release edge, more 0.01, fewer 0.03, mean z +0.15
```
