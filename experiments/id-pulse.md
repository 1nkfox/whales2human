# Delay profiles predict catalogue labels on reused dates

@alitsvin with Codex · exploratory · [Plan](id-pulse-plan.md) at 17f542e48

Adding a within-click delay profile to timing raised mean held-date
accuracy from 38.84% to 72.12%. The strongest delay alone with timing
gave 55.58%. Moving the profile window 30 ms earlier gave 35.29%.
These are forced choices at clip end. Acoustic variables including
pulse spacing contributed to the catalogue assignment itself. This
does not establish who emitted a click or which whale heard it.

## Denominator and errors

Reuse [T-1395](https://github.com/alitsvin/whales2human/blob/c9ee6374f7b2403bd139ad3f46ed9d5989c07e68/experiments/id-waveform.md)
unchanged. Of 362 mono clips, 257 matched catalogue rows after excluding
27 short, 47 weak, 30 ambiguous and one decoy failure. No exact cross-date
audio duplicates triggered rejection. Dropping 26 unknown labels left 231
clips on nine dates. Train on all other dates. Score IDs represented on
at least two other dates, requiring two such IDs on the held date.
This leaves 190 clips with 1,070 matched clicks. There are four scored
IDs and a fifth possible prediction (5130). Shared audio stays together.
These dates were held out for classifier fitting only. Previous detector
tuning and analysis used some of the same clips.

Each model includes click count and inter-click intervals. Cells after
the clip counts are **errors**, except the last column which counts
clips where odd and even matched clicks yield peak delays within 0.10 ms.

| Date in 2005 | Clips | Timing | One delay | Earlier window | Profile | Agreement |
|---|---:|---:|---:|---:|---:|---:|
| Jan 23 |78|42|27|36|15|63|
| Jan 26 |9|8|8|8|0|8|
| Feb 3 |47|36|30|32|17|39|
| Feb 7 |12|7|2|7|7|11|
| Feb 17 |16|12|10|14|8|12|
| Feb 18 |28|4|0|11|1|22|
| Total |190|109|77|103|48|155|

The primary score weights dates equally. Removing one date score
leaves +22.15 to +39.93 percentage points over timing. None of 199
within-date shuffles matched +33.27 points (95th percentile +7.25).
Shuffles can disrupt timing associations and shared audio. The earlier
window may contain other clicks and cannot exclude channel effects
specific to the focal click. Agreement on a delay alone cannot separate
reflections and overlapping callers, as in [T-615](../theories/failed/raw-ipi.md).

## Post-score checks

After seeing the primary gain we recorded additional checks at e62b42b90.
Removing each of nine dates from training and scoring and refitting
left +23.81 to +36.66 points on the remaining original test rows.
Every test label retained training examples. Weighting IDs equally
inside each date gave 38.91% versus 80.24%.

| IDN | Timing hits | Profile hits | Clips |
|---|---:|---:|---:|
|5560|6|41|66|
|5561|29|23|45|
|5703|46|48|49|
|5727|0|30|30|

Two IDs account for 65 additional hits while 5561 loses six. On Feb 7
the profile ties timing and misses five more than the single delay.
Another Codex agent independently implemented the matching of peaks
to predictions, binning, standardization and scoring on the same frozen
detections. All six hit counts and 155 agreements reproduced.
The next test needs independently localized calls on different receivers
with animals missing from the training catalogue and an abstention rule.

## Replay

Follow the linked T-1395 setup for Sharma et al. [S01](../SOURCES.md#s01-dominica-dialogues)
and Paradise et al. [S07](../SOURCES.md#s07-wham-clips), DSWP audio
CC BY 4.0, revision a2e5d6dd, mono WAVs 1–362. Use the same Python 3.8.1
environment with NumPy 1.18.4, SciPy 1.4.1 and scikit-learn 0.22.2.post1.
From this checkout, inspect the pinned T-1395 script before running.
It uses this tree's identical s07-join-audit helpers. Keep output local.

```sh
git fetch https://github.com/alitsvin/whales2human.git c9ee6374f7b2403bd139ad3f46ed9d5989c07e68
runner=$(mktemp experiments/replay1395.XXXXXX)
git show c9ee6374f7b2403bd139ad3f46ed9d5989c07e68:experiments/id_waveform.py > "$runner"
OPENBLAS_NUM_THREADS=1 python3 -IB experiments/id_pulse.py ../inputs "$runner"
```
