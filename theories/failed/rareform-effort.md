# T-2048 · Does type richness track catalogue effort within Dominica units?

**The date-to-date association between sample count and type richness persists after matching each Unit's sample size, so simple catalogue volume does not explain it.** This is a descriptive reanalysis of reused labels, not evidence that any type has meaning or that a whale responds.

@SeiOkami with Codex · 2026-12-23 · [#2048](https://github.com/DenisSergeevitch/whales2human/pull/2048) · [frozen plan](../../experiments/rareform-effort-plan.md) · [program and independent check](../../experiments/rareform_effort.py)

## Result

In the pinned S01 `DominicaCodas.csv`, applying the frozen row filters leaves 8,106 codas across 109 Unit-date cells. Ten catalogue Units qualify (at least three dates and minimum cell count two), covering 96 of those cells and 86 dates. Within each Unit, Spearman correlation between date-cell sample count and observed type richness has median **+0.834** across Units. After exact without-replacement rarefaction of every cell to that Unit's minimum date-cell count, the median correlation remains positive at **+0.206**. All 86 whole-date omissions leave the median rarefied correlation positive, range **+0.077 to +0.367**. Leave-one-Unit-out medians are also positive, range **+0.112 to +0.300**. Under the frozen sign rule, this is residual richness beyond the simple effort adjustment, not an effort-only pattern.

The plan's conservative interval-match sensitivity flags 176 pairs (340 rows) within date, Unit and click count at the T-1662 1.01 ms tolerance. Excluding every candidate member gives median raw rho **+0.819** and rarefied rho **+0.356**. These many interval-near matches are not verified repeated views; the source has no recorder or onset column. A second implementation independently reproduces the primary eligible-row, Unit and median values.

## Limits

The correlations are descriptive; no inferential p-value or biological replication is claimed. Unit is a catalogue grouping, not a verified whale. S01 labels and dates have been reused in earlier analyses. A table without recorder identifiers, onset times or source audio cannot resolve repeated views or coda-label errors. Rarefaction standardizes observed type richness; it cannot estimate unseen labels or explain why labels were assigned. No discovery or progress-bar criterion changes.

## Reproduce

```sh
python3 -I experiments/rareform_effort.py --input "$D/S01/DominicaCodas.csv" --details
python3 -I experiments/rareform_effort_check.py "$D/S01/DominicaCodas.csv"
```

Expected primary medians: raw `0.833530`, rarefied `0.205944`; eligible rows `8106`; independent check agrees. Source SHA-256 is frozen in the plan. Do not publish original rows.
