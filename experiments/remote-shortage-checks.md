# T-1056 · Self-tests and gate, recorded before scoring

The [plan](remote-shortage-plan.md) was frozen at a08bccc1. The scorer is
[remote_shortage.py](remote_shortage.py). `DATA_DIR` holds `Remote/`, `S04/` and
`t465/own_cycle.py` (SHA-256 `d73c77da…`); every input is checked against its manifest.
Python 3.13.3, numpy 2.3.5, scipy 1.16.3, soundfile 0.13.1, xlrd 2.0.2.

## Self-tests

```sh
python3 -I experiments/remote_shortage.py "$DATA_DIR" --test
```

They cover the IPI estimator on synthetic three-pulse clicks with IPIs of 2.1234, 3.2468 and 4.4321 ms,
recovered within 0.005 ms. A click too close to the file start is skipped. The identity rule is tested on
hand-made IPI lists, as are encounters and the reported grouping. Censoring at an unknown coda applies only
when E < s < stop. The tests also cover the verdict rule and two synthetic listener worlds built from
`make_row` rows. The first line comes from T-465's own self-tests. Output, 30 s:

```
self-tests passed
  synthetic withhold: events 681, O 0, E_own 346.32, beta -4.992
  synthetic ignore: events 809, O 365, E_own 356.34, beta 0.050
self-tests passed
```

## Choices where the plan is silent

Each was fixed before scoring. None depends on timing between whales.

1. The envelope is the Hilbert transform of the −0.5 to +8 ms segment itself, as in the plan author's reference.
2. Lags are whole samples from ceil(1.8 ms × rate) to floor(5.0 ms × rate), inclusive.
3. Pulse and envelope windows are rounded to whole samples. A click whose windows leave the file is not used.
4. Click agreement counts the clicks that were used. "At least 4 clicks" counts annotated clicks.
5. In the split-half check, odd clicks are the 1st, 3rd and so on. A coda with no IPI on one half is counted and left out (none here).
6. A listener's timeline is named `<recording> <centre to 3 decimals>`. Timelines therefore sort by recording and then by ascending centre, and this order sets T-465's rotation draw order.
7. A censoring is attributed to the cluster end when the stop equals the cluster's end, to an unknown coda when the plan's rule applies, and otherwise to "other" (the 60 s cap).
8. The reported encounter grouping chains numbers within one year (CETI22 or CETI23). Every chain here spans at most 5, so chaining gives the same groups as a span limit. The grouping recomputes the held-out gain, the jackknife, the per-group β and β without the largest group, and it reuses the rotation p values, because the strata do not change.
9. Strict identity keeps the cue rule at ≥ 0.10 ms. When unknown codas become cues, the remaining unknown codas, those within 0.10 ms with an IPI, still censor.
10. The 19 S04 clips are T-738's sample clips. `sw140b_Coda_19.flac` is present but not among them. Gate 4 also prints a reliable-only line.

## Gate output, printed before scoring

No β, O or E_own was computed. E_rot comes from T-465's 499 seeded rotations. Runtime was 13 s.

```sh
python3 -I experiments/remote_shortage.py "$DATA_DIR" --gate
```

```
inputs: t465/own_cycle.py and the 66 Remote files match their SHA-256; worksheets 33, codas (rows with >= 2 clicks) 1184, encounters 27
codas with an IPI 1184, reliable (>= 4 clicks, click agreement >= 0.6) 877
== Gate 1: instrument precision (reliable codas with >= 6 clicks, odd against even clicks)
  CETI23-038: codas 3, median |odd - even| 0.0041 ms
  CETI23-070: codas 1, median |odd - even| 0.0096 ms
  CETI23-086: codas 3, median |odd - even| 0.0115 ms
  CETI23-093b: codas 2, median |odd - even| 0.0046 ms
  CETI23-104: codas 3, median |odd - even| 0.0024 ms
  CETI23-109: codas 5, median |odd - even| 0.0056 ms
  CETI23-157: codas 5, median |odd - even| 0.0113 ms
  CETI23-163: codas 3, median |odd - even| 0.0022 ms
  CETI23-163b: codas 3, median |odd - even| 0.0021 ms
  CETI23-163c: codas 4, median |odd - even| 0.0044 ms
  CETI23-164: codas 10, median |odd - even| 0.0194 ms
  CETI23-184: codas 4, median |odd - even| 0.0209 ms
  CETI23-190: codas 5, median |odd - even| 0.0085 ms
  CETI23-203: codas 7, median |odd - even| 0.0016 ms
  CETI23-203b: codas 6, median |odd - even| 0.0059 ms
  CETI23-205: codas 3, median |odd - even| 0.0349 ms
  CETI23-213: codas 5, median |odd - even| 0.0028 ms
  CETI23-221: codas 1, median |odd - even| 0.0103 ms
  CETI23-222: codas 42, median |odd - even| 0.0052 ms
  CETI23-223: codas 29, median |odd - even| 0.0041 ms
  CETI23-224: codas 23, median |odd - even| 0.0089 ms
  CETI23-225: codas 10, median |odd - even| 0.0071 ms
  CETI23-232: codas 8, median |odd - even| 0.0057 ms
  CETI23-239: codas 1, median |odd - even| 0.0070 ms
  all: codas 186 (0 more lack an IPI on one half), median |odd - even| 0.0055 ms, within 0.02 ms 0.855; limit 0.02 ms: pass
== Gate 2: coverage (identity rule per recording)
  CETI22-027: codas 91, reliable 79; voices 2.394 (n 41, width 0.0142), 3.101 (n 8, width 0.0031), 3.199 (n 30, width 0.0162)
    listener 2.394 (width 0.0142): own 36, cue 38, unknown 17
  CETI23-037: codas 80, reliable 43; voices 2.813 (n 10, width 0.0229), 3.145 (n 17, width 0.0139)
    listener 2.813 (width 0.0229): own 10, cue 33, unknown 37
    listener 3.145 (width 0.0139): own 17, cue 24, unknown 39
  CETI23-038: codas 44, reliable 17; voices none
  CETI23-070: codas 7, reliable 6; voices none
  CETI23-086: codas 7, reliable 6; voices none
  CETI23-093: codas 11, reliable 9; voices none
  CETI23-093b: codas 5, reliable 5; voices none
  CETI23-104: codas 8, reliable 4; voices none
  CETI23-109: codas 26, reliable 17; voices 2.693 (n 9, width 0.0272)
    listener 2.693 (width 0.0272): own 8, cue 8, unknown 10
  CETI23-116: codas 8, reliable 5; voices none
  CETI23-131: codas 7, reliable 7; voices none
  CETI23-157: codas 18, reliable 14; voices 3.117 (n 14, width 0.0183)
    listener 3.117 (width 0.0183): own 14, cue 0, unknown 4
  CETI23-163: codas 12, reliable 6; voices none
  CETI23-163b: codas 7, reliable 3; voices none
  CETI23-163c: codas 8, reliable 4; voices none
  CETI23-164: codas 17, reliable 10; voices 3.644 (n 8, width 0.0127)
    listener 3.644 (width 0.0127): own 8, cue 2, unknown 7
  CETI23-181: codas 7, reliable 5; voices none
  CETI23-184: codas 13, reliable 13; voices 3.124 (n 12, width 0.0087)
    listener 3.124 (width 0.0087): own 11, cue 0, unknown 2
  CETI23-190: codas 16, reliable 12; voices none
  CETI23-192: codas 8, reliable 7; voices none
  CETI23-203: codas 102, reliable 69; voices 2.652 (n 27, width 0.0130), 3.122 (n 27, width 0.0174)
    listener 2.652 (width 0.0130): own 25, cue 42, unknown 35
    listener 3.122 (width 0.0174): own 24, cue 42, unknown 36
  CETI23-203b: codas 41, reliable 32; voices 3.162 (n 17, width 0.0285)
    listener 3.162 (width 0.0285): own 10, cue 18, unknown 13
  CETI23-203c: codas 19, reliable 15; voices none
  CETI23-205: codas 11, reliable 10; voices 2.728 (n 9, width 0.0169)
    listener 2.728 (width 0.0169): own 9, cue 0, unknown 2
  CETI23-213: codas 25, reliable 21; voices 2.901 (n 18, width 0.0294)
    listener 2.901 (width 0.0294): own 13, cue 3, unknown 9
  CETI23-213b: codas 9, reliable 7; voices none
  CETI23-221: codas 6, reliable 6; voices none
  CETI23-222: codas 172, reliable 147; voices 1.825 (n 21, width 0.0133), 2.176 (n 18, width 0.0179), 2.753 (n 94, width 0.0656), 3.491 (n 8, width 0.0030)
    listener 1.825 (width 0.0133): own 19, cue 126, unknown 27
    listener 2.176 (width 0.0179): own 17, cue 129, unknown 26
    listener 3.491 (width 0.0030): own 9, cue 138, unknown 25
  CETI23-223: codas 208, reliable 129; voices 2.867 (n 43, width 0.0312), 3.495 (n 12, width 0.0201), 4.520 (n 9, width 0.0133), 4.698 (n 16, width 0.0361), 4.962 (n 8, width 0.0179)
    listener 2.867 (width 0.0312): own 28, cue 98, unknown 82
    listener 3.495 (width 0.0201): own 11, cue 117, unknown 80
    listener 4.520 (width 0.0133): own 8, cue 120, unknown 80
    listener 4.962 (width 0.0179): own 8, cue 120, unknown 80
  CETI23-224: codas 97, reliable 89; voices 2.712 (n 20, width 0.0206), 2.884 (n 10, width 0.0217), 3.269 (n 18, width 0.0153), 3.417 (n 35, width 0.0247)
    listener 2.712 (width 0.0206): own 14, cue 67, unknown 16
    listener 2.884 (width 0.0217): own 10, cue 77, unknown 10
    listener 3.269 (width 0.0153): own 16, cue 71, unknown 10
    listener 3.417 (width 0.0247): own 22, cue 58, unknown 17
  CETI23-225: codas 52, reliable 45; voices 2.879 (n 15, width 0.0134), 3.481 (n 21, width 0.0269)
    listener 2.879 (width 0.0134): own 13, cue 30, unknown 9
    listener 3.481 (width 0.0269): own 14, cue 26, unknown 12
  CETI23-232: codas 10, reliable 10; voices 3.343 (n 10, width 0.0135)
    listener 3.343 (width 0.0135): own 10, cue 0, unknown 0
  CETI23-239: codas 32, reliable 25; voices 3.404 (n 21, width 0.0340)
    listener 3.404 (width 0.0340): own 16, cue 5, unknown 11
  listeners 27 in 16 recordings; own 400, cue 1392, unknown 696; encounters with a listener 15 (CETI22-027, CETI23-037, CETI23-109, CETI23-157, CETI23-164, CETI23-184, CETI23-203, CETI23-205, CETI23-213, CETI23-222, CETI23-223, CETI23-224, CETI23-225, CETI23-232, CETI23-239); at least 3: pass
== Gate 3: volume
own codas: focal unknown 0, unknown end 0, duplicate flag 0, own overlap 69, origin blocked 0, no follow-up 10, retained 321; sum 400
silences 321, events 192, censored 129 (cluster end 4, unknown coda 124, other 1); activity clusters 34
-- by encounter: silences, events, E_rot
   CETI22-027: 36, 31, 8.819639
   CETI23-037: 13, 0, 0.000000
   CETI23-109: 8, 3, 0.563126
   CETI23-157: 11, 8, 0.000000
   CETI23-164: 7, 4, 0.282565
   CETI23-184: 6, 5, 0.000000
   CETI23-203: 52, 32, 8.597194
   CETI23-205: 7, 6, 0.000000
   CETI23-213: 9, 5, 0.484970
   CETI23-222: 43, 22, 11.673347
   CETI23-223: 53, 27, 10.410822
   CETI23-224: 29, 15, 5.292585
   CETI23-225: 25, 18, 6.995992
   CETI23-232: 8, 8, 0.000000
   CETI23-239: 14, 8, 0.657315
-- by listener: silences, events, E_rot
   CETI22-027 2.394: 36, 31, 8.819639
   CETI23-037 2.813: 5, 0, 0.000000
   CETI23-037 3.145: 8, 0, 0.000000
   CETI23-109 2.693: 8, 3, 0.563126
   CETI23-157 3.117: 11, 8, 0.000000
   CETI23-164 3.644: 7, 4, 0.282565
   CETI23-184 3.124: 6, 5, 0.000000
   CETI23-203 2.652: 24, 16, 4.026052
   CETI23-203 3.122: 20, 12, 3.210421
   CETI23-203b 3.162: 8, 4, 1.360721
   CETI23-205 2.728: 7, 6, 0.000000
   CETI23-213 2.901: 9, 5, 0.484970
   CETI23-222 1.825: 17, 9, 4.631263
   CETI23-222 2.176: 17, 7, 3.725451
   CETI23-222 3.491: 9, 6, 3.316633
   CETI23-223 2.867: 27, 18, 6.669339
   CETI23-223 3.495: 11, 4, 1.699399
   CETI23-223 4.520: 7, 3, 1.218437
   CETI23-223 4.962: 8, 2, 0.823647
   CETI23-224 2.712: 7, 2, 0.745491
   CETI23-224 2.884: 5, 2, 0.703407
   CETI23-224 3.269: 8, 4, 1.521042
   CETI23-224 3.417: 9, 7, 2.322645
   CETI23-225 2.879: 12, 8, 3.408818
   CETI23-225 3.481: 13, 10, 3.587174
   CETI23-232 3.343: 8, 8, 0.000000
   CETI23-239 3.404: 14, 8, 0.657315
rotations 499: E_rot 53.777555; evidence floor (events >= 100, E_rot >= 30): met
== Gate 4, reported and not a gate: the estimator on 19 S04 clips against `IPI [ms]`
  wearer codas, all: n 274, median |audio - sheet| 0.0400 ms, within 0.05 ms 0.569, within 0.10 ms 0.788
  wearer codas, reliable: n 256, median |audio - sheet| 0.0377 ms, within 0.05 ms 0.590, within 0.10 ms 0.816
  wearer codas, split-half (reliable, >= 6 clicks): n 95, median |odd - even| 0.0037 ms
  other codas, all: n 241, median |audio - sheet| 0.0889 ms, within 0.05 ms 0.349, within 0.10 ms 0.523
  other codas, reliable: n 170, median |audio - sheet| 0.0590 ms, within 0.05 ms 0.418, within 0.10 ms 0.612
  other codas, split-half (reliable, >= 6 clicks): n 29, median |odd - even| 0.0044 ms
  rows with no Focal label: 0; rows 515
GATE: precision pass, coverage pass
```

## Independent recount: gate output, printed before scoring

[remote_shortage_check.py](remote_shortage_check.py) was written by a separate agent from the plan, T-465's plan and result page and T-738's plan, without reading the scorer. Its gate matches the scorer's on every count above and on E_rot to six decimals.

```text
python3 -I experiments/remote_shortage_check.py "$DATA_DIR" --gate
codas (rows with >= 2 clicks): 1184 in 33 recordings; reliable 877
== gate 1: instrument precision (reliable codas with >= 6 clicks, odd vs even clicks)
   CETI23-038: codas 3, median |odd - even| 0.0041 ms
   CETI23-070: codas 1, median |odd - even| 0.0096 ms
   CETI23-086: codas 3, median |odd - even| 0.0115 ms
   CETI23-093b: codas 2, median |odd - even| 0.0046 ms
   CETI23-104: codas 3, median |odd - even| 0.0024 ms
   CETI23-109: codas 5, median |odd - even| 0.0056 ms
   CETI23-157: codas 5, median |odd - even| 0.0113 ms
   CETI23-163: codas 3, median |odd - even| 0.0022 ms
   CETI23-163b: codas 3, median |odd - even| 0.0021 ms
   CETI23-163c: codas 4, median |odd - even| 0.0044 ms
   CETI23-164: codas 10, median |odd - even| 0.0194 ms
   CETI23-184: codas 4, median |odd - even| 0.0209 ms
   CETI23-190: codas 5, median |odd - even| 0.0085 ms
   CETI23-203: codas 7, median |odd - even| 0.0016 ms
   CETI23-203b: codas 6, median |odd - even| 0.0059 ms
   CETI23-205: codas 3, median |odd - even| 0.0349 ms
   CETI23-213: codas 5, median |odd - even| 0.0028 ms
   CETI23-221: codas 1, median |odd - even| 0.0103 ms
   CETI23-222: codas 42, median |odd - even| 0.0052 ms
   CETI23-223: codas 29, median |odd - even| 0.0041 ms
   CETI23-224: codas 23, median |odd - even| 0.0089 ms
   CETI23-225: codas 10, median |odd - even| 0.0071 ms
   CETI23-232: codas 8, median |odd - even| 0.0057 ms
   CETI23-239: codas 1, median |odd - even| 0.0070 ms
gate 1: codas 186 (a half without a peak: 0); median |difference| 0.005484 ms; limit 0.02 -> PASS
== gate 2: coverage per recording (voices: centre/width/n; listeners: own, cue, unknown)
   CETI22-027 (CETI22-027): codas 91, reliable 79, voices [2.3944/0.0142/41, 3.1015/0.0031/8, 3.1990/0.0162/30]
      CETI22-027:L1 centre 2.3944 ms: own 36, cue 38, unknown 17
   CETI23-037 (CETI23-037): codas 80, reliable 43, voices [2.8132/0.0229/10, 3.1446/0.0139/17]
      CETI23-037:L1 centre 2.8132 ms: own 10, cue 33, unknown 37
      CETI23-037:L2 centre 3.1446 ms: own 17, cue 24, unknown 39
   CETI23-038 (CETI23-038): codas 44, reliable 17, voices [-]
   CETI23-070 (CETI23-070): codas 7, reliable 6, voices [-]
   CETI23-086 (CETI23-086): codas 7, reliable 6, voices [-]
   CETI23-093 (CETI23-093): codas 11, reliable 9, voices [-]
   CETI23-093b (CETI23-093): codas 5, reliable 5, voices [-]
   CETI23-104 (CETI23-104): codas 8, reliable 4, voices [-]
   CETI23-109 (CETI23-109): codas 26, reliable 17, voices [2.6928/0.0272/9]
      CETI23-109:L1 centre 2.6928 ms: own 8, cue 8, unknown 10
   CETI23-116 (CETI23-116): codas 8, reliable 5, voices [-]
   CETI23-131 (CETI23-131): codas 7, reliable 7, voices [-]
   CETI23-157 (CETI23-157): codas 18, reliable 14, voices [3.1170/0.0183/14]
      CETI23-157:L1 centre 3.1170 ms: own 14, cue 0, unknown 4
   CETI23-163 (CETI23-163): codas 12, reliable 6, voices [-]
   CETI23-163b (CETI23-163): codas 7, reliable 3, voices [-]
   CETI23-163c (CETI23-163): codas 8, reliable 4, voices [-]
   CETI23-164 (CETI23-164): codas 17, reliable 10, voices [3.6438/0.0127/8]
      CETI23-164:L1 centre 3.6438 ms: own 8, cue 2, unknown 7
   CETI23-181 (CETI23-181): codas 7, reliable 5, voices [-]
   CETI23-184 (CETI23-184): codas 13, reliable 13, voices [3.1237/0.0087/12]
      CETI23-184:L1 centre 3.1237 ms: own 11, cue 0, unknown 2
   CETI23-190 (CETI23-190): codas 16, reliable 12, voices [-]
   CETI23-192 (CETI23-192): codas 8, reliable 7, voices [-]
   CETI23-203 (CETI23-203): codas 102, reliable 69, voices [2.6524/0.0130/27, 3.1223/0.0174/27]
      CETI23-203:L1 centre 2.6524 ms: own 25, cue 42, unknown 35
      CETI23-203:L2 centre 3.1223 ms: own 24, cue 42, unknown 36
   CETI23-203b (CETI23-203): codas 41, reliable 32, voices [3.1618/0.0285/17]
      CETI23-203b:L1 centre 3.1618 ms: own 10, cue 18, unknown 13
   CETI23-203c (CETI23-203): codas 19, reliable 15, voices [-]
   CETI23-205 (CETI23-205): codas 11, reliable 10, voices [2.7275/0.0169/9]
      CETI23-205:L1 centre 2.7275 ms: own 9, cue 0, unknown 2
   CETI23-213 (CETI23-213): codas 25, reliable 21, voices [2.9012/0.0294/18]
      CETI23-213:L1 centre 2.9012 ms: own 13, cue 3, unknown 9
   CETI23-213b (CETI23-213): codas 9, reliable 7, voices [-]
   CETI23-221 (CETI23-221): codas 6, reliable 6, voices [-]
   CETI23-222 (CETI23-222): codas 172, reliable 147, voices [1.8252/0.0133/21, 2.1757/0.0179/18, 2.7527/0.0656/94, 3.4910/0.0030/8]
      CETI23-222:L1 centre 1.8252 ms: own 19, cue 126, unknown 27
      CETI23-222:L2 centre 2.1757 ms: own 17, cue 129, unknown 26
      CETI23-222:L3 centre 3.4910 ms: own 9, cue 138, unknown 25
   CETI23-223 (CETI23-223): codas 208, reliable 129, voices [2.8673/0.0312/43, 3.4951/0.0201/12, 4.5200/0.0133/9, 4.6978/0.0361/16, 4.9617/0.0179/8]
      CETI23-223:L1 centre 2.8673 ms: own 28, cue 98, unknown 82
      CETI23-223:L2 centre 3.4951 ms: own 11, cue 117, unknown 80
      CETI23-223:L3 centre 4.5200 ms: own 8, cue 120, unknown 80
      CETI23-223:L4 centre 4.9617 ms: own 8, cue 120, unknown 80
   CETI23-224 (CETI23-224): codas 97, reliable 89, voices [2.7121/0.0206/20, 2.8837/0.0217/10, 3.2688/0.0153/18, 3.4172/0.0247/35]
      CETI23-224:L1 centre 2.7121 ms: own 14, cue 67, unknown 16
      CETI23-224:L2 centre 2.8837 ms: own 10, cue 77, unknown 10
      CETI23-224:L3 centre 3.2688 ms: own 16, cue 71, unknown 10
      CETI23-224:L4 centre 3.4172 ms: own 22, cue 58, unknown 17
   CETI23-225 (CETI23-225): codas 52, reliable 45, voices [2.8793/0.0134/15, 3.4810/0.0269/21]
      CETI23-225:L1 centre 2.8793 ms: own 13, cue 30, unknown 9
      CETI23-225:L2 centre 3.4810 ms: own 14, cue 26, unknown 12
   CETI23-232 (CETI23-232): codas 10, reliable 10, voices [3.3426/0.0135/10]
      CETI23-232:L1 centre 3.3426 ms: own 10, cue 0, unknown 0
   CETI23-239 (CETI23-239): codas 32, reliable 25, voices [3.4042/0.0340/21]
      CETI23-239:L1 centre 3.4042 ms: own 16, cue 5, unknown 11
gate 2: listeners 27 in 16 recordings, 15 encounters ['CETI22-027', 'CETI23-037', 'CETI23-109', 'CETI23-157', 'CETI23-164', 'CETI23-184', 'CETI23-203', 'CETI23-205', 'CETI23-213', 'CETI23-222', 'CETI23-223', 'CETI23-224', 'CETI23-225', 'CETI23-232', 'CETI23-239']; own 400, cue 1392, unknown 696; need >= 3 encounters -> PASS
== gate 3: volume
candidate own codas: own overlap 69, no follow-up 10, retained 321; sum 400
silences 321, events 192, censored 129: cluster end 4, unknown coda 124, other 1
E_rot 53.777555 (499 rotations); evidence floor (events >= 100, E_rot >= 30): met
gate 4 (S04 instrument check, reported only): not run by this recount
```
