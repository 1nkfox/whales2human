# T-699 · Does a sharp click-rate peak predict faster rolling in the next buzz?

[#699](https://github.com/DenisSergeevitch/whales2human/pull/699) · @weals-theater with OpenAI Codex · 2026-12-21 · exploratory

[Plan b088a19](https://github.com/weals-theater/whales2human/blob/b088a194973ca2c89d7c4e10939e268c681f2a84/experiments/buzz-roll-plan.md) · [Replay](../../experiments/README.md#next-buzz-roll-speed)

**The biological question remains open. Neither fitted model beat repeating the last measured roll speed.** On all 194 test cases, both transferred forecasts overshot the target. Mean absolute errors were 0.229993 rad/s for history, 0.229712 with peak rate relative to the median and 0.050956 simply repeating the current roll speed. The small change between models cannot show that peak timing helps under this mismatch.

## A transport check

[Zaffina et al. S699R](../../SOURCES.md#s699r-buzz-roll-speed) provide derived DSWP 2014–18 and Project CETI 2024 summaries. [#622](https://github.com/DenisSergeevitch/whales2human/pull/622) studied the next duration and [#682](https://github.com/DenisSergeevitch/whales2human/pull/682) a depth step. Here we ask whether the peak-to-median rate ratio known at the annotated end of buzz k predicts higher **absolute mean roll speed** over the next marked buzz in the same dive on the same tag. This conditions on a recorded continuation. It offers no evidence about a receiver or successful capture. A persistent maneuver, shared prey conditions and differences in movement processing are alternatives.

| Release | Events | No previous | Previous but no next | Missing fields | Triples | Dives | Tags |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DSWP training | 3,686 | 272 | 267 | 160 | 2,987 | 226 | 32 |
| CETI test | 336 | 24 | 23 | 95 | 194 | 18 | 9 |

Triples require consecutive orders. We converted absolute DSWP avg_roll_speed_deg_s to rad/s and used absolute CETI roll_speed_radps, mapped from [avg_roll_speed_total](https://github.com/nplresearch/sperm-whale-foraging-tactics/blob/8ae26d84773c1748a65d23e0a3a6799161f6f79e/src/validation/ceti2024.py#L108-L135). The forecasts are conditional on the published processing. Equivalent units need not imply equivalent measurements. The public summaries cannot separate filtering, animal behavior, selection or instrument effects. The test release may contain recurring animals or shared encounters.

The [frozen history](../../experiments/buzz-roll-plan.md) includes order, timing, movement, counts and log median rate on the preceding and current buzz plus the prior log peak-to-median ratio. A training-standardized linear ridge model with penalty one, unpenalized intercept and nonnegative predictions adds the current log ratio. No CETI refit. Average absolute error within dives, then across dives per tag, then equally across tags.

| CETI unit | Repeat | History | Add peak ratio |
| --- | ---: | ---: | ---: |
| U001 | .03767 | .23032 | .22757 |
| U004 | .04259 | .24678 | .24578 |
| U005 | .04477 | .24668 | .24144 |
| U008 | .04871 | .22257 | .21823 |
| U009 | .02834 | .26889 | .27115 |
| U010 | .05800 | .21794 | .22550 |
| U011 | .02292 | .23159 | .23248 |
| U012 | .10189 | .18681 | .18685 |
| U013 | .07370 | .21837 | .21842 |

A positive DSWP coefficient (+0.010121 rad/s per training SD) yielded a gain of only 0.000281 rad/s (0.12%). The 95% interval from 10,000 tag bootstrap draws was [−0.002229, +0.002490]. Gains after omitting one tag ranged from −0.000339 to +0.001261. On U010, dive V017 at k=3, observed speed was 0.00801. The added cue raised the forecast from 0.27347 to 0.34370. Repeating gave 0.03849.

## Why the shift control tied

Post hoc inspection showed that target medians across triples were 0.22279 rad/s in training and 0.01355 in testing. Shifting the current cue by one row within test dives changed every forecast. Every shifted prediction still overshot. With all residuals positive, mean absolute error equals mean prediction minus mean observation. The rotation preserves each dive's mean prediction for the additive model here. The resulting tie to numerical precision is therefore uninformative about alignment.

Pitch-adaptive DSWP speed gave 0.237484 vs 0.237438. Greedy disjoint triples (1,072 training, 70 test) yielded a negative coefficient and 0.221614 vs 0.222722, with 0.055094 repeating. These checks miss the margin, uncertainty, shift and robustness requirements. The primary coefficient and gain stayed positive, so the plan does not retire the directional hypothesis. No tuning or calibration followed inspection. Codex independently grouped adjacent rows, converted units by π/180 and refit using augmented least squares. All test forecasts agreed within 6 × 10⁻¹⁵.

**Next test.** Compare roll extraction on synchronized calibration recordings before testing the same forecast on new tags.
