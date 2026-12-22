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

## Scored run (verbatim), run once after the gate push

`python3 -I experiments/listener_rule.py "$D"`. The part before the scores repeats the gate above line for line.

```text
== Scores: T-465's end cue (shortage)
  B: events 696, O 65, E_own 67.710252 (O/E_own 0.959973); beta -0.082399, HR 0.920905 (date jackknife 0.721406 to 1.175574)
  C: events 842, O 80, E_own 88.358940 (O/E_own 0.905398); beta -0.149683, HR 0.860981 (date jackknife 0.672093 to 1.102956)
  D-wearer: events 645, O 61, E_own 75.401751 (O/E_own 0.809000); beta -0.310573, HR 0.733026 (date jackknife 0.593975 to 0.904631)
  D-pure: events 238, O 34, E_own 35.503531 (O/E_own 0.957651); beta -0.081853, HR 0.921407 (date jackknife 0.599586 to 1.415962)
  D-all: events 975, O 97, E_own 126.384111 (O/E_own 0.767502); beta -0.418067, HR 0.658318 (date jackknife 0.487930 to 0.888207)
  B on D's clusters: events 541, O 54, E_own 62.410630 (O/E_own 0.865237); beta -0.254936, HR 0.774966 (date jackknife 0.564685 to 1.063553)
== Scores: T-737's onset cue (joining)
  B: events 696, O 96, E_own 57.887154 (O/E_own 1.658399); beta 0.667724, HR 1.949795 (date jackknife 1.502147 to 2.530843); end cue in the same fit 0.852330
  C: events 842, O 116, E_own 72.566869 (O/E_own 1.598526); beta 0.591005, HR 1.805803 (date jackknife 1.534314 to 2.125331); end cue in the same fit 0.829864
  D-wearer: events 645, O 76, E_own 62.389089 (O/E_own 1.218162); beta 0.359666, HR 1.432851 (date jackknife 0.883368 to 2.324128); end cue in the same fit 0.709600
  D-pure: events 238, O 35, E_own 26.288240 (O/E_own 1.331394); beta 0.532241, HR 1.702743 (date jackknife 0.922491 to 3.142940); end cue in the same fit 1.019329
  D-all: events 975, O 147, E_own 116.154079 (O/E_own 1.265560); beta 0.407995, HR 1.503799 (date jackknife 1.238039 to 1.826608); end cue in the same fit 0.636633
  B on D's clusters: events 541, O 73, E_own 47.847435 (O/E_own 1.525683); beta 0.704324, HR 2.022480 (date jackknife 1.193336 to 3.427724); end cue in the same fit 0.771775
READING, shortage: undetermined (shortage)
READING, joining: undetermined (joining)
```

## Independent recount (verbatim)

`python3 -I experiments/listener_rule_check.py "$D"`. A separate agent (OpenAI GPT-6.2) wrote it from this plan, the plans of T-465, T-737 and T-1056 and the result pages of the first two. It did not read the scorer or the parents' code. It matches the scorer on every count, coefficient and interval printed by both.

```text
A T-465 silences=996 events=959 O=135 E_own=157.541304 beta=-0.247254 HR=0.780942 CI=0.633202–0.963154
A T-737 silences=1002 events=959 O=262 E_own=135.903082 beta=0.931412 HR=2.538089 CI=2.244610–2.869941 end_HR=0.767577
A' T-465 silences=996 events=959 O=110 E_own=110.973195 beta=-0.055351 HR=0.946153 CI=0.777334–1.151635
A' T-737 silences=1002 events=959 O=160 E_own=90.571404 beta=0.758462 HR=2.134990 CI=1.526258–2.986508 end_HR=0.762869
B listeners=19 own(wearer=1406,other=0) cue(wearer=0,other=1182) unknown(wearer=0,other=1128)
B T-465 silences=977 events=696 O=65 E_own=67.710252 beta=-0.082399 HR=0.920905 CI=0.721406–1.175574
B T-737 silences=985 events=696 O=96 E_own=57.887154 beta=0.667724 HR=1.949795 CI=1.502147–2.530843 end_HR=0.852330
C listeners=19 own(wearer=1191,other=447) cue(wearer=92,other=1182) unknown(wearer=123,other=681)
C T-465 silences=1082 events=842 O=80 E_own=88.358940 beta=-0.149683 HR=0.860981 CI=0.672093–1.102956
C T-737 silences=1096 events=842 O=116 E_own=72.566869 beta=0.591005 HR=1.805803 CI=1.534314–2.125331 end_HR=0.829864
D-wearer listeners=52 own(wearer=892,other=205) cue(wearer=34,other=551) unknown(wearer=44,other=322)
D-wearer T-465 silences=800 events=645 O=61 E_own=75.401751 beta=-0.310573 HR=0.733026 CI=0.593975–0.904631
D-wearer T-737 silences=804 events=645 O=76 E_own=62.389089 beta=0.359666 HR=1.432851 CI=0.883368–2.324128 end_HR=0.709600
D-pure listeners=30 own(wearer=438,other=11) cue(wearer=26,other=257) unknown(wearer=29,other=100)
D-pure T-465 silences=301 events=238 O=34 E_own=35.503531 beta=-0.081853 HR=0.921407 CI=0.599586–1.415962
D-pure T-737 silences=303 events=238 O=35 E_own=26.288240 beta=0.532241 HR=1.702743 CI=0.922491–3.142940 end_HR=1.019329
D-all listeners=94 own(wearer=925,other=772) cue(wearer=524,other=1120) unknown(wearer=71,other=590)
D-all T-465 silences=1235 events=975 O=97 E_own=126.384111 beta=-0.418067 HR=0.658318 CI=0.487930–0.888207
D-all T-737 silences=1245 events=975 O=147 E_own=116.154079 beta=0.407995 HR=1.503799 CI=1.238039–1.826608 end_HR=0.636633
B on D's clusters listeners=52 own(wearer=970,other=0) cue(wearer=0,other=551) unknown(wearer=0,other=527)
B on D's clusters T-465 silences=758 events=541 O=54 E_own=62.410630 beta=-0.254936 HR=0.774966 CI=0.564685–1.063553
B on D's clusters T-737 silences=762 events=541 O=73 E_own=47.847435 beta=0.704324 HR=2.022480 CI=1.193336–3.427724 end_HR=0.771775
```

It also reported where the plans can be read two ways, and the values under the other reading (its message, not a committed output):
- **A second voice exactly 0.10 ms away.** The plan keeps both voices as listeners. Requiring more than 0.10 ms gives 92 listeners instead of 94. Shortage HR: D-wearer 0.732, D-pure 0.924, D-all 0.660. Joining HR: 1.462, 1.798 and 1.530.
- **Unknown codas cut silences before T-465's duplicate test instead of after it.** Row C has 1,084 silences instead of 1,082 and HR 0.858 instead of 0.861.
- **A flagged coda and an unflagged own coda start together.** Counting the start as an event changes only the joining HR of D-all, 1.511 instead of 1.504.

## Post hoc (verbatim), written after the scores were seen

`python3 -I experiments/listener_rule_posthoc.py "$D"`. The anchors it prints first repeat the gate.

```text
activity clusters: 155, median 16 codas, maximum 295
recording dates with events: B 13, B within bouts 13, B on D's clusters 12, D-wearer 12, D-other 12, D-all 14
== Post hoc rows (counts)
  B within bouts: listeners 116 on 19 tags; own 1406 wearer + 0 other; cue 0 wearer + 959 other; unknown 0 wearer + 879 other
    own codas: focal unknown 0, unknown end 2, duplicate flag 365, own overlap 0, origin blocked 0, no follow-up 61, retained 978
    silences and events: T-465 978, 696; T-737 985, 696
  D-other: listeners 42 on 17 tags; own 33 wearer + 567 other; cue 490 wearer + 569 other; unknown 27 wearer + 268 other
    own codas: focal unknown 0, unknown end 3, duplicate flag 141, own overlap 9, origin blocked 0, no follow-up 12, retained 435
    silences and events: T-465 435, 330; T-737 441, 330
== shortage: remote recordings HR 0.437 (0.23 to 0.832)
  B: O 65, E_own 67.710252, HR 0.920905 (date jackknife 0.721406 to 1.175574); remote against it z -2.125, two-sided p 0.034
  B within bouts: O 65, E_own 73.121441, HR 0.819182 (date jackknife 0.524228 to 1.280090); remote against it z -1.574, two-sided p 0.116
  B on D's clusters: O 54, E_own 62.410630, HR 0.774966 (date jackknife 0.564685 to 1.063553); remote against it z -1.567, two-sided p 0.117
  D-wearer: O 61, E_own 75.401751, HR 0.733026 (date jackknife 0.593975 to 0.904631); remote against it z -1.499, two-sided p 0.134
  D-other: O 36, E_own 50.982360, HR 0.569745 (date jackknife 0.348997 to 0.930120); remote against it z -0.643, two-sided p 0.520
  D-all: O 97, E_own 126.384111, HR 0.658318 (date jackknife 0.487930 to 0.888207); remote against it z -1.132, two-sided p 0.257
== joining: remote recordings HR 1.114 (0.686 to 1.764)
  B: O 96, E_own 57.887154, HR 1.949795 (date jackknife 1.502147 to 2.530843); remote against it z -2.034, two-sided p 0.042
  B within bouts: O 96, E_own 65.421982, HR 1.962580 (date jackknife 1.258798 to 3.059841); remote against it z -1.712, two-sided p 0.087
  B on D's clusters: O 73, E_own 47.847435, HR 2.022480 (date jackknife 1.193336 to 3.427724); remote against it z -1.651, two-sided p 0.099
  D-wearer: O 76, E_own 62.389089, HR 1.432851 (date jackknife 0.883368 to 2.324128); remote against it z -0.730, two-sided p 0.465
  D-other: O 71, E_own 53.764990, HR 1.706093 (date jackknife 1.145375 to 2.541310); remote against it z -1.352, two-sided p 0.176
  D-all: O 147, E_own 116.154079, HR 1.503799 (date jackknife 1.238039 to 1.826608); remote against it z -1.151, two-sided p 0.250
== Within the tags: listeners that are mostly not the wearer (D-other) against the wearer
   (approximate: both come from the same recordings)
  shortage, against B: HR ratio 0.619, z -1.719, two-sided p 0.086
  shortage, against B on D's clusters: HR ratio 0.735, z -1.033, two-sided p 0.301
  shortage, against D-wearer: HR ratio 0.777, z -0.926, two-sided p 0.354
  joining, against B: HR ratio 0.875, z -0.549, two-sided p 0.583
  joining, against B on D's clusters: HR ratio 0.844, z -0.504, two-sided p 0.614
  joining, against D-wearer: HR ratio 1.191, z 0.546, two-sided p 0.585
```

## Push times (fork activity log)

- 2026-12-22T00:53:54Z branch_creation 4ef04714
- 2026-12-22T00:57:32Z push 690a5848

The plan is 4ef04714 and the gate is 690a5848. Scoring ran from 00:57:51 to 00:58:10 UTC (local clock).

## Addendum gate, printed before scoring

[Addendum plan](listener-rule-addendum.md), pushed first (c6d24380). `python3 -I experiments/listener_rule_addendum.py "$D" --gate`

```text
tags, listeners mostly not the wearer: 42; cues that are the wearer's: 490
  cues in another voice: 699, of which 74 carry the listener's own label (0.106)
  cues scattered: 360, of which 177 carry the listener's own label (0.492)
remote recordings, listeners 27: cues in another voice 544, scattered 848; recordings with two or more listeners 6
== Anchors: recorded against recomputed
  R0, end cue: O 20, E_own 33.03, HR 0.437: pass
  R0, onset cue: O 26, E_own 25.425056, HR 1.114375: pass
  T0, end cue: O 36, E_own 50.982360, HR 0.569745: pass
  T0, onset cue: O 71, E_own 53.764990, HR 1.706093: pass
GATE: pass
```

The plan says 178 scattered cues carry the listener's own label. The quick look behind it broke a label tie by file order; the plan's rule (the lower number) gives 177.
