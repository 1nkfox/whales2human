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

## Scored run (verbatim), run once after the gate push

Run at 20:53 UTC on 21 December 2026, after the gate and the recount were pushed at 20:52:58 ([febfb205](https://github.com/lemonleks/whales2human/commit/febfb205)). The gate lines repeat the gate above unchanged.

```text
python3 -I experiments/remote_shortage.py "$DATA_DIR"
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
== Primary
O 20; E_own 33.029998 (O/E_own 0.605510); E_rot 53.777555 (O/E_rot 0.371902)
full fit beta (cue, other activity, own activity) = -0.826986, -0.245751, 0.125807; HR cue 0.437366; encounter jackknife SE 0.328319, HR 0.229812 to 0.832369
without the encounter with the most events (CETI23-203, 32 events): beta cue -0.718259
held-out gain 0.020329 nats/event; CETI22-027: events 31, gain 0.015537, CETI23-109: events 3, gain 0.084638 (not scored), CETI23-157: events 8, gain -0.000689 (not scored), CETI23-164: events 4, gain -0.001003 (not scored), CETI23-184: events 5, gain -0.002673 (not scored), CETI23-203: events 32, gain 0.050049, CETI23-205: events 6, gain 0.000246 (not scored), CETI23-213: events 5, gain 0.001140 (not scored), CETI23-222: events 22, gain 0.079909, CETI23-223: events 27, gain -0.103259, CETI23-224: events 15, gain 0.102605, CETI23-225: events 18, gain 0.057882, CETI23-232: events 8, gain 0.000860 (not scored), CETI23-239: events 8, gain 0.002988 (not scored)
rotations 499: median rotated beta 0.008007, p_lower 0.0020, p_upper 1.0000
VERDICT: supported
-- reported, never in the verdict
per encounter: events, O, E_own, beta cue
   CETI22-027: 31, 1, 2.913751, -0.838780
   CETI23-109: 3, 0, 0.500000, -0.391614
   CETI23-157: 8, 0, 0.000000, 0.000000
   CETI23-164: 4, 0, 0.000000, 0.000000
   CETI23-184: 5, 0, 0.000000, 0.000000
   CETI23-203: 32, 1, 3.905396, -0.997037
   CETI23-205: 6, 0, 0.000000, 0.000000
   CETI23-213: 5, 0, 0.000000, 0.000000
   CETI23-222: 22, 9, 12.859524, -0.786706
   CETI23-223: 27, 6, 5.122409, 0.079269
   CETI23-224: 15, 1, 3.513889, -0.836082
   CETI23-225: 18, 2, 4.143601, -0.531794
   CETI23-232: 8, 0, 0.000000, 0.000000
   CETI23-239: 8, 0, 0.071429, -0.074610
  cue window (0.25, 2]: silences 321, events 192, O 18, E_own 29.069345, beta -0.779393, HR 0.458684 (encounter jackknife 0.207415 to 1.014349)
  strict identity (width <= 0.02, >= 15 own, own within 0.03 ms): listeners 5 in 4 encounters; own 105, cue 319, unknown 140; censored: cluster end 0, unknown coda 35, other 0
  strict identity (width <= 0.02, >= 15 own, own within 0.03 ms): silences 92, events 57, O 4, E_own 9.288394, beta -0.965490, HR 0.380797 (encounter jackknife 0.244033 to 0.594205)
  unknown codas with no IPI or >= 0.10 ms from the centre as cues: listeners 27 in 15 encounters; own 400, cue 1918, unknown 170; censored: cluster end 4, unknown coda 74, other 14
  unknown codas with no IPI or >= 0.10 ms from the centre as cues: silences 322, events 230, O 38, E_own 58.145958, beta -0.770673, HR 0.462702 (encounter jackknife 0.321531 to 0.665855)
  encounter grouping (numbers at most 5 apart): CETI22-027, CETI23-037, CETI23-109, CETI23-157, CETI23-164, CETI23-184, CETI23-203..205, CETI23-213, CETI23-222..225, CETI23-232, CETI23-239
full fit beta (cue, other activity, own activity) = -0.826986, -0.245751, 0.125807; HR cue 0.437366; encounter jackknife SE 0.221610, HR 0.283274 to 0.675278
without the encounter with the most events (CETI23-222..225, 82 events): beta cue -1.034346
held-out gain 0.027252 nats/event; CETI22-027: events 31, gain 0.015537, CETI23-109: events 3, gain 0.084638 (not scored), CETI23-157: events 8, gain -0.000689 (not scored), CETI23-164: events 4, gain -0.001003 (not scored), CETI23-184: events 5, gain -0.002673 (not scored), CETI23-203..205: events 38, gain 0.042216, CETI23-213: events 5, gain 0.001140 (not scored), CETI23-222..225: events 82, gain 0.035110, CETI23-232: events 8, gain 0.000860 (not scored), CETI23-239: events 8, gain 0.002988 (not scored)
rotations 499: median rotated beta 0.008007, p_lower 0.0020, p_upper 1.0000
  beta cue per group: CETI22-027 -0.838780, CETI23-109 -0.391614, CETI23-157 0.000000, CETI23-164 0.000000, CETI23-184 0.000000, CETI23-203..205 -1.001918, CETI23-213 0.000000, CETI23-222..225 -0.673741, CETI23-232 0.000000, CETI23-239 -0.074610
  verdict under this grouping: supported
```

## Independent recount: scored run (verbatim)

```text
python3 -I experiments/remote_shortage_check.py "$DATA_DIR"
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
== scored run
events 192; beta (cue, other activity, own activity) -0.826986, -0.245751, 0.125807; HR 0.437366
O 20; E_own 33.029998; E_rot 53.777555; p_lower 0.0020; p_upper 1.0000
held-out gain 0.02032882 nats/event
-- per encounter: events, O, E_own, beta alone, held-out gain
   CETI22-027: 31, 1, 2.913751, -0.838780, 0.01553676
   CETI23-109: 3, 0, 0.500000, -0.391614, 0.08463778 (not scored)
   CETI23-157: 8, 0, 0.000000, 0.000000, -0.00068935 (not scored)
   CETI23-164: 4, 0, 0.000000, 0.000000, -0.00100344 (not scored)
   CETI23-184: 5, 0, 0.000000, 0.000000, -0.00267281 (not scored)
   CETI23-203: 32, 1, 3.905396, -0.997037, 0.05004851
   CETI23-205: 6, 0, 0.000000, 0.000000, 0.00024646 (not scored)
   CETI23-213: 5, 0, 0.000000, 0.000000, 0.00113968 (not scored)
   CETI23-222: 22, 9, 12.859524, -0.786706, 0.07990898
   CETI23-223: 27, 6, 5.122409, 0.079269, -0.10325860
   CETI23-224: 15, 1, 3.513889, -0.836082, 0.10260481
   CETI23-225: 18, 2, 4.143601, -0.531794, 0.05788172
   CETI23-232: 8, 0, 0.000000, 0.000000, 0.00086018 (not scored)
   CETI23-239: 8, 0, 0.071429, -0.074610, 0.00298797 (not scored)
without dominant encounter CETI23-203: beta -0.718259
encounter jackknife SE 0.328319; HR 95% interval 0.229812 to 0.832369
VERDICT: supported
```

## Post hoc checks (verbatim), run once after the plan in remote-shortage-posthoc-plan.md

Run at 20:58:40 UTC on 21 December 2026, after the post hoc plan was committed ([31a4a762](https://github.com/lemonleks/whales2human/commit/31a4a762)). Runtime 83 s. The self-tests ran first.

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR" --test
self-tests passed
```

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR"
inputs: t465/own_cycle.py and the 66 Remote files match their SHA-256; codas 1184; recordings with a listener 16
scored run reproduced (no re-roling): events 192, O 20, E_own 33.029998, beta cue -0.826986
-- Rival 1: the censoring rule removes quick starts
== A. Reliability by timing: codas in the 16 recordings with a listener
  (0, 0.25] s: codas 43, without a reliable IPI 13, share 0.302326
  (0.25, 2] s: codas 304, without a reliable IPI 72, share 0.236842
  (2, 4] s: codas 481, without a reliable IPI 119, share 0.247401
  (4, 10] s: codas 126, without a reliable IPI 28, share 0.222222
  (10, inf] s: codas 21, without a reliable IPI 6, share 0.285714
  no earlier end (or zero gap): codas 20, without a reliable IPI 4
  criterion: share in (0.25, 2] 0.236842 against 1.5 x share in (2, 10] (147/607 = 0.242175; limit 0.363262): does not count against the result
== B1. Unknown codas with an IPI within 0.10 ms of the centre as own: listeners 27; own 570, cue 1392, unknown 526
own codas: focal unknown 0, unknown end 0, duplicate flag 0, own overlap 101, origin blocked 0, no follow-up 14, retained 455; sum 570
silences 455, events 328, censored 127 (cluster end 5, unknown coda 121, other 1)
O 39; E_own 64.259974 (O/E_own 0.606910); E_rot 90.785571 (O/E_rot 0.429584)
full fit beta (cue, other activity, own activity) = -0.810903, -0.131326, 0.164794; HR cue 0.444456; encounter jackknife SE 0.170175, HR 0.318400 to 0.620419
without the encounter with the most events (CETI23-203, 59 events): beta cue -0.729400
held-out gain 0.027702 nats/event; CETI22-027: events 40, gain 0.001513, CETI23-037: events 4, gain 0.012010 (not scored), CETI23-109: events 10, gain 0.068664, CETI23-157: events 14, gain 0.000097, CETI23-164: events 7, gain 0.022614 (not scored), CETI23-184: events 8, gain -0.000950 (not scored), CETI23-203: events 59, gain 0.046908, CETI23-205: events 7, gain 0.000069 (not scored), CETI23-213: events 14, gain 0.018366, CETI23-222: events 36, gain 0.041365, CETI23-223: events 46, gain 0.012328, CETI23-224: events 32, gain 0.097037, CETI23-225: events 26, gain -0.011753, CETI23-232: events 8, gain 0.001361 (not scored), CETI23-239: events 17, gain 0.014533
rotations 499: median rotated beta 0.024854, p_lower 0.0020, p_upper 1.0000
frozen decision rule applied to this variant (reported only): supported
  criterion: HR 0.444456 (counts against if >= 0.90), p_lower 0.0020 (counts against if > 0.05): does not count against the result
== B2. Every unknown coda as own (a bound, reported only): listeners 27; own 1096, cue 1392, unknown 0
own codas: focal unknown 0, unknown end 0, duplicate flag 0, own overlap 206, origin blocked 0, no follow-up 19, retained 871; sum 1096
silences 871, events 853, censored 18 (cluster end 13, unknown coda 0, other 5)
O 196; E_own 264.526377 (O/E_own 0.740947); E_rot 284.270541 (O/E_rot 0.689484)
full fit beta (cue, other activity, own activity) = -0.504585, -0.055380, 0.142995; HR cue 0.603756; encounter jackknife SE 0.123326, HR 0.474116 to 0.768845
without the encounter with the most events (CETI23-223, 342 events): beta cue -0.598721
held-out gain 0.015136 nats/event; CETI22-027: events 49, gain 0.001790, CETI23-037: events 42, gain 0.075964, CETI23-109: events 16, gain 0.057071, CETI23-157: events 14, gain 0.000003, CETI23-164: events 12, gain 0.023297, CETI23-184: events 8, gain 0.000541 (not scored), CETI23-203: events 108, gain 0.024596, CETI23-205: events 9, gain 0.000229 (not scored), CETI23-213: events 16, gain 0.011405, CETI23-222: events 115, gain -0.006546, CETI23-223: events 342, gain 0.010755, CETI23-224: events 51, gain 0.013162, CETI23-225: events 42, gain 0.042826, CETI23-232: events 8, gain -0.000797 (not scored), CETI23-239: events 21, gain 0.009811
rotations 499: median rotated beta 0.035775, p_lower 0.0020, p_upper 1.0000
frozen decision rule applied to this variant (reported only): supported
-- Rival 2: missing or merged annotations
== C. Unannotated click groups in the 16 recordings with a listener (threshold: 10th percentile of annotated clicks' +-2 ms peak levels)
  CETI22-027: duration 398.1 s, picks 605, candidates 10; per bin 0 in 16.6 s, 1 in 106.9 s, 2 in 50.4 s, 2 in 43.6 s; outside the bins 5
  CETI23-037: duration 150.0 s, picks 292, candidates 4; per bin 0 in 8.2 s, 0 in 48.3 s, 2 in 26.8 s, 1 in 18.5 s; outside the bins 1
  CETI23-109: duration 99.0 s, picks 304, candidates 2; per bin 0 in 5.8 s, 1 in 32.9 s, 0 in 17.3 s, 0 in 9.2 s; outside the bins 1
  CETI23-157: duration 82.0 s, picks 154, candidates 6; per bin 0 in 3.6 s, 2 in 24.5 s, 1 in 25.5 s, 2 in 13.4 s; outside the bins 1
  CETI23-164: duration 66.0 s, picks 114, candidates 0; per bin 0 in 3.5 s, 0 in 23.7 s, 0 in 16.2 s, 0 in 8.7 s; outside the bins 0
  CETI23-184: duration 40.0 s, picks 77, candidates 0; per bin 0 in 2.2 s, 0 in 14.2 s, 0 in 13.4 s, 0 in 4.1 s; outside the bins 0
  CETI23-203: duration 305.0 s, picks 724, candidates 5; per bin 0 in 17.9 s, 2 in 109.6 s, 1 in 56.7 s, 0 in 30.2 s; outside the bins 2
  CETI23-203b: duration 100.0 s, picks 289, candidates 1; per bin 0 in 6.4 s, 0 in 39.6 s, 1 in 18.0 s, 0 in 2.8 s; outside the bins 0
  CETI23-205: duration 45.0 s, picks 97, candidates 0; per bin 0 in 2.5 s, 0 in 15.7 s, 0 in 11.8 s, 0 in 7.9 s; outside the bins 0
  CETI23-213: duration 70.0 s, picks 145, candidates 1; per bin 0 in 4.3 s, 1 in 25.6 s, 0 in 22.2 s, 0 in 6.7 s; outside the bins 0
  CETI23-222: duration 406.0 s, picks 1862, candidates 11; per bin 0 in 36.9 s, 4 in 171.4 s, 5 in 52.0 s, 2 in 32.7 s; outside the bins 0
  CETI23-223: duration 602.3 s, picks 2205, candidates 16; per bin 0 in 43.1 s, 6 in 217.4 s, 5 in 89.9 s, 5 in 44.5 s; outside the bins 0
  CETI23-224: duration 155.0 s, picks 379, candidates 1; per bin 0 in 8.6 s, 1 in 50.0 s, 0 in 30.1 s, 0 in 21.8 s; outside the bins 0
  CETI23-225: duration 130.0 s, picks 352, candidates 2; per bin 0 in 10.3 s, 2 in 51.7 s, 0 in 25.8 s, 0 in 6.3 s; outside the bins 0
  CETI23-232: duration 46.0 s, picks 52, candidates 0; per bin 0 in 2.2 s, 0 in 15.3 s, 0 in 12.3 s, 0 in 11.7 s; outside the bins 0
  CETI23-239: duration 121.0 s, picks 201, candidates 1; per bin 0 in 5.8 s, 0 in 40.0 s, 0 in 22.3 s, 0 in 13.7 s; outside the bins 1
  (0, 0.25] s: candidates 0, exposure 178.139 s, rate 0.000000 per s
  (0.25, 2] s: candidates 20, exposure 986.726 s, rate 0.020269 per s
  (2, 4] s: candidates 17, exposure 490.563 s, rate 0.034654 per s
  (4, 10] s: candidates 12, exposure 275.734 s, rate 0.043520 per s
  candidates outside the bins (no earlier end, or more than 10 s after it): 11
  criterion: (0.25, 2] holds 20 candidates (needs >= 13) and its rate is 0.584897 times that of (2, 4] (needs >= 1.5): does not count against the result
== D. Possible merged rows: largest inter-click gap > 1 s or > 3 x the row's median gap (reported only)
  CETI23-037 (has a listener): rows 2 of 80 (sheet rows 30, 70); own codas of a listener 0, of which end that listener's silence 0
  CETI23-093b: rows 2 of 5 (sheet rows 4, 3); own codas of a listener 0, of which end that listener's silence 0
  CETI23-109 (has a listener): rows 1 of 26 (sheet rows 14); own codas of a listener 0, of which end that listener's silence 0
  CETI23-164 (has a listener): rows 4 of 17 (sheet rows 12, 9, 8, 4); own codas of a listener 1, of which end that listener's silence 0
  CETI23-184 (has a listener): rows 1 of 13 (sheet rows 11); own codas of a listener 0, of which end that listener's silence 0
  CETI23-203b (has a listener): rows 3 of 41 (sheet rows 38, 8, 3); own codas of a listener 1, of which end that listener's silence 0
  CETI23-221: rows 1 of 6 (sheet rows 1); own codas of a listener 0, of which end that listener's silence 0
  CETI23-222 (has a listener): rows 6 of 172 (sheet rows 172, 165, 152, 102, 72, 67); own codas of a listener 3, of which end that listener's silence 0
  CETI23-223 (has a listener): rows 10 of 208 (sheet rows 138, 121, 117, 68, 67, 63, 53, 48, 29, 23); own codas of a listener 0, of which end that listener's silence 0
  CETI23-224 (has a listener): rows 6 of 97 (sheet rows 23, 71, 18, 66, 16, 64); own codas of a listener 4, of which end that listener's silence 0
  CETI23-232 (has a listener): rows 5 of 10 (sheet rows 8, 6, 4, 3, 2); own codas of a listener 5, of which end that listener's silence 5
  all: rows 41 of 1184, 38 in the recordings with a listener; own codas of a listener 14, of which end a silence (event) 5
READING: survives (no criterion counts against the result); the frozen verdict stays supported
```

## Addendum C2, written after the post hoc run and before running it

Check C groups all picks first and then drops any group that touches an annotated row. A missed coda that starts within 0.7 s of an annotated coda's clicks therefore merges with that coda and can never become a candidate, so C cannot see the first part of the (0.25, 2] window. C2 removes that blind spot with T-404's click-by-click rule:

- Drop every pick within ±50 ms of an annotated row.
- Regroup the remaining picks with gaps ≤ 0.7 s, never across an annotated row.
- Candidates are groups of 3–15 picks, at most 3 s long. Binning, exposure and the criterion are the same as C.

C2 *counts against the result* if (0.25, 2] holds at least 13 candidates **and** its rate per second is at least 1.5 times that of (2, 4]. It is added after the post hoc run and never changes the frozen verdict.

## Addendum C2 output (verbatim)

Run at 21:01:53 UTC on 21 December 2026, after the addendum was committed ([1ed0ad8f](https://github.com/lemonleks/whales2human/commit/1ed0ad8f)). Runtime 17 s. The self-tests ran first.

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR" --test
self-tests passed
```

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR" --c2
inputs: t465/own_cycle.py and the 66 Remote files match their SHA-256; codas 1184; recordings with a listener 16
== C2. Unannotated click groups, click by click (addendum) in the 16 recordings with a listener (threshold: 10th percentile of annotated clicks' +-2 ms peak levels)
  CETI22-027: duration 398.1 s, picks 605, candidates 11; per bin 1 in 16.6 s, 1 in 106.9 s, 2 in 50.4 s, 2 in 43.6 s; outside the bins 5
  CETI23-037: duration 150.0 s, picks 292, candidates 12; per bin 2 in 8.2 s, 5 in 48.3 s, 3 in 26.8 s, 1 in 18.5 s; outside the bins 1
  CETI23-109: duration 99.0 s, picks 304, candidates 19; per bin 10 in 5.8 s, 4 in 32.9 s, 3 in 17.3 s, 1 in 9.2 s; outside the bins 1
  CETI23-157: duration 82.0 s, picks 154, candidates 15; per bin 3 in 3.6 s, 5 in 24.5 s, 3 in 25.5 s, 3 in 13.4 s; outside the bins 1
  CETI23-164: duration 66.0 s, picks 114, candidates 5; per bin 1 in 3.5 s, 1 in 23.7 s, 2 in 16.2 s, 0 in 8.7 s; outside the bins 1
  CETI23-184: duration 40.0 s, picks 77, candidates 2; per bin 1 in 2.2 s, 1 in 14.2 s, 0 in 13.4 s, 0 in 4.1 s; outside the bins 0
  CETI23-203: duration 305.0 s, picks 724, candidates 21; per bin 7 in 17.9 s, 8 in 109.6 s, 3 in 56.7 s, 0 in 30.2 s; outside the bins 3
  CETI23-203b: duration 100.0 s, picks 289, candidates 9; per bin 3 in 6.4 s, 4 in 39.6 s, 1 in 18.0 s, 1 in 2.8 s; outside the bins 0
  CETI23-205: duration 45.0 s, picks 97, candidates 2; per bin 0 in 2.5 s, 1 in 15.7 s, 0 in 11.8 s, 0 in 7.9 s; outside the bins 1
  CETI23-213: duration 70.0 s, picks 145, candidates 2; per bin 0 in 4.3 s, 2 in 25.6 s, 0 in 22.2 s, 0 in 6.7 s; outside the bins 0
  CETI23-222: duration 406.0 s, picks 1862, candidates 62; per bin 37 in 36.9 s, 14 in 171.4 s, 8 in 52.0 s, 3 in 32.7 s; outside the bins 0
  CETI23-223: duration 602.3 s, picks 2205, candidates 92; per bin 31 in 43.1 s, 41 in 217.4 s, 13 in 89.9 s, 6 in 44.5 s; outside the bins 1
  CETI23-224: duration 155.0 s, picks 379, candidates 7; per bin 3 in 8.6 s, 3 in 50.0 s, 0 in 30.1 s, 0 in 21.8 s; outside the bins 1
  CETI23-225: duration 130.0 s, picks 352, candidates 13; per bin 1 in 10.3 s, 10 in 51.7 s, 2 in 25.8 s, 0 in 6.3 s; outside the bins 0
  CETI23-232: duration 46.0 s, picks 52, candidates 0; per bin 0 in 2.2 s, 0 in 15.3 s, 0 in 12.3 s, 0 in 11.7 s; outside the bins 0
  CETI23-239: duration 121.0 s, picks 201, candidates 3; per bin 1 in 5.8 s, 1 in 40.0 s, 0 in 22.3 s, 0 in 13.7 s; outside the bins 1
  (0, 0.25] s: candidates 101, exposure 178.139 s, rate 0.566973 per s
  (0.25, 2] s: candidates 101, exposure 986.726 s, rate 0.102359 per s
  (2, 4] s: candidates 40, exposure 490.563 s, rate 0.081539 per s
  (4, 10] s: candidates 17, exposure 275.734 s, rate 0.061654 per s
  candidates outside the bins (no earlier end, or more than 10 s after it): 16
  criterion: (0.25, 2] holds 101 candidates (needs >= 13) and its rate is 1.255335 times that of (2, 4] (needs >= 1.5): does not count against the result
READING C2: survives C2; the frozen verdict stays supported
```

## Addendum C3, written after C2 and before running it

C2 passed its frozen criterion (rate ratio 1.255 against 1.5), but its count matters. It found 101 unannotated groups in (0.25, 2]. At the (2, 4] rate that window would hold about 80, so the surplus of about 21 is larger than the deficit of 13 starts. So C2 alone cannot rule out missed quick codas. C3 asks whether those groups look like a listener.

- For each C2 candidate with at least 4 picks, compute the IPI with the plan's estimator, using the candidate's picks as click times.
- A candidate is listener-like if it is reliable (click agreement ≥ 0.6) and within 0.05 ms of the centre of a listener in its recording.
- Print listener-like candidates by bin, with rates per second of exposure (C's exposure), and the same counts for all reliable candidates.

C3 *counts against the result* if (0.25, 2] holds at least 13 listener-like candidates, enough to fill the deficit. It is added after the post hoc run and never changes the frozen verdict.

## Addendum C3 output (verbatim)

Run at 21:04:04 UTC on 21 December 2026, after the addendum was committed ([78a851f9](https://github.com/lemonleks/whales2human/commit/78a851f9)). Runtime 16 s. The self-tests ran first.

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR" --test
self-tests passed
```

```text
python3 -I experiments/remote_shortage_posthoc.py "$DATA_DIR" --c3
inputs: t465/own_cycle.py and the 66 Remote files match their SHA-256; codas 1184; recordings with a listener 16
== C3. Are C2's candidates listener-like? Candidates with >= 4 picks; reliable: click agreement >= 0.6; listener-like: reliable and within 0.05 ms of a listener centre
  CETI22-027: centres 2.394; candidates 11, short 4, unreliable 7, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  CETI23-037: centres 2.813, 3.145; candidates 12, short 4, unreliable 7, reliable 1 (listener-like 0); per bin listener-like/reliable 0/0, 0/1, 0/0, 0/0
  CETI23-109: centres 2.693; candidates 19, short 4, unreliable 11, reliable 4 (listener-like 1); per bin listener-like/reliable 1/4, 0/0, 0/0, 0/0
  CETI23-157: centres 3.117; candidates 15, short 5, unreliable 9, reliable 1 (listener-like 1); per bin listener-like/reliable 0/0, 1/1, 0/0, 0/0
  CETI23-164: centres 3.644; candidates 5, short 4, unreliable 1, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  CETI23-184: centres 3.124; candidates 2, short 1, unreliable 1, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  CETI23-203: centres 2.652, 3.122; candidates 21, short 5, unreliable 12, reliable 4 (listener-like 0); per bin listener-like/reliable 0/3, 0/1, 0/0, 0/0
  CETI23-203b: centres 3.162; candidates 9, short 3, unreliable 3, reliable 3 (listener-like 1); per bin listener-like/reliable 1/1, 0/2, 0/0, 0/0
  CETI23-205: centres 2.728; candidates 2, short 1, unreliable 1, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  CETI23-213: centres 2.901; candidates 2, short 0, unreliable 1, reliable 1 (listener-like 1); per bin listener-like/reliable 0/0, 1/1, 0/0, 0/0
  CETI23-222: centres 1.825, 2.176, 3.491; candidates 62, short 10, unreliable 29, reliable 23 (listener-like 8); per bin listener-like/reliable 5/14, 3/7, 0/1, 0/1
  CETI23-223: centres 2.867, 3.495, 4.520, 4.962; candidates 92, short 11, unreliable 52, reliable 29 (listener-like 9); per bin listener-like/reliable 4/13, 0/8, 3/5, 2/2
  CETI23-224: centres 2.712, 2.884, 3.269, 3.417; candidates 7, short 2, unreliable 2, reliable 3 (listener-like 2); per bin listener-like/reliable 1/1, 1/2, 0/0, 0/0
  CETI23-225: centres 2.879, 3.481; candidates 13, short 3, unreliable 4, reliable 6 (listener-like 2); per bin listener-like/reliable 1/1, 0/4, 1/1, 0/0
  CETI23-232: centres 3.343; candidates 0, short 0, unreliable 0, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  CETI23-239: centres 3.404; candidates 3, short 3, unreliable 0, reliable 0 (listener-like 0); per bin listener-like/reliable 0/0, 0/0, 0/0, 0/0
  (0, 0.25] s: exposure 178.139 s; listener-like 13, rate 0.072977 per s; all reliable 37, rate 0.207703 per s
  (0.25, 2] s: exposure 986.726 s; listener-like 6, rate 0.006081 per s; all reliable 27, rate 0.027363 per s
  (2, 4] s: exposure 490.563 s; listener-like 4, rate 0.008154 per s; all reliable 7, rate 0.014269 per s
  (4, 10] s: exposure 275.734 s; listener-like 2, rate 0.007253 per s; all reliable 3, rate 0.010880 per s
  all candidates: short 60, unreliable 140, reliable 75 (listener-like 25); outside the bins: listener-like 0, other reliable 1
  criterion: (0.25, 2] holds 6 listener-like candidates (counts against if >= 13): does not count against the result
READING C3: survives C3; the frozen verdict stays supported
```
