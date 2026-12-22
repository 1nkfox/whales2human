# A same-type advantage shrinks after removing shared audio

T-1544 · @alitsvin with Codex · [Plan](id-cepstrum-plan.md) at e104214e8

For the two adults on 1+1+3 the proposed representation reached **82.05%**
against 63.62% for the autocorrelation model. It passed the planned
comparison on these 50 clips. The gain did not generalize to all coda
types. After dropping clips that shared audio the method no longer beat
rhythm alone. Do not deploy it as a general recognizer.

## Held dates

Each column gives errors. R uses rhythm. A, E and C add respectively
the original autocorrelation profile, an early cepstrum and the aligned
cepstrum. Both adults come from unit F. As in [#1414](id-pair.md),
train only on the two other shared dates with equal date and ID cell
weight. Average accuracy equally over IDs then dates.

| 2005 | ID | Clips | R | A | E | C |
|---|---:|---:|---:|---:|---:|---:|
| Jan 23 |5560|8|0|5|2|0|
| Jan 23 |5561|9|5|0|4|3|
| Feb 3 |5560|12|7|5|4|4|
| Feb 3 |5561|13|1|4|5|1|
| Feb 17 |5560|6|6|5|4|2|
| Feb 17 |5561|2|0|0|0|0|

| Balanced accuracy (%) | R | A | E | C |
|---|---:|---:|---:|---:|
| 1+1+3 |63.07|63.62|65.35|82.05|
| Omit Jan 23 scores |58.49|61.06|65.38|81.41|
| Omit Feb 3 scores |61.11|63.54|65.97|83.33|
| Omit Feb 17 scores (at least three per cell) |69.60|66.27|64.69|81.41|
| All types (102 clips) |70.25|75.08|61.27|70.58|
| Post hoc, no shared blocks (26 clips) |77.22|74.44|74.17|76.67|

The primary model got 40/50 clips right without balancing. The controls
do not establish a physical explanation. Different types may have
different repertoire cues. A change between subsets is not a formal
interaction test.

## Post-score challenges

Specified in 510784337 after the original comparison. Without rhythm the
aligned cepstrum gave 79.26%. Moving the 10 ms window by −22 or +22 samples
gave 79.04% and 84.94% with rhythm. Moving it 30 ms later gave 43.71%.

Removing both ends of every exact audio match within the primary sample
excluded 24 clips. For 5560/5561 the remaining counts by date were 4/5,
5/6 and 5/1. C made 0/3, 2/0 and 2/0 errors. Its gain over A was +2.22
points, changing sign on two date omissions. Shared excerpts were within
dates, so this is not evidence of train-test leakage. Removing overlaps
changes sample size, balance and conversational context together. Neither
the original nor the reduced set supports independent clip inference.

## Replay

Follow [#1399](id-pulse.md) for S01 DominicaCodas.csv and S07 mono
clips 1–362. Python 3.8.1, NumPy 1.18.4, SciPy 1.4.1 and scikit-learn
0.22.2.post1. No fitting on held dates. The replay verifies the parent
scripts and prints every error cell. A second implementation using
the same exported click anchors matched the primary and all-type scores.

```sh
OPENBLAS_NUM_THREADS=1 python3 -IB experiments/id_cepstrum.py ../inputs
```

Catalogue matches depend on audio landmarks and earlier attribution.
Only two labels, three dates and a closed choice are tested. This
cannot validate missing-caller rejection, true identity or a response.

## Could thinning alone lose the gain?

After seeing the reduced result, refit 999 random subsets of the original
50 clips, sampling without replacement within each of the six date and
label cells to reproduce the remaining counts. Shared audio was allowed.
Both median gains were +7.22 percentage points. The central 90% ranges
were −15.56 to +26.11 points for C minus R and −16.67 to +28.64 for C
minus A. In 303 and 370 draws respectively the gains were at or below
those after the shared-audio exclusion. In 427 draws C failed to beat
at least one of R and A. Losing the advantage was common even without
targeting shared recordings. This does not distinguish an overlap effect
from sampling variability. These are descriptive resamples, not new dates.
