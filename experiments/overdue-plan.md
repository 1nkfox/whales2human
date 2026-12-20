# W03 / T02 · Could the other voice wait for an overdue click?

@Bzunami · Exploratory timing audit. Already seen W03's lags, margins and
joint labels, the S01 schema, recording/role counts and first example, and
related PR summaries (#17, #21). Prior gap deadlines have not been scored.

Use all 13 S01 rows of paired-starts.csv (three development dates).
Exclude six S04 pairs without equivalent S01 histories. No fitting, held-out
claim or inference from unmarked silence. Use adjacent local roles A then B
as in W03, never wearer IDs. Verify row mapping, previous A within REC,
regular opening, lag and split labels against hashed S01. Stop on disagreement.

At A's first click start a timer as long as the **longest of the first four
gaps of A's preceding regular coda**. If A2 and B1 both remain pending at
expiry, predict B starts a split five by 1.5 s from A1. Score only within
W03's retrospectively selected pairs. Compare B splits per alarm with their
fraction in all pairs and with a shorter-rule alternative (repeat A's prior
first gap, which need not be shorter). Report false alarms and misses by row.
Shared scheduling could explain all hits. Rotate B labels within each REC
over all cyclic offsets, preserving alarm times and counts, for expected hits.

Primary necessary condition for this mechanism in BOTH known S01 joint
changes: B1 lag minus deadline must be positive and A2 still pending.
A nonpositive margin defeats that case. Show remaining budgets under
0, 10, 25 and 50 ms combined extra travel and response costs, plus ±1 ms
timing sensitivity. These are scenarios, not physiological estimates.
Passing means possible only. Report by day and remove March 26.
No generalization from one positive date. Recount independently.
Run python3 -I experiments/overdue.py PATH_TO_S01_DIALOGUES_CSV.

## After scoring · sensitivity only

The primary timer hit 2/3, first-gap 2/7. Inspection of 1915 showed a
sixth click. Challenge the opening-only definition by timing out at the
longest gap anywhere in the previous coda. Same rows, known outcomes,
no new claim. This deliberately includes long tails outside W03's opening.
