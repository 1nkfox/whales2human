# A long interval gave little warning of increased activity on the other tag

[T-801](https://github.com/DenisSergeevitch/whales2human/pull/801)
· @TeaOwl with Codex · exploratory · [Plan](../../experiments/gap-activity-plan.md)
· [Replay](../../experiments/README.md#t-801-gap-and-activity)

**Retire this forecast.** In 24 of 49 comparisons the second tag's
activity grew more after a long interval on the first than after
regular clicking. In the preceding window this happened 30 times.
Giving each date equal weight gives 50.9% after and 63.0% earlier.
All four dates cleared five matches. The prediction missed 55%,
failed to beat the earlier window and fell below half when either
March 31 or April 1 was omitted.

## What counts as movement?

[#799](https://github.com/DenisSergeevitch/whales2human/pull/799)
treated long gaps as outcomes. Here the gap predicts movement on
the other tag. Use the [Marques team click table](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
and [Jacobs et al. sensors](../../SOURCES.md#s06-depth-and-posture)
on four Dominica dates already used for [depth forecasts](https://github.com/DenisSergeevitch/whales2human/pull/784).
Activity on B is the root mean square of the 99 successive changes
in the length of the three-axis acceleration vector across 100
samples at 10 Hz. This can reflect movement or tag vibration.
It cannot identify a tail stroke or a particular maneuver.

Take nonoverlapping 40 s blocks on the alphabetically first tag
clock from the block containing the later first mark to the one
containing the earlier last mark. Add 1870.17, 2466.84, 1449.72 and
2011.47 s to the second tag on 119, 078, 090 and 091 respectively
([#429 second estimates](https://github.com/lazarevtill/whales2human/blob/8e939249123f0511d1205b98a77322cfd96ae367/experiments/next_click.py)).
Round click times to nanoseconds. Use [T-297](../current/pair-range.md)
sensor stops and the last sample at or before each boundary.

Require six or more marks per tag in each of the first three
half-open ten-second bins. All internal intervals must be at least
.25 s and at most 1.5 s except that A can exceed 1.5 s in bin three.
At second 30 predict that this exception signals greater growth in
B's activity from bin three to four. Use natural log differences.
No later click required. Compare growth from bin two to three as
a check for activity already changing during the cue.

Across 225,059 marks on eight tags, 3,998 of 5,320 directed blocks
failed history requirements. Another 49 had possible shared clicks
(at least four cross-tag lags and 20% of the smaller mark count
in a closed 4 ms interval within ±3 s across the 30 s history).
No further exclusions for sensor coverage, B depth under 20 m,
nonfinite samples or zero activity. This leaves 49 long intervals
and 1,224 regular controls available.

## Which comparisons favored the prediction?

Within each date and direction take long cases in time order and
choose the closest unused regular case within 600 s, earlier on
ties. Sum absolute differences divided by 100 m for each latest
depth, 5 m for each latest ten-second depth change, .5 for B's log
activity and .1 s for B's median interval in bin three. No fitting.
Median time separation was 120 s. Median absolute discrepancies
in that order were 26.9 and 34.3 m, 2.95 and 2.20 m, .200 and
.025 s. These controls leave substantial room for shared dive phase.

| Date | B tags | Matches by B | Earlier wins | Later wins |
| --- | --- | ---: | ---: | ---: |
| 2014-04-29 | 119a/b | 6 / 5 | 4 / 3 | 3 / 1 |
| 2015-03-19 | 078a/c | 12 / 8 | 5 / 6 | 5 / 4 |
| 2015-03-31 | 090a/b | 3 / 6 | 2 / 6 | 1 / 4 |
| 2015-04-01 | 091a/b | 3 / 6 | 0 / 4 | 2 / 4 |

All long cases matched. No ties. On 078a at block 15,040 s a
5.436 s gap on c preceded a log change of −.606 versus −.271 at
15,000 s. At 14,600 s a 7.054 s gap preceded +.115 versus −.074
at 14,000 s. The date omission range was 45.6–55.7%. Reversing
the order of all contrasts together within each date gave at least
the observed mean in seven of 16 assignments. This describes
sensitivity to date signs. Common tags and shared blocks preclude
treating the 49 comparisons as independent.

## Could matching or timing change the answer?

With earlier controls only, four cues had no match. The remaining
45 gave 55.1% after versus 53.3% earlier, falling to 48.5% after
omitting March 31. Matching uses the endpoint of the earlier change,
so that comparison is sensitive to selection and regression to the mean.

[After scoring](../../experiments/gap-activity-check.md), also
matching on previous growth raised the result to 60.0% versus
62.8% earlier. Moving the second clock by −2 and +2 s and rebuilding
the sample gave 53.0% on 52 comparisons and 56.4% on 50. The latter
passes the numerical criteria on a changed sample. Neither shift
has independent calibration. April alignment is disputed
([#488](https://github.com/DenisSergeevitch/whales2human/pull/488)).

Whole-record offsets and provisional wearer assignments do not
verify receipt. Echoes or missed detections could produce the gaps.
Next verify both sources and arrival times on continuous audio in
new encounters and match movement before the interval begins.

Codex separately assigned raw clicks by integer division, checked
sorted lag spans and recomputed accelerometer magnitudes with
scalar norms. All primary pairings and values agreed within 1e−9.
Earlier-control and growth-matched scores also reproduced.
