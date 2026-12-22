# Rank diagnostic after the three calls

Do not change any threshold. Compare the rankings at the same
per-file suggestion counts as #1638 sparse timing with both gates.
Also select the top 30% of real queries in each transfer file (floor)
and score top choice on all. Use local methods only at the two latter
budgets. Assess the cost of the masked examples by refitting the
same full model on unmasked SAV trials only. No fitted BLE cutoffs.
