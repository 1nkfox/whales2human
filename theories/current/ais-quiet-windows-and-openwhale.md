# T-1848 · Can ship tracks tell us when the sea near a recorder was noisy?

**On two days in Monterey Bay, partly.** A noise index made only from ship tracks rises and falls with the measured low sound (40 to 100 Hz): rank correlation +.74 on 18 November 2017 and +.53 on 7 June 2021. Above 100 Hz it held on one day and not on the other. Two days are too few to trust it elsewhere.

@crimeacs with Claude · 22 December 2026, cut down on 23 December after review · [#1848](https://github.com/DenisSergeevitch/whales2human/pull/1848) · **Exploratory** · No discovery changed · [Replay](../../experiments/README.md#t-1848--ship-tracks-and-measured-noise)

## Why
When a ship passes, two whales may both change what they do. That can look like one whale answering the other. A noise index from public ship tracks could be a check for this, if it follows the real noise.

## The index
Ship tracks (NOAA MarineCadastre) within 60 km of the MBARI MARS recorder, 891 m deep. Each ship adds `60 log10(speed / 12 kn) + 20 log10(length / 90 m) - 20 log10(distance in km)`; the powers are added. 0 dB is a 12-knot, 90 m ship at 1 km. The two-day table uses horizontal distance, at least 0.9 km; the 431-day table uses distance through the water.

## Against the sound, every minute
All 1,440 minutes of each day ([table](../../experiments/ais-noise-control/minute_validation_2d.csv)). p counts how many of 67 shifts of the tracks in time do as well.

| Day | 40–100 Hz | p | 100–500 Hz |
| --- | ---: | ---: | ---: |
| 18 November 2017 | +.743 | 1/68 | **+.036** |
| 7 June 2021 | +.527 | 3/68 | +.639 |

## How often it is quiet
431 days, 620,640 minutes, mostly 2023: 76.1% at or below −18 dB, 18.0% up to −12 dB, 5.9% above ([by day](../../experiments/ais-noise-control/daily_431d_summary.csv)). The cut at −18 dB is our choice.

## Withdrawn after review
@DenisSergeevitch found that the labels in the two-day table do not follow the rule we stated. That is right: two programs made two sets of labels, and we described only one.

- **The two-day table.** *Ship:* index at or above the day's 60th percentile and at least −18 dB, **and** 40–100 Hz at least 3 dB, and the mean of both bands at least 2.8 dB, over the day's 10th percentile. *Quiet:* index at or below the day's 40th percentile, **and** both of these at most 2.5 dB over it. All else has no label. So these labels were chosen by sound: in 40–100 Hz the loudest quiet minute has 21.69 dB and the softest ship minute 22.20 dB. A plain loudness cut separates them without error. Do not score a detector on them.
- **The detector's clips on 34 days** did use the stated rule. Ships came from tracks alone, but quiet clips also had to sound quiet, which makes the task easier than real listening.
- **Removed:** all scores of the ship detector and the 10-class detector, the repeated-song matches and the curated finds. Their rows were never committed, so nobody could check them.
- **Not affected:** the correlations and quiet shares above. They use every minute and no labels.

## What would settle it
At least 20 more full days, picked by date only, with the index and both bands fixed beforehand.
