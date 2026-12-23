# T-1663 follow-up · Does an acoustic coda type transfer to an unseen social unit?

[Draft #2318](https://github.com/DenisSergeevitch/whales2human/pull/2318).

**No same-unit advantage was demonstrated; this is not evidence of equivalence.** Date-balanced macro type-recovery accuracy was 98.7825% with date-held training and 98.8372% when training excluded both the test date and social unit. The date-held minus unit-held difference was −0.0547 percentage points (date-cluster bootstrap 95% interval −0.8496 to +0.5137 points).

## Frozen comparison

The [initial plan](https://github.com/SeiOkami/whales2human/blob/fd0c304103b103cb59a279e5475fb347626775be/experiments/dominica-unit-date-transfer/plan.md) and [dated class-set clarification](https://github.com/SeiOkami/whales2human/blob/ef958a748992236e15ebf534ea06c0077a199be0/experiments/dominica-unit-date-transfer/plan.md) were committed before scoring. The test set is one recorded social-unit/date cell. For each cell the date-held training pool excludes the entire test date; the unit-held pool excludes both that date and that social unit. The same codas are evaluated under both fits.

Inputs are the 2005–2012 rows of the S01 `DominicaCodas.csv` table, pinned at SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`. Dates use day-first parsing. The source `Unit` labels F and U are grouped as F+U following [T-1663](../current/encounter-gap.md). No local dialogue roles are joined. Eligibility is five clicks, known unit, non-noise `CodaType`, and four positive finite ICI values. The features are the four log inter-click intervals in milliseconds. Each fit uses nearest class centroid; each training-defined class is supported by at least five examples in both pools and uses the same per-class sample count in both fits (cap 20, deterministic SHA-256 ordering). All five types are in the training class set in every fold; evaluation excludes no type or coda.

The [score script](../../experiments/dominica-unit-date-transfer/score.py), [independent checker](../../experiments/dominica-unit-date-transfer/check.py), and aggregate [date scores](../../experiments/dominica-unit-date-transfer/date_scores.csv), [unit summaries](../../experiments/dominica-unit-date-transfer/unit_scores.csv), and [summary](../../experiments/dominica-unit-date-transfer/summary.json) reproduce the comparison.

| Quantity | Date-held | Unit-held plus date-held |
| --- | ---: | ---: |
| Eligible/scored codas | 3,197 | 3,197 |
| Unit/date cells | 82 | 82 |
| Dates, grouped for uncertainty | 78 | 78 |
| Recorded social units | 10 | 10 |
| Supported types per fold | 5 | 5 |
| Date-balanced macro type-recovery accuracy | 98.7825% | 98.8372% |

The paired difference is −0.0547 percentage points; 10,000 paired date bootstrap replicates (seed 16) give [−0.8496, +0.5137] points. No test coda was excluded for unsupported type. The effect is small and reverses to +0.1387 points when F+U is omitted; the other nine leave-one-unit-out estimates range from −0.0992 to −0.0474 points. Thus the sign is sensitive to one repeated social unit, and the interval does not resolve a small same-unit advantage.

## Limits and history

This is an exploratory comparison on one previously studied catalogue, not an independent holdout. The `CodaType` labels and ICI features come from the same acoustic annotation scheme, so the high recovery rate is not independent validation of a biological call category. The recorded social-unit labels are retrospective and do not establish individual identity, caller, or listener. Nothing here shows how a whale responds to another whale.

The first scorer invocation wrote the date and unit CSVs but stopped while assembling JSON because the summary writer used a nonexistent cell-count key. That implementation error was corrected without changing eligibility, predictions, or scoring; a deterministic replay overwrote the tables, and the independent checker now reproduces per-date and per-unit values and the bootstrap interval. The corrected scorer and checker are committed before the final ledger updates.

This follow-up changes no discovery or progress-bar stage. A useful next test needs independently assigned social units and type labels from additional encounters, with repeat dates grouped before evaluation.

## Reproduce

Run from the repository root with the staged S01 file at the path shown:

```text
python -I experiments/dominica-unit-date-transfer/score.py ../private/DominicaCodas.csv
python -I experiments/dominica-unit-date-transfer/check.py ../private/DominicaCodas.csv
```

Source credit: Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas with Project CETI and the Dominica Sperm Whale Project, *Contextual and combinatorial structure in sperm whale vocalisations* (2024), [Nature Communications](https://doi.org/10.1038/s41467-024-47221-8), [pinned repository](https://github.com/Project-CETI/sw-combinatoriality/tree/7228c8eed2cc27ddd23b74c51aeccec9d762389e). The article is CC BY 4.0; no separate license for the table was identified. This contribution publishes code and aggregate summaries only.
