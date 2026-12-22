# Which of two recent reference tracks made the next click?

Exploratory Stage 1 after #1060 and #1435. Their pair and tracking
results are known. No new dates. The question is whether adding spectrum
to timing and level improves a two-track decision on an unseen site,
given correct reference history. This does not test recognition across
encounters. No prediction of animal behavior or listener inference.

## Sample and pairing

Use all 26 #1435 evaluation FLACs, unmodified #1060 calibration by
recorder and #1435 direct-path SW classification and channel-one features.
Rebuild all_sw in chronological order. Retain all tracks and clicks,
including outside the overlap mask. Unlike #1435, no angle, multipath,
regularity or overlap cuts on pairs. Otherwise membership could depend
on the target label. Four channels, future observations and signal
features help select the supplied tracks. They are provisional references.
The mono decision is conditional on preselection and oracle history.

At each click j take the last two distinct reference IDs strictly
before j in all_sw order, most recent first. Require two previous
clicks from each. All four ages must lie in [0.05,2.50] seconds.
No replacement candidates. Only now read the target ID. Keep targets
matching either candidate for the primary forced choice. Count neither
separately. Report every date. Require at least 20 queries of each answer
position per date, at least six dates and at least two per site.

## Prediction and checks

Train on qualifying BLE dates to test SAV and conversely. Use only
eligible closed queries for training. Give each of the four pairs
target 1 if it links the current click to its true track and 0 otherwise.
Use #1435 equal-date/class weights, training-only scaling, L2 logistic
fit and exact temporal features on the full SW timestamp stream.
Compare timing T, amplitude A, T+A, and T+A plus the five spectral
distances S. No IPI, bearings, track names, station or truth-derived
regularity as inputs. Average the two probabilities per candidate.
Higher wins, ties half. Measure accuracy equally over answer positions
then over dates. Require TAS gain over TA >2 points, positive on both
sites and after dropping each date score. Show omission of May 1 2019
given its proximity to April 30. Report nearest-in-time, latest pair
alone, and swapping the two candidate spectral blocks at test time,
preserving recency order within blocks. Require gain over the swapped
control. Repeat with greedy disjoint sets of five clicks within dates,
reporting support. Shared track labels and two sites limit inference.

For a separate rejection diagnostic, issue only if the largest TAS
mean is >=0.80 and the other <=0.20. Show named, wrong and withheld for
closed and neither cases. No threshold selection. A successful closed
choice cannot validate a missing-source decision.
