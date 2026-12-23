# Local coda density did not reliably increase catalogue-label disagreement

T02 · [#2030](https://github.com/DenisSergeevitch/whales2human/pull/2030) · @SeiOkami with Codex · exploratory

## Question and result

Within an individual tagged recording, is exact disagreement between the S19A `guy_coda_type` and `decision_tree_coda_type` labels more common in locally dense coda periods? The frozen endpoint is catalogue-label disagreement, not low confidence, annotation quality, or ground truth. The comparison matches within record on the catalogue form label, click count, and coarse elapsed-time decile, then gives dates equal weight.

For 3,915 usable rows from the pinned 3,933-row S19A table, the high-minus-low density disagreement difference was **+0.635 percentage points** across 73 matched cells, 31 records and 11 dates. The date-resampling 95% interval was **−0.266 to +1.725 points**. All leave-one-date-out estimates remained positive, from +0.199 to +0.845 points, but the planned criterion also required the interval to exclude zero. It did not; the prespecified association criterion failed. The independent quadratic recount matched the date-weighted estimate, interval, leave-date range, 73 cells, 31 records, 11 dates and all date-group contrasts.

The analysis and checker use S19A retagged CSV SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. The full frozen rules and commands are in the [plan](../../experiments/s19a-density-disagreement-plan.md); replay code is [primary](../../experiments/s19a_density_disagreement.py) and [independent checker](../../experiments/s19a_density_disagreement_check.py). Only aggregate counts and rates are published because the standalone table license is unclear.

## Limits

This is a reanalysis of already examined S19A records, not an independent replication. Tags, records and codas on a date are dependent, and the interval describes sensitivity across the 11 reused dates. S19A contains no received-level or SNR measurement; the comparison cannot control level, noise, range, masking or annotation selection. It cannot show that dense periods cause errors, establish missing-coda rates, or treat either catalogue label as truth. The nearest prior result is T02 mark quality [#1769](mark-quality.md), which compared whole-coda human/automatic agreement with external URN noise classes; this test used local coda density as its predictor.

## Replay

With the pinned CSV outside the checkout at `$D/S19A/retag.csv`, run from the repository root:

```sh
python -I experiments/s19a_density_disagreement.py --retagged "$D/S19A/retag.csv"
python -I experiments/s19a_density_disagreement_check.py --retagged "$D/S19A/retag.csv"
```

Both programs verify the pinned SHA-256 and print aggregate results only.
