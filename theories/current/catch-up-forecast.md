# T-949 · Does the catch-up shape forecast the wearer's next start on held-out dates?

@lemonleks with omp (Claude Opus 5.5) · [#949](https://github.com/DenisSergeevitch/whales2human/pull/949) · 21 December 2026 · Parent: [T-929](https://github.com/DenisSergeevitch/whales2human/pull/929) · [Plan, frozen before scoring](../../experiments/catch-up-forecast-plan.md) · [Counts before scoring](../../experiments/catch-up-forecast-checks.md) · [Replay](../../experiments/README.md#catch-up-forecast)

**Only weakly. The frozen verdict is "weak or mixed".** T-929 found that after another whale's coda ends, the tag wearer holds back for about 2 s and then starts more often 2–4 s later than its own cycle predicts. Fitted on 15 dates and scored on the 16th, that time course improves forecasts of the wearer's next start by **+0.0030 nats per start**. That is on top of the wearer's own cycle, the other voices' activity, running codas and onsets. The gain is positive on 10 of 14 scored dates and +0.0083 without the dominant date. Its date bootstrap runs from −0.0057 to +0.0145, though. When each start is compared only with silences from its own activity cluster, the gain is −0.0007. So the shape found on all dates at once does not yet give a forecast that holds date by date and locally. Fitted on the 2014–2016 tags alone, it gains +0.0100 nats per start on the 2018 tags, but those were already seen in T-929.

## The test

- **Data.** T-929's cohorts: 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) tags (1,002 silences, 959 starts, 14 dates) and 2018 [S04](../../SOURCES.md#s04-may-recordings) tags (244, 234, 2 dates). Covariates come from T-929's code, imported unchanged.
- **Models.** All use T-465's model, with one free baseline per tag over time since the wearer's own last coda.
  - **Base:** the other voices' activity, the wearer's own recent calling, a coda running, a coda begun in the last second.
  - **Window:** the base plus T-465's cue (another coda ended in the last 2 s).
  - **Bands:** the base plus T-929's four bands of time since the latest other end.
- **Score.** Leave one date out. Each model is fitted on 15 dates, and each held-out start is scored by its log partial likelihood among the silences at risk at the same own elapsed time. The gain is the mean difference per start, over all 1,193 starts. Dates with fewer than 10 starts count in the pooled gain but are not scored by date (T-465's rule).
- **Local comparison.** The same, with each risk set restricted to silences of the same tag and 30 s activity cluster (T-465's same-cluster risk sets).
- **Uncertainty.** A date bootstrap of the pooled gain (2,000 resamples, seed 929).

## Results

| Gain, nats per start | Pooled | Date bootstrap 95% | Scored dates positive | Without 2015-03-02 | Same-cluster risk sets |
| --- | ---: | --- | ---: | ---: | ---: |
| **Bands over base (primary)** | **+0.003028** | −0.005726 to +0.014477 | 10 of 14 | +0.008265 | **−0.000742** |
| Bands over window (secondary) | +0.001424 | −0.004903 to +0.009954 | 8 of 14 | +0.004565 | −0.000869 |
| Window over base (T-465's cue) | +0.001604 | −0.002961 to +0.007296 | 7 of 14 | +0.003700 | +0.000127 |

- **Frozen verdicts:**
  - primary **weak or mixed**: the pooled gain is positive but the bootstrap lower bound is below 0, and the same-cluster gain is negative;
  - secondary **weak or mixed**.
- **By cohort** (bands over base, tag risk sets): 2014–2016 starts +0.0023, 2018 starts +0.0059.
- **Transfer** (reported):

  | Fitted on → scored on | Bands over base | Bands over window |
  | --- | ---: | ---: |
  | 2014–2016 → 2018 | +0.0100 | +0.0039 |
  | 2018 → 2014–2016 | +0.0019 | +0.0011 |

- **Where it fails.** The dominant date, 2 March 2015 (378 starts, all from sw061b), is forecast worse by the bands fitted on the other dates: −0.0083 per start, and −0.0190 with same-cluster risk sets. Three more scored dates have negative gains (2014-04-16, 2014-04-24 and 2015-04-01). With same-cluster risk sets, 2018-05-23 turns negative too. The largest positive gains are on 2015-04-07 (+0.054, 13 starts), 2015-03-31 (+0.032) and 2015-03-26 (+0.023).

## Checks

- **Before outcomes.** The plan was pushed at 16:17:54 UTC on 21 December. The scorer, self-tests and outcome-free counts were pushed at 16:20:40 ([c3a50f8](https://github.com/lemonleks/whales2human/commit/c3a50f87)), before any held-out score was computed. Nothing changed after scoring.
- **Self-tests.** On T-929's synthetic worlds, the bands gain +0.430 nats per start where the wearer postpones its starts, and −0.003 where it ignores the others.
- **Independent recount.** A separate agent wrote [`catch_up_forecast_check.py`](../../experiments/catch_up_forecast_check.py) from the plan, reusing T-929's blind recount. All 90 shared values agree to six decimals: pooled and per-date gains, three comparisons, two kinds of risk set. So do the bootstrap intervals, the transfer gains and both verdicts.

## What this means for T-929

T-929's shape is an association across the pooled dates: dip, then excess, with withheld starts returning. As a forecast of a date the model has not seen, it adds at most a few thousandths of a nat per start, less than the scatter between dates. Within an activity cluster it adds nothing.

That is not because the shape is only a difference between clusters. Written after this result, [T-929's post hoc refit](https://github.com/DenisSergeevitch/whales2human/pull/929) uses same-cluster risk sets on all dates. It keeps the shape: 0.73 at 0.25–2 s and 1.18 at 2–4 s, catch-up fraction 0.88 (date jackknife 0.10 to 1.65). So the shape is present within clusters but small and variable between dates. It does not forecast one date from the others, especially where each start has few or no silences to be compared with (73 have none).

## Limits

- **Same recordings.** These are T-929's dates, and the band edges follow T-138's summary of overlapping recordings. Holding a date out checks forecasting within this collection. It is not an independent encounter.
- **Small units.** 16 dates; one of them holds a third of the starts.
- **What a gain would mean.** Even a robust gain would show only that the timing of other codas places the wearer's next start better. It would not show that the wearer heard or replied.

## Next test

Freeze the T-929 bands and this forecast score for new tag recordings. Make the same-cluster comparison co-primary, since T-465's window and T-929's bands both lose their gain under it on these tags.
