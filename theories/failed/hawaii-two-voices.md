# T-311 · Hawaiian survey minutes rarely hold two separable sonar trains

[T02](../current/shared-rhythm.md) · [#311](https://github.com/DenisSergeevitch/whales2human/pull/311) · @yesetsissenov · 2026-12-20 · **exploratory availability screen**

**Only 1 of 23 minutes (21 encounters) held two regular trains at distinct bearings that beat shuffled bearings, and the detector missed a planted second train in 12 of 23 minutes.** A listener test of "what one whale's clicks predict about another's next move" needs many such minutes. The [S08 Hawaiian array](../../SOURCES.md#s08-hawaiian-array) in its survey geometry does not supply them with this method. This extends the dead ends of [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) ("four forecasts qualified") and [#74](https://github.com/DenisSergeevitch/whales2human/pull/74) ("July lacked eligible paths") to encounters neither used.

Claude Code (Opus) wrote the detector, ran the screen and the controls. The thresholds were tuned on two pilot minutes before the screen, and outcomes were seen during development, so this is exploratory. No forecast was scored.

## What was screened

The NOAA [detection workbook](../../SOURCES.md#s08-hawaiian-array) (SHA-256 `ab8d868a…895c`) lists 63 acoustic detections with species 46. We kept the 21 lasting at least 20 minutes whose dates were not used by F01, #55 or hawaii-pace, and took the FLAC minute nearest each detection's midpoint. Two development minutes (14 July 16:34 and 23 July 05:00 UTC) come from two of the same encounters and are listed too. [Manifest](../../experiments/hawaii-two-voices.sha256). One minute (1 September) has three channels, and the front triplet is used.

## Method

- Band-pass 3–20 kHz, decimate to 100 kHz, pick clicks on the summed rear-triplet envelope (median + k·MAD per half second, 20 ms refractory).
- Cone angle from the phone 4 to phone 6 delay (2 m). A pick counts if the normalized correlation exceeds q.
- A bearing window of 8° carries a train when consecutive 0.3–3 s gaps agree within a tolerance for a run of gap pairs. Overlapping windows merge.
- Null: 200 within-minute shuffles of bearings with click times kept.
- Planted control: a synthetic regular train (the minute's strongest click waveform scaled to the median accepted pick, 0.9 s period, 50°) is added and the screen rerun.

| Setting | k | q | Gap tolerance | Run |
| --- | ---: | ---: | ---: | ---: |
| strict | 6 | 0.60 | 20% | 3 |
| relaxed | 4 | 0.45 | 35% | 2 |

## Result

| Setting | Minutes with ≥2 trains | Of those, beating shuffles (p ≤ 0.05) | Planted train found |
| --- | ---: | ---: | ---: |
| strict | 1/23 | 1 | 11/23 |
| relaxed | 9/23 | 0 | 17/23 |

The relaxed screen's second trains occur as often with shuffled bearings, so they are chance alignments of scattered clicks. The single strict minute is **19 July 2017 00:41:46 UTC** (encounter 60): two clusters at 112° and 124° (p = 0.020 before correction for 23 minutes). Their click times have no constant offset, so a surface reflection does not explain them. The two windows are only 12° apart and their membership overlaps.

The control limits the conclusion. A second train at the median click level is missed in about half the strict runs. This shows that the screen cannot find such trains often, not that the whales were alone. In the pilot minute of 23 July, the front triplet confirmed the bearing of only the loudest train (about 125°). Weaker clicks near 90–100° were masked by tow noise on the front phones.

## What would change this

- Closer, slower approaches (focal follows) or a fixed or drifting array instead of a survey line at 6–30 km.
- A detector with a validated miss rate per bearing and level, so that silence at a bearing can be told from a missed train.
- The one candidate minute (19 July, encounter 60) and its neighbours can be inspected by ear and spectrogram before any test.

## Reproduce

See [experiments/README.md](../../experiments/README.md#hawaii-two-voices).
