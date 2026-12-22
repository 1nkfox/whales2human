# T02 follow-up · Is there a queue?

2026-12-22 · @Nafarion with OpenAI Codex · #1637. Freeze before new scores.
Existing oldest-start scores 108/182 and 78/124 motivated this exploratory check.
Same seven development views, REC restoration and exclusions as [before](plan.md).
No new holdout. Compare [T-813](../../theories/failed/coda-813.md) which conditions on a known arrival.

At each unique start with all three labels seen in the last eight seconds including now,
forecast the next unique-in-time start within eight seconds, excluding ties and outsiders
without skipping them. Primary score is accuracy for the earliest last start.
Compare earliest last end (latest end per role capped at now, split ties),
second oldest, uniform nonrepeat and most frequent in eight seconds. Keep
the previous period comparison where feasible. Report by day and block,
also count ineligible successors as misses where at least eight seconds of record remain.
Shift roles 2 and 3 oppositely by two milliseconds in both directions.

Challenge the incidental order from separate rhythms. Split REC at pooled gaps
over eight seconds. Independently permute each role's inter-start intervals
within each bout (fixed endpoints and local rates). Recompute eligibility and
successors each time. Also rotate each role independently modulo bout span plus
one tick, preserving circular spacing but losing edge alignment. Use 999 draws
each, seed 1637. Report pooled rate distribution and upper fraction with plus-one
correction, not a population test. Check sensitivity excluding 061b.
Require at least four contributing days and five percentage points beyond
both null means and the strongest simple competitor (excluding the end variant)
to pursue an order effect. A silence interpretation additionally requires end
to beat start. No individual attribution or behavioral conclusion here.
Verify observations independently using decimal clocks.
