# T-1218 · Recorded outputs

[Page](../theories/current/vertical-line.md) · [Script](vertical_line.py) · [Replay](README.md#shape-of-the-2018-array)

`python3 -I experiments/vertical_line.py "$D" --procs 3`

```text
== The cable's sync pulse: files in which it falls within a sample of the full second, and its height
  channel 1: 30 of 30, 7 to 43 times the usual jump
  channel 2: 0 of 0 (an empty channel)
  channel 3: 30 of 30, 4 to 35 times the usual jump
  channel 4: 30 of 30, 4 to 21 times the usual jump
  channel 5: 29 of 30, 3 to 21 times the usual jump
== 28790 clicks on channel 3 in 30 files
  the click of vertical-order.md, delays to 1, 4 and 5: +44.48, -15.19, +15.92 ms; published +44.47, -15.19, +15.93
== Delays between neighbouring hydrophones, clicks matched at 0.85 or better
  20 m allow at most 13.0 ms at 1540 m/s
  ms:            0-12       12-13       13-14       14-15       15-15.5   15.5-16       16-16.25 16.25-16.5   16.5-16.75 16.75-17       17-17.5   17.5-18       18-20   
  5 and 3:      2733         412         568        1197         763         870         196         42           6           0           1           3           6     
    the edge (99% of those from 12 to 18 ms) at 16.28 ms needs 25.1 m
  3 and 4:      3776         690         648         756         248         123         171         329         336         116         10           2           7     
    the edge (99% of those from 12 to 18 ms) at 16.85 ms needs 26.0 m
  57 sounds from the top end reach 1, 5, 3 and 4 in turn; from 1 to 4 they take 61.4 ms (median), 95 m instead of 80
== Straight? 3249 clicks matched on all four, 124 of them in the first 2 minutes
  sections of 20 m: median misfit 0.20 ms in the first 2 minutes, 1.51 later; within 0.5 ms 69% and 12%
  sections of 25 m: median misfit 0.25 ms in the first 2 minutes, 0.96 later; within 0.5 ms 71% and 5%
  least bend between the sections 5-3 and 3-4 that a distant source needs, degrees, 90th percentile:
    min 0-2: 9, min 2-4: 22, min 4-6: 30, min 6-8: 31, min 8-10: 28, min 10-12: 30, min 12-14: 29, min 14-16: 28, min 16-18: 31, min 18-20: 21
== Sources told apart by the delays to 4 and 5 alone
  at least 1 ms apart, with 5 or more clicks in the minute: 5 5 5 6 6 4 5 4 5 6 6 6 6 6 3 5 5 7 4 7 5 1
  between two clicks of a source: 2% under 0.4 s, 43% 0.8 to 1.2 s, 44% longer (clicks missed or silence)
```

- **Exploratory.** The script was written after we had looked at the delays. There was no plan to freeze, because no whale's response is tested.
- **Independent of our detector.** The delays of one click agree with those of [#43](../theories/failed/vertical-order.md), which come from two other detectors.
- **Channel 5.** In one of the 30 files its pulse does not stand out from the noise.
- **The count of sources** is a lower limit on whales. Two whales less than 1 ms apart in both delays count as one.
