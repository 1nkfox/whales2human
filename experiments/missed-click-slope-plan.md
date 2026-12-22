# Plan: how many of the six groups with faster long codas survive missed clicks?

Exploratory: the recordings and the unscreened slopes are already public · @yesetsissenov, prepared with Claude Code (Claude Opus 5.6) · parent [T-1298](../theories/current/longer-faster.md)

**Question.** T-1298 found that codas with more clicks have shorter gaps within a day in six of ten groups (EC1, PALI, PO, RI, SH, SI). An unmarked inner click takes one click away and leaves the span. That alone makes a negative slope. How many of the six remain once wrong click counts are allowed for?

## How often is a click count wrong?

This was measured before any error was planted, and it fixed the limit.

| Evidence | Wrong count |
| --- | --- |
| The same call marked on two tags, [S01](../SOURCES.md#s01-dominica-dialogues) dialogues, matched by start times only as in [ornament agreement](ornament-agreement.md) | 11 of 402 calls of 3 to 10 clicks = 2.7%, 95% upper limit 4.8% |
| Later release [S19A](../SOURCES.md#s19a-retagged-deployment) against `DominicaCodas.csv`, same coda number | 27 of 3,774 = 0.7%. All 27 gained clicks |
| Published automatic detector ([Gubnitsky and colleagues 2025](https://doi.org/10.1038/s41598-025-97009-z)) | all clicks found in about 70% of codas, so about 30% incomplete |

**Limit: 5% of codas.** It stands for every kind of wrong count together. **Stress level: 30%**, an automatic detector, which is not how these tables are described.

## Rule

Rows, dates, slope, sign flips and Holm step over ten groups come unchanged from [longer_faster.py](longer_faster.py). A group **survives** if its slope is below 0 at adjusted p ≤ .05 in all of these:

1. T-1298's test as published.
2. **Screen.** The same test without codas that equal another coda of that group and date with one inner click taken out, each gap within 10%. Rule and tolerance are those of T-1489.
3. **Offset.** The same test after taking off the slope that errors in 5% of codas make by themselves. That slope is measured with tempo shuffled within each date. Seven kinds of error are planted one at a time, and the most negative one counts for each group.

The kinds: inner click missed; the same with a chance that grows with length; first or last click missed; extra inner click; extra click at the end; two codas joined; two overlapping codas marked as one.
