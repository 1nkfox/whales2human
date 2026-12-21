# W02 · What measurement differences could change the two March 31 calls?

Exploratory sensitivity check, base 9fd51e07, @weals-theater with Codex.
The [45 decisions](dive-events.csv), individual margins, returns, and the five
disagreements are already known. Prior work includes [the paired opening for
2472](../theories/current/paired-descent.md) and neighboring links near 2552.
The following choices precede the new perturbations and timing comparisons.

Keep [W02](../discoveries/dive.md) exactly as scored. Use S01 and S06, the
same tag, rows, time origin, five-sample trailing median, release guard,
nearest 10 Hz samples at −6 s and −1 s, speed ≥0.9 m/s, first-to-fifth
span <500 ms, and original floor and 50-sample return rule at 20 minutes.
Replay all 45 and check input digests first. No re-selection or fitting.
The caller may be misassigned. No recipient or independent replication.

* Primary alignment diagnostic: shift the pressure clock by one sample in
  either direction, moving both speed endpoints and the depth and follow-up
  together. Also enumerate the grid of integer offsets from −10 to +10 samples
  as a stress test. Apply each common offset to all three sw090b decisions.
  Give the closest grid changes and any lost eligibility, not a best offset.
  Check the finer effects of printed time precision against indexing boundaries.
* Derive the change in the five-second depth difference required for each
  speed decision to switch, the minimum opposing endpoint errors, and the
  effect of a common additive bias. Check on the trace, including the effect
  of the trailing median. Bound robustness of the outcome via the shallowest
  five-second run in the 20-minute window. Do not assume an accuracy spec.
* For clicks, give the signed change to the strict span boundary. Distinguish
  common onset shifts, opposing endpoint errors and numeric rounding of the four
  intervals. Check S19A and S81A by recording and unique onset within 1 ms as
  related copies. Seek another view from sw090a using only neighboring S01
  anchors. Exclude the target on b, apply the [paired-descent](paired_descent.py)
  four-gap (<2 ms), modal-second and one-to-one checks to the remaining pairs.
  Use the median offset of the three nearest anchors within 120 s on b.
  Require exactly one annotated start on a within 100 ms of the projected
  arrival and at least five clicks. Do not use target intervals or role to
  select that view. Report residual and interval differences, even on a mismatch.
  Another arrival includes path and clock effects. Never substitute its depth.
* Report pooled and equal-date accuracy differences on all seven dates.
  Distinguish observed discrepancies from single and joint counterfactual
  switches, leaving other decisions fixed for those scenarios. A change in
  the recorded input is consequential if a binary decision changes. An observed
  crossing warrants review, a hypothetical one is only a sensitivity bound.
  Unknown calibration, missing matches or lack of independent marks leave
  physical error unresolved. No probability inferred from offset counts.
