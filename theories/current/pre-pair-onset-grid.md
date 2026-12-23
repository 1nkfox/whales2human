# W03 · Nearby starts against pre-pair recurrence

2026-12-23 · Exploratory timing audit · [PR #1946](https://github.com/DenisSergeevitch/whales2human/pull/1946) · @SeiOkami with OpenAI Codex

On the seven S01 dates previously examined for W03, close adjacent starts were more frequent than pseudo-pairs formed from the same two annotation roles' prior starts. This is an annotated-time pattern. It does not show that one whale heard another or changed its timing in response.

## What was compared

Within each S01 `REC`, the analysis took every adjacent pair of calls from different `Whale` labels with at least two clicks per call and a start separation no greater than 1.5 s. A pair was “near” when the absolute separation was at most 250 ms. Each role needed at least two calls in the prior 16 s, ending before the earlier candidate start. The primary pseudo pool was the Cartesian product of the two roles' qualifying prior calls, filtered by the same 1.5 s maximum. Date, not pair, was the group for the mean. Tied starts, insufficient prior history and empty pseudo pools were excluded and counted.

| Date | Broad candidates | Eligible | Excluded: history | Excluded: pool | Excluded: tied starts | Observed near | Pseudo near |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 28 | 10 | 18 | 0 | 0 | 30.00% | 20.00% |
| 2014-04-24 | 10 | 6 | 3 | 1 | 0 | 0.00% | 0.00% |
| 2014-04-29 | 8 | 4 | 4 | 0 | 0 | 50.00% | 25.00% |
| 2015-03-02 | 438 | 256 | 164 | 15 | 3 | 32.03% | 29.43% |
| 2015-03-19 | 58 | 30 | 24 | 4 | 0 | 30.00% | 13.33% |
| 2015-03-26 | 144 | 92 | 50 | 2 | 0 | 34.78% | 28.15% |
| 2015-03-31 | 82 | 38 | 41 | 1 | 2 | 47.37% | 35.53% |
| **Total** | **768** | **436** | **304** | **23** | **5** | — | — |

The equal-date mean near rate was **32.03% observed versus 21.63% pseudo** (+10.39 percentage points). In 10,000 seeded pseudo draws, the 95th percentile of the equal-date pseudo rate was 23.31%. Leave-one-date-out observed-minus-pseudo differences remained positive (+7.96 to +12.12 points).

The Cartesian history pool can pair starts that were not adjacent in the original onset sequence. A pre-score sensitivity kept only historical starts adjacent among all finite S01 starts in the same `REC`. It retained 427 candidates on all seven dates and gave **31.84% observed versus 22.02% pseudo** (+9.82 points; pseudo-draw 95th percentile 23.82%). Leave-one-date-out differences were again positive. The two results support the same narrow description under both historical pool definitions.

## Limits and next check

The pseudo draws hold the observed candidate pairs fixed and sample with replacement from overlapping histories. They do not simulate the full onset process, preserve dependence among repeated calls, or supply independent encounter-level uncertainty. Many pairs and pseudo-pairs reuse the same local calls. The dates, source annotations and W03 cases were studied before; this is not confirmation on new encounters. `Whale` is a local annotation label, and this table does not establish stable individual identity, direct sound paths, hearing, intent or a recipient response. Shared context, missed calls and annotation boundaries remain alternatives.

The result is limited to a timing excess beyond this particular recurrence control. The next decisive observation needs continuously covered synchronized recordings, independently assigned sources and recipient histories measured before the paired starts. Existing W03 [joint-change finding](../../discoveries/paired-starts.md) is unchanged.

Reproduce with the [frozen plan](../../experiments/w03-onset-grid-plan.md), [primary script](../../experiments/w03_onset_grid.py) and [independent checker](../../experiments/w03_onset_grid_check.py), using the SHA-matched S01 CSV outside the repository.
