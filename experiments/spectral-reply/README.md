# Reproduce T-2662 · Spectral class and next-coda timing

The [result and limits](../../theories/current/spectral-reply.md) use the frozen plan in [plan.md](plan.md). The review-triggered controls are recorded separately in [review-audit.md](review-audit.md).

## Inputs

Keep both source tables outside the repository. Use the pinned [S19A retagged table](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv) and pinned [S58B `codamd.csv`](https://github.com/Project-CETI/coda-vowel-phonology/blob/be751b8761c87813754dba10ad7068a9e71367c0/codamd.csv). The separate table terms are not established in the source ledger; this repository links to the original files and does not redistribute them.

The scripts verify SHA-256 before parsing:

| Input | SHA-256 |
| --- | --- |
| S19A | `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` |
| S58B `codamd.csv` | `e3fc6b402eeafa94a168ed215255255ed3d3acbeef2d65abe54312526b42a899` |

## Run

With Python 3.11 or newer, from the repository root:

```sh
python3 -I experiments/spectral-reply/score.py /path/to/dswp-2014-2016-retagged-maor-2025.csv /path/to/codamd.csv > /tmp/spectral-score.json
python3 -I experiments/spectral-reply/check.py /path/to/dswp-2014-2016-retagged-maor-2025.csv /path/to/codamd.csv > /tmp/spectral-check.json
```

`score.py` uses `csv.DictReader`. `check.py` has a separate RFC 4180 reader and an independently written recount. They agree on 1,141 eligible triggers, 757 observed next-event outcomes (464 *a*, 293 *i*), 384 without an observed next event, 51 pairs, pair-list SHA-256 `8490058e5bbeeac0fb5e420259feda35561235d1c45d8a0d770ffb3227caf940`, all seven date means, the exact sign-flip result, intervals, and review-audit counts. They print aggregate counts only.

## Frozen result summary

The primary estimate is −0.13536 log10 (geometric latency ratio 0.7322); exact two-sided date sign-flip *p* = 0.078125. Exhaustive cluster-bootstrap intervals are [−0.25413, −0.02980] at 95% and [−0.23482, −0.04331] at 90%. The result is inconclusive: the plan's four interval/effect/direction/leave-one-date-out checks pass, but the exact test is not decisive and the plan omitted an alpha threshold.

The corrected date parser merges Hebrew and English month spellings before matching. An earlier calculation used raw date strings and allowed cross-date pairs; that calculation is superseded and is not evidence.
