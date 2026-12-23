# When the second worksheet has no row

Exploratory follow-up after the dual-view and dense shifts. We saw that a15
lines 9 (five marks) and 16 (nine) have no corresponding b19 worksheet row.
For line 16 the joint three-mark score beat all 200 coarse shifts but the
one-mark check faced 1,237 of 9,902 equally good placements. This does not
settle B1. Test a different object, the full train. [#1087](../../theories/current/paired-snr.md)
found candidate copies a15.8 and b19.11; [#749](../../theories/current/two-tag-labels.md)
tracked sounds without resolving caller identity. This is a search for candidate
annotation omissions only. Never turn a full-row match into detection before onset.

Use the a15/b19 and a16/b21 supplementary channels and each direction of transfer.
The a16/b21 pair has not entered our raw time-shift audit and is the local transfer
check. For each direction:

1. Find unique equal-count matches with ≥3 marks, all intervals within 2 ms and
   absolute start offset within .1 s of 1.190 or 18.280 s per #749. Require at
   least three anchors. Use the median signed lag as the clock prior. A candidate
   row has ≥5 marks, no target worksheet start within .05 s of its shifted start
   and room for the entire mark pattern, ±5 s shifts, ±10 ms offset search and
   .11 s rank neighbourhood on target. Treat listed matches as a detector positive
   control with the same length and coverage thresholds. The two known pairs and
   all other rows remain in the record even when the test is unavailable.
2. Use the 1 ms local upper rank from the preceding check in both bands. At any
   frame weight the worse of the two ranks. On unlisted candidates mask every
   target frame within 10 ms inclusive of any target annotation (rank = 1). Score
   all marked positions at the same offset within ±10 ms of the nominal clock,
   1 ms steps, with a ±1 frame tolerance per mark. Sum negative log ranks after
   removing the single largest term. Take the maximum over the 21 offsets,
   resolving ties closest to zero, then earlier. Count hits at rank ≤.10.
   For a second test, fit each offset without the tested pulse, using the sum of
   all remaining terms. Require at least four hits and at least two thirds of
   marks to survive that leave-one-out test. Use all 9,902 shifted copies from
   the dense check with no re-selection of eligible source rows.
3. Propose a candidate for a blind listening queue only if its observed trimmed
   score strictly beats at least 99% of the shifts, it passes the leave-one-out
   count, and the positive controls in that direction have at least 50% passing
   *both* criteria (at least three controls). Compare number passing to a common
   shift per overlap and separately to the most extreme shifted row score per
   family. Report overlaps with shifts, untestable controls, trimming, cases
   without a match and any repeated independent evidence. Rank fractions are
   descriptive, neither p-values nor probabilities of identity. Check the
   two named templates also with no mask. Keep ambiguous single marks unresolved.
4. For the frozen forward task, decompose the E model's Brier gain into exposure
   and complement, preserve the predictions on unexposed rows as a sensitivity,
   and compute the best convex step between the two fixed columns by day and
   pooled. Use a weight selected on S19A out-of-fold forecasts only for a
   secondary May transfer. Do not fit on May to rescue the primary failure.
