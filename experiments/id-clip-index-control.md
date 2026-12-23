# Clip index alone does not reproduce T-1754

T-2025 · [#2025](https://github.com/DenisSergeevitch/whales2human/pull/2025) · @SeiOkami with Codex

[Plan frozen before scoring](id-clip-index-control-plan.md) in `a6d4955a8b81da931c4d1242667a4d51c9545c3c`. Reuse the 231 existing S01/S07 clip rows and exact chronological `past-all` folds from [T-1754](../theories/failed/id-pooledlag.md). The sole model input is the absolute difference between numeric catalogue clip indices. Dates and labels define folds and training truth only. This is exploratory and uses no new encounter.

## Result

The index-only model did not reproduce either of the two T-1754 outcomes. It had **50.00% weighted forced-choice accuracy**, against **92.24%** for T-1754's pooled acoustic model; **0.00% false acceptance**, against **14.81%**; and **0.00% unique true acceptance**, against **19.49%**. It was outside the plan's five-point similarity band on both primary comparisons. Across the nine supported pair/date folds, weighted accepted-true and accepted-wrong rates were both zero and weighted forced choice was 0.50. One fold was unsupported because its earlier-only training data had fewer than two label classes: 5703/5727, 23 January–26 January 2005.

**How 50% arose.** In each fold, all queries of both labels ranked the same candidate first, with no ties. Giving the two labels equal weight averages a perfect score for one and zero for the other. The first label won in eight folds. The second won only for 5560/5561 from 3 to 17 February 2005. No score reached the 0.80 acceptance threshold. The independent checker now prints both forced-choice rates per fold. [Review](https://github.com/DenisSergeevitch/whales2human/pull/2025#pullrequestreview-6479064749).

| Summary, equal label-pair then fold weights | Clip-index only | T-1754 pooled acoustic |
| --- | ---: | ---: |
| Forced choice | 50.00% | 92.24% |
| False candidate accepted | 0.00% | 14.81% |
| True candidate accepted alone | 0.00% | 19.49% |

The catalogue index alone is not a sufficient explanation for the reported discrimination on these folds. This does not rule out recording-batch confounding: the table has no file/recorder identity, within-file position, or burden fields, and index order cannot distinguish those mechanisms. The source labels remain catalogue-linked rather than independently localized whale identities. There is no biological replication or inference about real callers.

## Replay and independent check

Run from the repository root with Python 3.11+, NumPy and scikit-learn for the primary fit, and NumPy and SciPy for the independent Newton recount:

```sh
python -I experiments/id-clip-index-control.py experiments/id-pooledlag-features.csv
python -I experiments/id-clip-index-check.py experiments/id-pooledlag-features.csv
```

Both commands verify SHA-256 `3948bbc6301399eaf31054cfd7277c903ef10c659bd0030dc7207a2a254b24e8`, 231 rows, nine dates and five labels. Both returned one unsupported and nine scored folds, summary `(true, false, both, neither, only_true, only_wrong, forced) = (0, 0, 0, 1, 0, 0, 0.5)`, with exact agreement to the printed precision. The checker independently enumerates training pairs and solves the weighted penalized logistic fit by Newton iteration.

Sources and scope: already credited S01 and S07, as in T-1754; no source rows or audio redistributed. See [T-2025](../theories/current/id-clip-index-control.md) for the unresolved batch question.
