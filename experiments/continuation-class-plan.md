# Is one bit enough?

[Initial timing forecast](continuation-time-plan.md) · [First follow-up](continuation-time-check.md)

After seeing the timing loss, the confidence bound and Brier scores for the two follow-up targets, keep the same cases and splits. Six opening-class changes accounted for most of the later primary gain on catalogue repetition. Could a simple class match explain the forecasts? Does adding anything about the A call help? This check is exploratory and separate from the timing test.

For each of two binary outcomes, a repeat of B's previous catalogue label and agreement with B's previous mark-three wait class, retain the original type-only probability p0 and the ratio-bin probability p trained for that outcome. Compare to always predicting agreement and to predicting the following bit M.

- For the label, do the current and previous B opening gaps fall on the same side of .2 s?
- For the mark-three wait class, do the current opening gap and the **previous** B wait to mark three fall on the same side of .2 s?

Use ≤.2 s versus longer throughout, with timeout long and waits from each series' own issue. The bit uses no current mark past issue. It can be right by guessing a common class. The main rival C learns agreement frequencies given previous type T and M. Use the same rule (hits + 5 times parent forecast)/(cases + 5) within each cell, starting with p0. Then fit successively finer cells.

1. B adds the original four-level B opening ratio bin to (T,M), shrinking toward C.
2. A adds two bits to this last cell, whether a1's opening and its mark-three wait are each ≤.2 s. Shrink toward B.
3. For the wait outcome separately, test a fixed 7% pull from B toward the indicator that a1 and b0 have matching mark-three wait classes. Also maximize that pull's Brier gain in hindsight over a single weight from zero to one.

Compare Brier losses of p and B against C, A against B and the fixed pull against B. Show absolute scores for the designated views and fallback counts when cells are absent. Require a positive gain on each of the 16 earlier and 128 later view choices for a stable direction, then check every single score-date deletion with forecasts fixed, pooled case weights, and exclusions of known shared wearers. Treat ties within 1e−12 as zero. Report later examples where the opening failed. No alternative threshold search. This only tests two bits from A and a fixed class pull. Even a gain could reflect changing type mixtures or shared activity. None of these probabilities forecast a new call or establish an intended response.
