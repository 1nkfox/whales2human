# Could unlisted trains change the conclusions?

23 December 2026. Exploratory extension after ae4456f0e, prior to measuring the new
contrasts. First read [the original test](plan.md) and [forward test](forward-plan.md).
We know the original Brier signs by day (+20, −23 May), the cap results, the per-file
totals and second-judge strings in [#1647](../../theories/current/missing-codas.md),
and our a15/b19 overlap. We have not overlaid these finds on the evaluation clocks.
b19 is outside both target panels. Its new leads cannot change a scored row.
Do not use a retrospective coda finder as an online predictor.

* Rebuild the forward searches of [#1647](../missed-codas/find.py) just on the 19
  role-marked launch worksheets. Verify the score ≥0, unscreened count, chronological
  order by (first,last) and [second-judge](../missed-codas/answers.csv) y/p count for
  each against [recordings](../missed-codas/recordings.csv). Use each find's complete
  sequence of 60 kHz peak positions. Keep the corrected answer field, so “s” never
  passes as a new coda. First try all y/p. Then allow all the screened-in candidates,
  including rejected and duplicate possibilities. These pools are finite, outcome-aware
  challenges. We do not know whether the labels are true or who produced these sounds.
* Matched sets. Hold each B history, winner, set, baseline distribution and original
  annotation fixed. Add any subset of the pool as other starts to that worksheet only.
  First insert all accepted, then all y only, then all screened-in. Separately bound
  over *every subset* by relaxing each alternative independently to all its possible
  categories with any subset. Combine this with independent 0 or ±20 ms intervals
  on each first and third mark, for added marks alone and for all marks. Use the
  six-case optimizer from [joint.py](joint.py). Include the corrected answer “s”
  only in the unrestricted all-find challenge. Report the denominator floor, bound
  on residual and on the ratio where defined. Check if the original 50% hurdle
  survives on adjusted and uniform probabilities. A failed relaxation is inconclusive.
* Independent of any finder, a hidden other start can only affect one stream's clocks
  in (a,a+1 s]. Give the adversary any union of k such intervals and allow any upgrades
  O→E/G and E→G there. With everything else fixed bound loss of the residual and
  half margin by weighted coverage. If total old O mass touched in a set is x,
  its cap can rise by at most x/(e+o). In the margin subtract t*x from this charge
  for O mass actually moved, t=0 or 1/2, adding winner charges 1 for E and t for O.
  Charge zero to previous G. Independently bound loss of the excess denominator by
  covered O mass. Use dynamic programming across times within streams, no double
  count, keep left endpoint open. Stop at first uncertified k or 150. For an upper
  witness put one new train 0.5 s before each E winner, gaps .15 and .15 s and
  at most one new train per selected winner, no data-dependent change of duration.
  Use chronological, most recent first, and owner-group-independent greedy loss
  (largest actual margin decrease over remaining choices). Give the best and the
  other results. Check small synthetic cases by exhaustive enumeration. These are
  stress tests, not estimates of the number of missed codas.
* For the 17 forward recordings only, classify each candidate as absent, A or B.
  Reconstruct the complete histories, eligibility and target on the .2 s clock for
  **each assignment**, using the original 20 ms lead for A, no new delay for B,
  and the same fully trained older coefficients, with and without E. Use the two
  losses in the forward plan. Ask if adding any subset with **any source roles**
  can make the transfer improve on 23 May or fail on 20 May. Then allow each
  additional train to shift as a whole by −20, 0 or +20 ms independently of its role
  (seven options including absence). Shifts are discrete probes. For a file that
  would require more than 100,000 scenarios, report the no-shift case and say so.
  Do not move already listed calls. Exclude any shift crossing a file edge. Do not
  discard implausibly close assignments whose inclusion can only weaken a guarantee.
  Use additivity over clips for the exact extrema of each ratio of sums. Find the
  zero of the sum of per-clip optimal margins (gain minus λ times tick count),
  check a realizing assignment and check a direct Cartesian product where tractable.
  Check zero additions against the original predictions. Fixed encounter data only.
