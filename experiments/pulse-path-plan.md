# Does a second pulse travel the same way as the first?

[T-85](https://github.com/DenisSergeevitch/whales2human/pull/85) · @khakhulin with OpenAI Codex

Follow-up to [the receiver discrepancy](../discoveries/pulse-views.md).
The [turn prediction](../theories/failed/pulse-turn-5s.md) stays retired.
This test addresses how an apparent interval can arise. It cannot identify
the old marks, establish a whale heard them or change the behavioral score.

## Before reading pressure samples

I have seen the previous Dominica results, the Norway studies in this
repository, the [S09](../SOURCES.md#s09-whalesonic) overview, the archive
guide and instrument metadata. The S87M annotation download returned
an access error. Use S09 directly. Recording summaries mention sperm whale
clicks at high density. Individual sources and species remain unassigned.
These are new observations relative to our Dominica test. Other teams have
used parts of these recordings for different questions.

On one buoy the top hydrophone sits above three others on a tetrahedron
of side 0.5 m. Compare the same two transient sounds at all four sensors.
If both travel the same path from a stationary source, their spacing should
be the same to first order. For a distant source and flat reflecting surface,
a reflected copy should arrive from above with reversed polarity. Its
separation from the first arrival should increase with receiver depth.
For top spacing L, nominal array depth h and an upright regular tetrahedron
of height H = 0.5 sqrt(2/3) m, predict a **longer** gap at the lower three
by H L / h on average. Compare this prediction with zero change and the
opposite sign. This approximation can fail with tilt, waves, refraction,
timing errors or a nearby source. Another source, a different reflection
or a different choice of pulse can also change the gap.

Use the first 180 seconds of 11 January 2024 08:00:48, Rec-B, for method
development. Choose a repeat on the top sensor in the original 1–7 ms
range. Locate both arrivals independently on the three side channels
without using the predicted gap. Inspect errors by polarity. Lock all
screening, comparisons, support, sensitivity and a failure rule before
measuring five other dates. Use the first 180 s of Rec-B on 15 December
21:24:43, 22 December 10:14:30, 24 December 23:05:40, 29 December 17:12:53
and 1 January 17:01:42, selected by archive descriptions alone. Keep all
views of a date together. Report missing files and nulls. A result confined
to one date or also present with displaced timing is insufficient. Test
another instrument if possible. No biological replication from multiple
channels of one click. Keep the raw samples and locations outside the tree.

## Pilot and lock for the other five dates

January 11 gave 772 anchors, 557 potential repeats at absolute correlation
≥0.55. Both pulses matched the three sides at ≥0.80 and margin ≥0.10
in 203. For the 113 inverted repeats at this stage the **nominal echo lost**
to zero change, 58.7 vs 32.6 µs mean absolute error. We inspected side
cutoffs .55, .70 and .80 and top cutoffs .55, .70, .80, .85 and .90.
At .80 on top there were 55 inverted repeats (34.1 vs 56.2 µs)
and 24 same-sign repeats (42.3 vs 21.9 µs). This choice is exploratory.

A pilot plane-wave screen failed. Using the nominal 0.50 m edge,
no pair passed a requirement of 61–75 samples/m for both
arrivals among side matches ≥0.55. For each first arrival take the four
arrival times in samples, subtract their mean and take the Euclidean
length times sqrt(2). For a regular tetrahedron this equals the edge
divided by wave speed in samples. On the 203 strong pairs its median,
times an assumed 1450 m/s divided by 100000 samples/s, gives 0.3814 m.
This is an effective scale, not a correction to instrument metadata.
Drop that veto and freeze **both** 0.50 and 0.38 m. For 55 inverted
pilot pairs the latter gave 18.0 µs, vs 35.2 µs after cyclic shifts.
Rec-D on the same five evaluation dates has a nominal depth of 9.6 m,
versus 19.1 m on B. Test D separately with identical rules and no fitting.
Downloaded file metadata and hashes only on the other dates, no scoring.

- Apply a causal order-3 Butterworth bandpass 4–22 kHz at 100 kHz. Take
  30-sample RMS maxima on Top, height ≥8 times median, spacing ≥1500
  samples and guard 1700 samples on each end. Find the strongest absolute
  normalized dot product of a centered 60-sample snippet with copies
  100–700 samples before or after. Require copy RMS ≥20% of the anchor
  snippet RMS and ≥5 times the noise median. Require |correlation| ≥.80.
  Order by arrival time, separating inverted and same-sign matches.
- For each pulse independently choose the largest **signed** normalized
  dot product to the corresponding Top snippet on each side within ±36
  samples. Require ≥.80 and ≥.10 clear of any rival ≥4 samples away on
  all six matches. No gate on the measured difference or expected delay.
  For each pair average the three side gaps and subtract the Top gap L.
  Print locations and errors. Report the .55 Top rule as a sensitivity.
- Compare mean absolute errors of zero, nominal and pilot-scale reflection,
  reversed pilot-scale sign, wrong buoy depth, and every nonzero cyclic
  shift of pilot-scale predictions among inverted pairs on that buoy/date.
  Report the shift mean. Use one vote per date, show date omissions,
  and report the same-sign group separately. Test a constant timing
  offset with the median prediction for that date. Also compute timing
  error per individual side and leave each side out of the mean.
- Require ≥10 inverted pairs per buoy on each of ≥3 common dates.
  Use all such dates. For evidence of an echo-like component require the
  0.38 m model to beat zero by ≥20% on **each buoy** in date-mean error,
  beat shifted, opposite and swapped-depth assignments on each buoy,
  retain positive savings over zero after each date deletion, and have
  more absolute savings for inverted than same-sign pairs where both
  are supported (≥10 each). Report the nominal model even if it fails.
  Missing support or inconsistent checks are inconclusive. Loss to zero
  rejects the corresponding general prediction there. Do not promote a
  subgroup based on test results.
- Additional check independent of the second side-pulse selection.
  Where only the first matches pass, look for an inverted copy of each
  side's own first pulse within ±2 samples of the predicted later time.
  Compare mean signed similarity under the 0.38 m prediction, no change
  and the opposite direction. Report this for all first-pass inverted
  candidates, regardless of whether the second matches passed. No
  inference of species, direct path, exact reflector, hearing or behavior.
