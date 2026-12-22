# T-1171 recorded outputs · Do whales that forage side by side keep time with each other?

[Plan](beat-pace-plan.md) · [scorer](beat_pace.py) · [click tables](beat_clicks.py) · [#1171](https://github.com/DenisSergeevitch/whales2human/pull/1171). Outputs are verbatim.

## Before scoring

`python3 -I experiments/beat_pace.py --test`

```text
self-tests passed
```

### Gate and power on the three scored days

`python3 -I experiments/beat_pace.py "$D" --power 100 --procs 11`. Only pairs of whales 2 to 10 minutes apart. The columns of the last part follow the order of the names in its header.

```text
== Whales followed by direction. Nothing here pairs two whales at the same time
  2017-07-16: 705 tracks, 560 whale-minutes, median 6 and at most 11 at once
    interval 0.611 s (5-95%: 0.42 to 0.95); changes by 22 ms from one to the next (SD; quartiles 16 and 29)
    correlation with the changes one to 6 clicks later: +0.18 -0.04 -0.11 -0.08 -0.06 -0.05
    change of pace per 10 s 10.4% (SD); 1548 kept, 105 jumps left out
  2017-09-18: 837 tracks, 523 whale-minutes, median 4 and at most 10 at once
    interval 0.549 s (5-95%: 0.44 to 0.89); changes by 30 ms from one to the next (SD; quartiles 21 and 40)
    correlation with the changes one to 6 clicks later: -0.06 -0.25 -0.06 +0.03 +0.03 -0.01
    change of pace per 10 s 8.2% (SD); 1488 kept, 58 jumps left out
  2017-10-28: 2020 tracks, 1167 whale-minutes, median 5 and at most 16 at once
    interval 0.528 s (5-95%: 0.42 to 0.89); changes by 36 ms from one to the next (SD; quartiles 27 and 46)
    correlation with the changes one to 6 clicks later: +0.00 -0.30 -0.12 +0.01 +0.05 +0.01
    change of pace per 10 s 9.7% (SD); 3252 kept, 159 jumps left out
== 999 moves of 2 to 10 minutes: mean (SD), pooled; by encounter
  beat: +4.2527 (2.0639); +1.5090 (2.0466); +9.9663 (9.2533); +24.7405 (13.3825)
  follow: +0.0008 (0.0108); +0.0023 (0.0221); -0.0004 (0.0228); +0.0002 (0.0132)
  converge: +0.0063 (0.0060); +0.0080 (0.0100); -0.0048 (0.0143); +0.0047 (0.0082)
  beat, nearest only: +6.2437 (3.6555); +2.2076 (3.9151); +12.4822 (12.0331); +28.5114 (15.2285)
  together: -0.0002 (0.0162); +0.0031 (0.0353); -0.0009 (0.0288); -0.0021 (0.0178)
  forecast gain: -0.0003 (0.0007); -0.0001 (0.0013); -0.0005 (0.0010); -0.0003 (0.0009)
== 100 planted data sets per size: share with p <= 0.017 for beat, follow, converge, beat, nearest only, together, forecast gain; its estimate, 5-95%
  beat, 1 ms from every whale heard: 0.06 0.04 0.00 0.04 0.01 0.00; +5.2405, +1.5398 to +8.9998
  beat, 1.5 ms from every whale heard: 0.22 0.01 0.00 0.12 0.00 0.02; +6.3942, +2.5580 to +11.1812
  beat, 2 ms from every whale heard: 0.33 0.00 0.02 0.14 0.00 0.03; +7.6721, +3.9656 to +11.9020
  beat, 2.5 ms from every whale heard: 0.64 0.04 0.02 0.31 0.01 0.04; +9.4515, +5.0362 to +15.7673
  beat, 3 ms from every whale heard: 0.79 0.04 0.01 0.42 0.01 0.02; +11.9130, +5.7369 to +17.0617
  beat, 4 ms from every whale heard: 1.00 0.03 0.03 0.79 0.00 0.02; +16.6418, +10.7574 to +22.9264
  follow, 0.02 from every whale heard: 0.00 0.18 0.00 0.01 0.00 0.07; +0.0176, -0.0029 to +0.0321
  follow, 0.03 from every whale heard: 0.03 0.60 0.04 0.04 0.00 0.30; +0.0278, +0.0118 to +0.0436
  follow, 0.04 from every whale heard: 0.02 0.94 0.07 0.01 0.00 0.54; +0.0374, +0.0243 to +0.0526
  follow, 0.06 from every whale heard: 0.01 0.98 0.13 0.02 0.02 0.92; +0.0542, +0.0354 to +0.0688
  converge, 0.01 from every whale heard: 0.00 0.01 0.23 0.01 0.02 0.26; +0.0168, +0.0069 to +0.0260
  converge, 0.02 from every whale heard: 0.03 0.08 0.86 0.04 0.04 0.79; +0.0289, +0.0191 to +0.0374
  converge, 0.03 from every whale heard: 0.02 0.09 1.00 0.01 0.12 0.97; +0.0379, +0.0288 to +0.0491
  converge, 0.04 from every whale heard: 0.01 0.16 1.00 0.02 0.19 1.00; +0.0482, +0.0366 to +0.0598
```

### Development day

`python3 -I experiments/beat_pace.py "$D" --only 2017-07-31 --procs 10`. This day served to build the method and is no evidence. With one encounter, the forecast gain is not defined and prints as zero.

```text
== Whales followed by direction. Nothing here pairs two whales at the same time
  2017-07-31: 549 tracks, 362 whale-minutes, median 4 and at most 11 at once
    interval 0.494 s (5-95%: 0.41 to 0.91); changes by 14 ms from one to the next (SD; quartiles 10 and 17)
    correlation with the changes one to 6 clicks later: +0.14 -0.06 -0.16 -0.08 -0.02 +0.01
    change of pace per 10 s 7.9% (SD); 923 kept, 42 jumps left out
== Real pairs, copies left out
  2017-07-31: beat 318 pair-minutes and 6778 changes, pace 811 rows; 0 copies
== Real pairs against pairs 2 to 10 minutes apart: value; mean (SD) of the moves; z and p
  beat, pooled: -0.6329; +0.3711 (3.1479); z -0.32, p 0.6410
  beat, 2017-07-31: -0.6329; +0.3711 (3.1479); z -0.32, p 0.6410
  follow, pooled: +0.0075; +0.0040 (0.0307); z +0.11, p 0.9510
  follow, 2017-07-31: +0.0075; +0.0040 (0.0307); z +0.11, p 0.9510
  converge, pooled: -0.0215; +0.0152 (0.0209); z -1.75, p 0.0740
  converge, 2017-07-31: -0.0215; +0.0152 (0.0209); z -1.75, p 0.0740
  beat, nearest only, pooled: +2.0718; +1.2190 (4.2471); z +0.20, p 0.4420
  beat, nearest only, 2017-07-31: +2.0718; +1.2190 (4.2471); z +0.20, p 0.4420
  together, pooled: +0.0552; +0.0032 (0.0498); z +1.04, p 0.2730
  together, 2017-07-31: +0.0552; +0.0032 (0.0498); z +1.04, p 0.2730
  forecast gain, pooled: +0.0000; +0.0000 (0.0000); z +0.00, p 1.0000
  forecast gain, 2017-07-31: +0.0000; +0.0000 (0.0000); z +0.00, p 1.0000
  largest effects left at 95%: a push of 2.27 ms, following 0.0636, converging 0.0777
READING, beat: too small to forecast
READING, follow: undetermined
READING, converge: undetermined
```
