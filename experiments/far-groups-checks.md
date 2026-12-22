# T-1090 recorded outputs

[Plan](far-groups-plan.md) · [analysis](far_groups.py) · [instrument](array_codas.py). `$D` is the data folder.

## Self-tests

`python3 -I experiments/array_codas.py "$D" --test` and `python3 -I experiments/far_groups.py "$D" --test`

```text
self-tests passed
self-tests passed
```

## Gate, before scoring

`python3 -I experiments/far_groups.py "$D" --gate`

```text
== The day: 895 codas of three or more clicks, 628 of them on straight legs
  current -0.36 m/s east, +0.04 m/s north
  group, leg: calls, median bearing, median level over the noise
  A  leg 1: 106, 250 deg, 15 dB; leg 2: 60, 239 deg, 15 dB; leg 3: 15, 241 deg, 11 dB; leg 4: 45, 231 deg, 15 dB; leg 5a: 43, 226 deg, 18 dB; leg 5b: 44, 222 deg, 19 dB; leg 5c: 37, 209 deg, 15 dB
  C  leg 1: 9, 208 deg, 11 dB; leg 2: 10, 206 deg, 10 dB; leg 3: 4, 202 deg, 12 dB; leg 4: 14, 201 deg, 12 dB; leg 5a: 36, 201 deg, 11 dB; leg 5b: 11, 199 deg, 11 dB
  D  leg 1: 19, 267 deg, 11 dB; leg 2: 16, 261 deg, 11 dB; leg 4: 21, 257 deg, 11 dB; leg 5a: 13, 243 deg, 11 dB; leg 5c: 4, 234 deg, 11 dB
== Where they were, for heading errors of 3 deg and swimming at 0.7 m/s per axis: median (95%)
  minute 48, km from the array: A 20.5 (12.8 to 32.9), C 49.3 (24.8 to 78.5), D 28.7 (19.9 to 39.4); between groups: A-C 34.7 (15.1 to 63.6), A-D 12.0 (6.9 to 22.4), C-D 40.9 (24.6 to 66.7)
  minute 63, km from the array: A 18.9 (11.8 to 30.8), C 48.6 (24.1 to 77.7), D 27.1 (19.0 to 37.2); between groups: A-C 34.2 (13.7 to 63.2), A-D 11.7 (7.0 to 21.6), C-D 39.4 (23.1 to 65.4)
  minute 100, km from the array: A 17.3 (10.7 to 28.9), C 49.3 (24.2 to 78.1), D 24.7 (17.3 to 34.5); between groups: A-C 33.4 (10.2 to 63.0), A-D 11.4 (7.3 to 20.7), C-D 35.8 (18.5 to 63.0)
  whales as at minute 50, earliest lag of an answer at the fixed point, s: C after A 41.2 (10.9 to 80.1), D after A 12.6 (2.6 to 27.8), A after C 3.7 (1.8 to 10.9), D after C 12.6 (7.3 to 23.2), A after D 2.3 (0.9 to 12.2), C after D 40.4 (13.7 to 76.7)
  whales as at minute 100, earliest lag of an answer at the fixed point, s: C after A 40.8 (8.0 to 79.6), D after A 12.7 (4.2 to 26.6), A after C 2.6 (1.9 to 5.5), D after C 9.8 (6.8 to 17.6), A after D 1.5 (0.2 to 10.3), C after D 36.6 (9.3 to 74.2)
== Where they were, for heading errors of 5 deg and swimming at 1.2 m/s per axis: median (95%)
  minute 48, km from the array: A 23.5 (13.4 to 40.3), C 48.0 (19.5 to 79.4), D 34.6 (22.2 to 53.5); between groups: A-C 32.3 (13.3 to 62.5), A-D 15.7 (8.2 to 34.1), C-D 42.4 (23.7 to 66.6)
  minute 63, km from the array: A 21.7 (12.5 to 38.0), C 47.2 (19.1 to 77.8), D 33.0 (21.5 to 50.9); between groups: A-C 31.4 (11.7 to 61.5), A-D 15.3 (8.2 to 33.3), C-D 39.8 (22.2 to 63.8)
  minute 100, km from the array: A 19.5 (10.9 to 36.2), C 47.8 (19.1 to 77.2), D 30.5 (19.6 to 47.3); between groups: A-C 30.1 (7.9 to 60.5), A-D 15.0 (8.4 to 32.5), C-D 33.7 (17.7 to 59.1)
  whales as at minute 50, earliest lag of an answer at the fixed point, s: C after A 36.9 (6.5 to 77.8), D after A 16.9 (2.2 to 42.7), A after C 4.9 (2.0 to 17.2), D after C 17.2 (9.2 to 40.2), A after D 2.5 (0.9 to 19.5), C after D 35.2 (8.6 to 72.6)
  whales as at minute 100, earliest lag of an answer at the fixed point, s: C after A 36.4 (2.8 to 76.3), D after A 17.2 (4.0 to 41.8), A after C 2.7 (1.9 to 9.7), D after C 12.5 (7.5 to 31.5), A after D 1.4 (0.1 to 15.3), C after D 30.2 (4.2 to 67.5)
== Pairs 20 to 60 s apart, and how many to expect 0.15 to 1 s apart if nothing links them
  1.5 to 4.0 deg between the callers: 685, 15
  4.0 to 8.0 deg between the callers: 465, 10
  8.0 to 15.0 deg between the callers: 311, 7
  15.0 to 180.0 deg between the callers: 2548, 54
  the ship's way changes arrivals from A by +0.1, +0.9, +1.1, +2.3 s at minutes 40, 63, 92, 110
  the ship's way changes arrivals from C by +1.1, +0.5, +0.1, +0.3 s at minutes 40, 63, 92, 110
  the ship's way changes arrivals from D by -0.5, +0.9, +1.4, +3.8 s at minutes 40, 63, 92, 110
== Question 1, answers at any lag up to 40 s: 240 counts, by chance 8.3 each; the largest of a day without answers exceeds z 3.88 once in 20
  if 10% of all codas answered another group, the scan would notice in 0.60
  if 20% of all codas answered another group, the scan would notice in 0.99
  if 30% of all codas answered another group, the scan would notice in 1.00
== Question 2, the control: groups shifted against each other 400 times give a ratio of 0.986, spread of its logarithm 0.136
  a true ratio of 1.45 would lie above 1 in 0.78 of such days
  a true ratio of 1.9 would lie above 1 in 1.00 of such days
```

**Passed.** The lower limit of every range is above 5 km (smallest 10.7 km, group A at minute 100). Shifted groups give a ratio near 1, and a true ratio of 1.9 would be seen.

## Spectra and pulse intervals

`python3 -I experiments/far_groups.py "$D" --audio`

```text
== Pulse interval of the clicks (ms; how far it stands out), by group and leg
  A  leg 1: 4.04 (4.0); leg 2: 3.92 (3.9); leg 3: 2.44 (1.4); leg 4: 4.06 (2.8); leg 5a: 4.04 (5.7); leg 5b: 4.12 (4.9); leg 5c: 4.12 (3.4)
  C  leg 1: 4.30 (6.4); leg 2: 4.10 (2.6); leg 3: 2.08 (3.4); leg 4: 3.92 (2.3); leg 5a: 4.80 (2.4); leg 5b: 5.08 (2.4)
  D  leg 1: 3.64 (5.7); leg 2: 3.92 (2.0); leg 4: 3.74 (1.8); leg 5a: 3.72 (1.9); leg 5c: 3.54 (14.9)
== Mean click spectrum, dB relative to 3-4.5 kHz, in kHz bands 2-3, 3-4.5, 4.5-6.5, 6.5-9, 9-12, 12-16
  19 July, group A: 271 clicks, -2.7, 0.0, -4.4, -10.8, -18.9, -30.7
  19 July, group C: 291 clicks, -2.2, 0.0, -6.2, -17.6, nan, nan
  19 July, group D: 415 clicks, 0.9, 0.0, -3.4, -14.2, nan, nan
  1706-53: 166 clicks, -5.3, 0.0, -3.0, -6.1, -11.3, -19.6
  1706-121: 102 clicks, -6.3, 0.0, 1.7, 1.2, -7.5, -15.7
  1706-291: 144 clicks, 0.9, 0.0, 0.5, -4.6, -10.4, -14.6
  absorption in dB per km: 2.4 kHz 0.17, 3.7 kHz 0.24, 5.4 kHz 0.34, 7.6 kHz 0.48, 10.4 kHz 0.72, 13.9 kHz 1.10
  group A: km more water than the other recordings, from 6.5-9, 9-12 and 12-16 kHz: 32, 19, 17
  group C: km more water than the other recordings, from 6.5-9, 9-12 and 12-16 kHz: 60, nan, nan
  group D: km more water than the other recordings, from 6.5-9, 9-12 and 12-16 kHz: 46, nan, nan
```

- **Species.** Repeated pulses 3.5–5 ms apart are what sperm whale heads produce. Where the pulse stands out clearly (4 or more), group A keeps 4.04–4.12 ms on legs 1, 5a and 5b.
- **Distance.** The highs that seawater absorbs are missing, more so for D and C than for A. That is the order the bearings give. The kilometres assume that all recordings share one source spectrum and that the sea surface takes no highs, so read them as a rough size only.

## Hidden codas

`python3 -I experiments/far_groups.py "$D" --plant 14 --procs 10`

```text
== Codas hidden in 43 minutes: of the pairs with a real call at least 15 degrees away, the table keeps
  0.886 of 273 within (0.15, 1.0) s and 0.945 of 1229 within (3.0, 10.0) s; near over local 0.938 (error 0.024)
```

## Wiring

`python3 -I experiments/array_codas.py "$D" --calibrate` measures how the delay across a neighbouring pair of hydrophones relates to the delay to a distant one. For 19 July the twelve combinations agreed with the positions in NOAA's workbook within 1.2%, for example 37.96 measured and 38.08 expected for hydrophones 4 and 5 with 3.
