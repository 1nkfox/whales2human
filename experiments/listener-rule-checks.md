# T-1056's listener rule on tags with known wearers: recorded outputs

Commands and inputs: [README](README.md#listener-rule-on-known-wearers). [Plan](listener-rule-plan.md). Outputs are verbatim.

## Self-tests

`python3 -I experiments/listener_rule.py "$D" --test`

```text
synthetic listener that ignores others: HR 1.080; with a quarter of its codas misread 0.432
self-tests passed
```

The synthetic listener never restarts within 2 s of its own coda, so it shows the direction of the error, not its size on real whales.

## Gate, printed before scoring

`python3 -I experiments/listener_rule.py "$D" --gate`

```text
inputs: S19A, S01 and the three modules match their SHA-256; codas 3933, tags with wearer labels 22
== Anchors: published against recomputed
  A, T-465: O 135, E_own 157.54, HR 0.781 | O 135, E_own 157.541304, HR 0.780942: pass
  A', T-465, near removed: O 110, E_own 110.97, HR 0.946 | O 110, E_own 110.973195, HR 0.946153: pass
  A, T-737: O 262, E_own 135.90, HR 2.54 | O 262, E_own 135.903082, HR 2.538089: pass
  A', T-737, unlike or unknown: O 160, E_own 90.5714, HR 2.1350 | O 160, E_own 90.571404, HR 2.134990: pass
== Rows (counts only)
  B: listeners 19 on 19 tags; own 1406 wearer + 0 other; cue 0 wearer + 1182 other; unknown 0 wearer + 1128 other
    own codas: focal unknown 0, unknown end 2, duplicate flag 369, own overlap 0, origin blocked 0, no follow-up 58, retained 977
    silences and events: T-465 977, 696; T-737 985, 696
  C: listeners 19 on 19 tags; own 1191 wearer + 447 other; cue 92 wearer + 1182 other; unknown 123 wearer + 681 other
    own codas: focal unknown 0, unknown end 3, duplicate flag 375, own overlap 120, origin blocked 0, no follow-up 58, retained 1082
    silences and events: T-465 1082, 842; T-737 1096, 842
  D-wearer: listeners 52 on 19 tags; own 892 wearer + 205 other; cue 34 wearer + 551 other; unknown 44 wearer + 322 other
    own codas: focal unknown 0, unknown end 4, duplicate flag 169, own overlap 96, origin blocked 0, no follow-up 28, retained 800
    silences and events: T-465 800, 645; T-737 804, 645
  D-pure: listeners 30 on 16 tags; own 438 wearer + 11 other; cue 26 wearer + 257 other; unknown 29 wearer + 100 other
    own codas: focal unknown 0, unknown end 1, duplicate flag 132, own overlap 2, origin blocked 0, no follow-up 13, retained 301
    silences and events: T-465 301, 238; T-737 303, 238
  D-all: listeners 94 on 20 tags; own 925 wearer + 772 other; cue 524 wearer + 1120 other; unknown 71 wearer + 590 other
    own codas: focal unknown 0, unknown end 7, duplicate flag 310, own overlap 105, origin blocked 0, no follow-up 40, retained 1235
    silences and events: T-465 1235, 975; T-737 1245, 975
  B on D's clusters: listeners 52 on 19 tags; own 970 wearer + 0 other; cue 0 wearer + 551 other; unknown 0 wearer + 527 other
    own codas: focal unknown 0, unknown end 2, duplicate flag 180, own overlap 0, origin blocked 0, no follow-up 30, retained 758
    silences and events: T-465 758, 541; T-737 762, 541
GATE: pass
```
