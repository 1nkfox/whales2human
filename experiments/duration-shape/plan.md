# T02 · How much caller information survives removing pace?

2026-12-22 · @Nafarion with OpenAI Codex. Exploratory.
Reuse the S01 historical catalogue and the #1275 screen through
same-date duplicate removal. The review already gives 57.08%
duration, 44.29% shape and 44.56% full in three same-unit and
same-era-age 5R1 pairs. We know #1287's full and masked results
and the #1304 checks on 7i. No fresh data. Test two implications
on the original rows. Roster and final type are known retrospectively.

1. Does duration distinguish peers under equal date coverage?
   Reproduce the three scores. For each pair hold out a whole
   date, training both templates exclusively on the intersection
   of their other dates. Test both names only on shared days.
   Require at least two pairs with two shared dates each, 20 calls
   and positive duration gains over guessing and shape in each
   eligible pair. Require five points over 50% overall. Sparse
   support leaves this comparison open. Also allow unshared test
   dates with shared training, hold out whole years with each
   name still represented, use strictly earlier dates, and remove
   each date or pair from the original sample. Require the ordinary
   duration advantage over chance to survive each pair deletion
   and each supported date deletion (at least two intact pairs).
   This robustness prediction can fail even with sparse shared dates.
2. Does the closing five advantage survive pace removal?
   Use exactly #1287's 138 trials in 6i–9i. Compare the first
   and last four gaps as raw log gaps, log total time, and log gaps
   centered within that window. Require the centered closing
   advantage to reach five points, positive in three types, positive
   without 7i and under every single-date deletion with all four
   types represented. Also show the same comparison within unit.
   #859 compared similarity to earlier five-click calls, a different
   outcome. These windows overlap and do not establish a signature.

Nearest Euclidean template per feature, calls averaged within
training day then dates per ID. Split ties at 1e-10. Balance
credits by day per ID, ID per pair or type, then pairs or types.
Require two available candidates in every contest. Rebuild rosters
after exclusions, requiring two dates per ID before splitting.
Report raw counts, row locators and independent reconstruction.
No inference of intent, reception or biological recognition.

## Diagnostic after seeing scores

Duration gave 57.08% on 171 calls and 43.49% on the 83 with
prior profiles. Only one pair supported fully shared days.
The centered closing difference was −4.50 points. To separate
selection from the choice of references, keep the original
predictions on precisely the 83 prior-eligible calls, the 36
fully date-matched calls and the 87 with common reference days.
Compare these to their restricted-reference predictions. Do not
change the thresholds or treat these comparisons as new data.
