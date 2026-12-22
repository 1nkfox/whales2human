# Other whales after the wearer's coda: recorded outputs

Commands and inputs: [README](README.md#other-whales-after-the-wearers-coda). [Plan](other-shortage-plan.md). Outputs are verbatim.

## Self-tests

`python3 -I experiments/other_shortage.py "$D" --test`

```text
synthetic voice, ignores: HR 1.023
synthetic voice, holds back: HR 0.005
synthetic voice, credited: HR 0.739
self-tests passed
```

"Credited" hands 30% of the wearer's own codas to the listener, which otherwise ignores the wearer. It fakes a shortage, which is why the primary cohort keeps only codas far from the wearer's pulse interval.

## Gate, printed before scoring

`python3 -I experiments/other_shortage.py "$D" --gate`

```text
== Anchors: #548 recorded against recomputed
  all, one baseline per tag: silences 1774, starts 1617, joining cue O 275, E_own 156.3488; 0.711644, -0.419522, -0.097600, -0.065570, 0.296140: pass
  all, one baseline per voice: silences 1774, starts 1617, joining cue O 275, E_own 183.5428; 1.9233, 1.0288, 3.5954: pass
  without near, one baseline per voice: silences 1156, starts 1003, joining cue O 139, E_own 113.5446; 1.3766, 0.8249, 2.2971: pass
== Primary cohort (far codas, one baseline per voice): silences 1106, starts 957, voices 137, starts alone in their risk set 45
  non-wearer codas: duplicate flag 294, focal unknown 157, no follow-up 29, origin blocked 1, retained 1106, unknown end 9
  starts by date: 2014-04-16 22, 2014-04-24 19, 2015-03-02 523, 2015-03-19 53, 2015-03-26 116, 2015-03-31 62, 2015-04-01 20, 2015-04-07 23, 2015-04-10 63, 2016-04-12 36, 2016-05-12 16, 2016-05-13 4
GATE: pass
```
