# Fine waveform comparisons did not improve catalogue verification

[Plan](id-pulseshape-plan.md) · [Counts by date, omission and label](id-pulseshape-counts.txt)

The reference is #1538. Every other row adds three cross-clip
statistics. The 15 folds omit both the test date and one name
before fitting. Each eligible clip appears once as missing and can
recur in the known controls. The 2007 column counts each clip
once. Both channels made the same decisions.

| Features | Missing named / 190 | Known correct / 393 | Known wrong | Earlier false / 12 | Earlier correct / 132 | 2007 false / 13 |
|---|---:|---:|---:|---:|---:|---:|
| Original | 20 | 143 | 2 | 8 | 32 | 3 |
| Signed pulse shape | 18 | 139 | 3 | 2 | 33 | 4 |
| Magnitude | 17 | 136 | 2 | 2 | 29 | 5 |
| Earlier sound | 17 | 120 | 3 | 8 | 31 | 4 |

Signed shape retained 139/142 known precision and 139/393 recall.
Including the artificially missing cases gives 139/160 correct among
all issued names. The model lost three known hits on January 23
and one on February 18 relative to the reference. The deficit
persisted after dropping each date. An independent Newton solver
reproduced the four main rows. Neither the masked advantage nor
the earlier-only improvement supports adopting the change. The
earlier sound control also reduced false calls at the cost of hits.
On February 15, 2007, the waveform model wrongly named 802, 807,
808 and 809. The target allowed one. The 13 clips represent only
12 audio components and contain no returning label.

Correct waveform trials by actual ID were 4/133 for 5560, 16/105
for 5561, 81/91 for 5703 and 38/64 for 5727. Pooled success depends
heavily on two labels. This cannot establish a stable vocal signature.
Catalogue links are inferred and can depend on rhythm. Dates,
equipment, recording context and names can coincide.

## Method

Use the #1399 44.1 kHz anchors. Center 352 samples on each, demean,
apply a Hann window and normalize to unit norm. Take the maximum
signed dot product over integer shifts from −44 to 44 samples,
zero outside the segment. Check a subset by direct correlation.
Compare with cosine of the magnitude spectra at zero shift, and
with signed comparisons centered 1,102 samples earlier (nearest
even rounding). Add median, 90th percentile and maximum over
all cross-clip click pairs to #1538's absolute differences.

Train only across different dates. Balance match classes, then
ID pairs, then observations within each pair. Use weighted feature
scaling and L2 logistic regression. Average query probabilities
within gallery date then equally across dates per label. Issue
only a unique maximum of at least .80. The earlier-only replay
requires both classes in earlier training dates. No 2007 data
enter the fitted models.

## Replay

Credit Sharma et al. (S01), Paradise et al. and DSWP (S07).
Follow the [#1538 transfer instructions](https://github.com/alitsvin/whales2human/blob/e2d8d779d398d99c0bad70ee193d4b777405fda4/experiments/id-verifier-transfer.md)
for S01, S07, that checkout and pinned #1535 siblings. From the
repository root use Python 3.8.1, NumPy 1.18.4, SciPy 1.4.1 and
scikit-learn 0.22.2.post1

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -IB experiments/id_pulseshape.py ../inputs ../research-id-verifier/experiments ../research-id-outsiders/experiments/id_outsiders.py ../inputs/pulseshape.npz
python3 -IB experiments/id_pulseshape_score.py ../inputs/pulseshape.npz > ../inputs/shape.txt
cmp ../inputs/shape.txt experiments/id-pulseshape-counts.txt
```
