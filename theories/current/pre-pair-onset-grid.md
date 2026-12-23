# W03 · Nearby starts against pre-pair recurrence

2026-12-23 · Exploratory timing audit · [PR #1946](https://github.com/DenisSergeevitch/whales2human/pull/1946) · @SeiOkami with OpenAI Codex

On the seven S01 dates previously examined for W03, adjacent starts within 250 ms were more common than pseudo-pairs formed from the same two annotation roles' prior starts. This is an annotated-time pattern. It does not show that one whale heard another or changed its timing in response.

## Date-wide result

The frozen plan named seven dates and grouped all views by date. Its literal date-wide reading includes every mapped S01 tag view on those dates: `sw106a/b`, `sw114a/b`, `sw119a/b`, `sw061b`, `sw078a/b/c`, `sw085a`, and `sw090a/b`. This is the primary date-wide result. The original run used just one named tag per date (`sw106a`, `sw114b`, `sw119b`, `sw061b`, `sw078a`, `sw085a`, `sw090a`); that subset is shown below as the canonical-tag sensitivity.

| Date | Candidates | Eligible | Excluded: history | Excluded: pool | Excluded: tied starts | Observed near | Pseudo near |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 52 | 23 | 29 | 0 | 0 | 30.43% | 42.39% |
| 2014-04-24 | 10 | 6 | 3 | 1 | 0 | 0.00% | 0.00% |
| 2014-04-29 | 16 | 9 | 7 | 0 | 0 | 44.44% | 22.22% |
| 2015-03-02 | 438 | 256 | 164 | 15 | 3 | 32.03% | 29.43% |
| 2015-03-19 | 70 | 30 | 36 | 4 | 0 | 30.00% | 13.33% |
| 2015-03-26 | 144 | 92 | 50 | 2 | 0 | 34.78% | 28.15% |
| 2015-03-31 | 158 | 76 | 79 | 1 | 2 | 52.63% | 41.89% |
| **Total** | **888** | **492** | **368** | **23** | **5** | — | — |

The equal-date mean was **32.05% observed versus 25.34% pseudo** (+6.70 percentage points); the pseudo-draw 95th percentile was 27.50%. Leave-one-date-out excesses ranged from +4.12 to +9.81 points. The 2014-04-16 date reverses direction (30.43% observed versus 42.39% pseudo), so the positive mean is not a uniform date-level pattern. Pooled across pairs, observed minus pseudo was +5.12 points.

## Canonical-tag sensitivity

The original implementation selected one named tag per date. It yielded 436 eligible of 768 candidate pairs: **32.03% observed versus 21.63% pseudo** (+10.39 points by equal-date weighting; pseudo-draw 95th percentile 23.31%). Every date-deletion difference was positive (+7.96 to +12.12 points). Pooling pairs instead gave +5.56 points; the 2015-03-02 date supplied 256 of 436 eligible pairs. The canonical-tag subset contributes 436 eligible pairs; 2015-03-02 contributes 256. Pooled across those pairs, observed minus pseudo is +5.56 points, compared with +10.39 points when dates receive equal weight.

The Cartesian historical pool can pair starts that were not adjacent in the original onset sequence. The pre-score adjacency-matched sensitivity keeps a pseudo-pair only if no other finite S01 start has a timestamp strictly between the historical starts; tied endpoints do not count as intervening. After applying that rule literally, the canonical sensitivity retains **428** pairs and gives **31.82% observed versus 22.00% pseudo** (+9.82 points; pseudo-draw 95th percentile 23.82%). The rule is based on no intervening timestamp, rather than consecutive row-index distance; this resolves the 427 versus 428 recount discrepancy. All leave-one-date-out differences remain positive. In `sw061b001_124`, source CSV rows 25/26 and 27/28 are adjacent opposite-role starts at 185.827/186.5992 s and 190.133/190.8496 s; the timestamp rule matters when historical pairs are screened, so consecutive row-index distance is not the definition.

## Limits and next check

Pseudo draws keep the observed candidate set fixed and sample with replacement from overlapping prehistories. They do not simulate the full onset process or provide encounter-level randomization; the same calls recur in many target and pseudo-pairs. All included recordings and the W03 cases were examined before this audit. `Whale` is a local retrospective annotation label. The analysis does not establish stable individual identity, direct sound paths, hearing, intent or a recipient response. Shared context, missed calls and annotation boundaries remain alternatives.

The result is limited to an excess over this particular recurrence control, with a reversal on one date under the literal all-view reading. The next decisive test needs continuous synchronized recordings, independently assigned sources and pre-pair recipient histories. The existing W03 [joint-change finding](../../discoveries/paired-starts.md) is unchanged.

Reproduce with the [frozen plan](../../experiments/w03-onset-grid-plan.md), [primary script](../../experiments/w03_onset_grid.py) and [independent checker](../../experiments/w03_onset_grid_check.py), using the SHA-matched S01 CSV outside the repository. Default mode includes all mapped date views; add `--canonical` for the seven-tag sensitivity.