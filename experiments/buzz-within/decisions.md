# T-547 · Decision record

- [Plan](https://github.com/Waland2/whales2human/commit/2f43266ce77bdea6755e3129bac186da3a7b8049)
  followed by [draft #547](https://github.com/DenisSergeevitch/whales2human/pull/547).
  For the exact audit reuse the merged T-368 reader and forward eligibility.
  In each cell rotate by a uniform offset including zero, restarting the
  generator for each group. Count ties. Apply the half criterion to the
  original denominator. Use one run per B and start index, even across
  several A tags.
- Before development, fix the absolute depth gap as the difference between
  B's current and A's cue-start depth in magnitude. Include A's completed
  cue-minute strokes in context. Weight training centering and scaling as
  in the likelihood. Leave one whole group out for development scores.
  Fit the older control separately at a 90 s guard and compare gains on
  common keys. A synthetic test recovered zero within-run products for
  two constant runs with a perfect pooled association. Replacing later
  sensor values left the selected example's features unchanged.

## Development and freeze

[Implementation](https://github.com/Waland2/whales2human/commit/09108b7371f5012dce9b5e5dfe68c2687c94350b)
on S148M. Each test group excluded from its own fits. Loss is in nats.
The 199 forecasts share 1,607 B minutes, weighted once each for loss.

| Group | Pairs for audit | Total / within contribution (points) | Forecasts | B alone | Context | With cue |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 199 | 4467 | +1.143 / +1.191 | 2875 | .381827 | .390707 | .389311 |
| 182 | 559 | −.745 / +.411 | 408 | .492541 | .488887 | .485207 |
| 186 | 536 | −.601 / +1.499 | 425 | .411920 | .409351 | .408876 |

The update beat context on all three but lost to B alone on 199.
The older cue gave the greater gain on common rows on 186. Keep the
rule, comparisons, thresholds and script unchanged for 2019. Two
interpretation checks before opening S160W, with no added pass criteria:

1. Compare the surviving fraction with the fraction of the denominator
   retained. Subdivision can remove usable variation even at a constant
   risk difference.
2. Check the slope of the saving at zero update on 241 and over the
   four groups equally. A nonpositive slope would rule out any positive
   multiple of the same update under log loss. A positive slope would
   leave smaller adjustments possible.
