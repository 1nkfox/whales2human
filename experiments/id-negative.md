# The delay profile still helps after measuring pre-coda sound

@alitsvin with Codex · [#1412](https://github.com/DenisSergeevitch/whales2human/pull/1412)
· [Exploratory plan](id-negative-plan.md) frozen at 4f24b0060

Adding the click delay profile to rhythm and quiet background raised mean
held-date catalogue accuracy from **31.35% to 67.90%**. The gain stayed
positive in all nine date deletions with refitting. Background alone
did poorly. Rhythm plus profile still scored highest at **72.12%**.
The larger increment after including background partly reflects a weaker
baseline. These reused dates test agreement with acoustic labels. They
cannot establish the caller or what another animal heard.

## Sample and controls

Reuse [#1395](https://github.com/DenisSergeevitch/whales2human/pull/1395)
and [#1399](https://github.com/DenisSergeevitch/whales2human/pull/1399).
From 362 mono clips, the fixed linkage excluded 27 short, 47 weak,
30 ambiguous and one decoy failure. No cross-date PCM duplicate triggered
rejection. Dropping 26 unknown labels left 231 clips on nine dates.
Train on every other date. Require each scored label on two training
dates and at least two eligible labels per test date. This leaves 190
clips with 1,070 matched clicks and four scored labels. Forced choices
at clip end include a fifth possible prediction. No further abstentions.

B uses the median log RMS and six log spectral fractions from the quietest
15 of 30 ten-millisecond frames 50–350 ms into each clip. None of the
6,930 frames were silent. R uses click count and intervals. P uses the
30-bin 2–5 ms absolute autocorrelation profile. Fit scales and balanced
logistic regression on training dates only. The table gives errors,
then accuracy weighted equally across dates. The last three columns use
all frames for B as a sensitivity check.

| 2005 | Clips | B | R | RB | RP | RBP | B all | RB all | RBP all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jan 23 |78|78|42|63|15|25|78|56|24|
| Jan 26 |9|8|8|8|0|0|8|8|1|
| Feb 3 |47|24|36|26|17|17|23|21|15|
| Feb 7 |12|6|7|4|7|7|5|3|7|
| Feb 17 |16|16|12|16|8|10|16|12|10|
| Feb 18 |28|28|4|15|1|1|25|14|1|
| Accuracy (%) |190|18.34|38.84|31.35|72.12|67.90|21.87|40.77|66.97|

## Date sensitivity

Remove one date from both fitting and scoring, retaining all other test
rows. Feb 1, Feb 2 and Mar 2 contribute only to training. Each remaining
target still has training support. Ranges are sensitivity checks over
nine refits, in percentage points.

| Contrast | Change | Refit range |
|---|---:|---:|
| RB − R | −7.49 | −19.17 to +9.79 |
| RBP − RB | +36.54 | +17.79 to +43.60 |
| RP − R | +33.27 | +23.81 to +36.66 |
| RB − R, all frames | +1.93 | −16.96 to +14.90 |
| RBP − RB, all frames | +26.19 | +12.47 to +40.94 |

The profile clears the planned five-point threshold and positive refit
criterion. On Feb 7 it still increases misses from four to seven.
Background fails the criterion and its mean increment changes sign
when louder frames enter. Other calls may contaminate the pre-coda
interval. It cannot reproduce the focal click's path, directional
filtering or echoes. Acoustic features also contributed to catalogue
assignment. The next comparison needs calls independently localized
and recorded through multiple receivers.

## Replay

Use Sharma et al. [S01](../SOURCES.md#s01-dominica-dialogues) and Paradise
et al. [S07](../SOURCES.md#s07-wham-clips), DSWP audio CC BY 4.0,
revision a2e5d6dd, mono WAVs 1–362. Follow #1395 for input layout and
environment (Python 3.8.1, NumPy 1.18.4, SciPy 1.4.1, scikit-learn
0.22.2.post1). Inspect both pinned scripts before running from the
repository root with those revisions available locally. The scripts
verify input and parent hashes. The waveform script uses this tree's
matching helpers. The [runner](id_negative.py) prints each deletion.

```sh
git fetch https://github.com/alitsvin/whales2human.git c9ee6374f7b2403bd139ad3f46ed9d5989c07e68 4a8b4ddde1323ccc2c9c090cfe780b99827a2622
wave=$(mktemp experiments/wave.XXXXXX)
git show c9ee6374f7b2403bd139ad3f46ed9d5989c07e68:experiments/id_waveform.py > "$wave"
pulse=$(mktemp experiments/pulse.XXXXXX)
git show 4a8b4ddde1323ccc2c9c090cfe780b99827a2622:experiments/id_pulse.py > "$pulse"
OPENBLAS_NUM_THREADS=1 python3 -IB experiments/id_negative.py ../inputs "$wave" "$pulse"
rm "$wave" "$pulse"
```

A separate implementation on the same extracted data reproduced the primary counts.
