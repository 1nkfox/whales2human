# T-1010 · Feeding buzzes during vertical approach and the next depth move

The feeding-buzz forecast raised equal-deployment log loss from **0.495421 to 0.496884** on 128 held-out minutes. A smaller positive weight could save at most **0.18%** on these same forecasts, below the planned 1%. Only one of the four deployments supplied the planned balance of cue and outcome categories. The prediction missed its target in this archive. The behavioral effect remains inconclusive.

@Dmitlaw with OpenAI Codex · [PR #1010](https://github.com/DenisSergeevitch/whales2human/pull/1010) · [T01](../current/dive-intention.md) · [plan before scoring](https://github.com/Dmitlaw/whales2human/blob/7f873f856b2bb5477927cd25e264b9919d9b6648/experiments/buzz-vertical-retreat-plan.md) · [replay](../../experiments/README.md#feeding-buzzes-and-vertical-retreat)

Two follow-up checks narrow the interpretation. Only five local timing groups vary in both the cue and B's next move. After checking B's last seconds on enlarged depth plots, only two of those groups still offer a comparison free of detected early motion. Both come from one pair.

## What we forecast

During the cue minute, whale A moved at least 10 m toward whale B's depth. We asked whether an annotated start of a feeding buzz during that minute would improve the forecast of B moving at least 10 m **away from A's earlier depth** over B's next minute. A buzz is a rapid series of echolocation clicks associated with a prey capture attempt. The approach predictions in [#163](https://github.com/DenisSergeevitch/whales2human/pull/163) and [#347](https://github.com/DenisSergeevitch/whales2human/pull/347) tested movement in the other direction.

A's cue minute ended 35–85 s before the forecast in the selected cases. At the forecast, B had moved away by at most 5 m in the preceding minute and 10 m over two minutes. Both tags supplied baseline-period histories and pressure measurements with a 20–200 m vertical gap. The comparison uses the two whales' recent depths, movement and earlier buzz histories. Giving the cue to that same forecast increases the odds of retreat by a factor of 1.5 after a marked start versus an explicit zero at the same history.

Both models were fit on 118 directed minutes from three deployments in 2005 and 2017, with 14 marked minutes and 14 retreats ([Isojunno and 3S field and annotation teams, S148M](../../SOURCES.md#s148m-norwegian-minute-records)). The 2019 pairs and both directions stayed out of fitting ([Wensveen et al. and 3S-2019-OPS teams, S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)). The 2005 trio can contribute the same B minute with different callers. The unit for comparison across deployments is the entire deployment, including all directions. Previous PRs used these archives for other endpoints.

## Held-out forecasts

Lower log loss is better. A start means at least one annotated buzz start in A's cue minute. A zero is the archive's explicit category for no start in that minute.

| Pair and start date | Retreats with a start | Retreats with zero starts | History loss | Add cue | Loss saved |
| --- | ---: | ---: | ---: | ---: | ---: |
| 241a/b · Aug 29 | 9/33 | 5/32 | .561619 | .560962 | +.000656 |
| 244a/245a · Sep 2 | 0/2 | 2/17 | .372508 | .375448 | −.002940 |
| 255b/c · Sep 12 | 0/10 | 1/21 | .182817 | .199620 | −.016802 |
| 259a/b · Sep 16 | 3/9 | 1/4 | .864739 | .851507 | +.013232 |
| **Pooled counts · equal-deployment scores** | **12/54** | **9/74** | **.495421** | **.496884** | **−.001464** |

Loss also rose with every minute weighted equally (.472592 to .475421). Omitting the largest deployment, 241, leaves a loss increase of .002170. The central 95% of the 256 ordered complete-deployment resamples gives a saving range of −.012438 to +.009189 nats. Four deployments give a descriptive range with limited resolution. Only 241 clears five of each cue value and three of each outcome.

Of 8,774 test recipient minutes, exclude 24 for B's history and eight for missing follow-up at an edge, 1,716 outside B's baseline, 2,856 without an eligible A window and 217 outside A's baseline. The remaining exclusions are 3,226 for the depth or gap, 392 for too little approach by A and 207 for retreat already underway by B. Each exclusion is assigned at its first failing screen. These minute counts include repeated observations of the same whales.

After a buzz at 241b row 29813, the forecast of retreat by 241a rose from 35.5% to 44.0%. Over its next minute, 241a moved 57.9 m in the direction of A's earlier depth and passed it by 14.4 m (rows 28477–28478). In the other direction, a zero at 241a row 28522 cut the forecast from 52.7% to 46.0%, and 241b retreated 27.2 m (rows 29862–29863). Row locators are the original R row names.

## Could timing or a smaller weight rescue it?

Four of 999 local rotations of the cue residual matched or beat the observed score. Only 28 minutes were in strata with both cue values. In a post hoc sensitivity, we rotated the marks and held the expected probability of a mark in each case fixed. Seventeen of 999 did as well. The actual cue had a smaller loss increase than most rotations. The history-only forecast still had lower loss, and these local shifts approximate exchangeability within each hour, direction and depth side.

Let *g(w)* be the equal-deployment log loss saved by adding *w* × (mark − *q*) to the history forecast's log odds, where *q* is the expected probability of a start. Binary log loss is convex in the log odds, so *g* is concave and *g(0)* is zero. The observed saving is negative at *w₀* = log(1.5), so concavity makes it negative at every greater weight. Below *w₀*, the tangent gives *g(w)* ≤ *w₀ g′(0)* = 0.000875 nats, versus 0.004954 required. This post hoc bound holds for this update on these exact forecasts.

The [frozen scorer](https://github.com/Dmitlaw/whales2human/blob/da2ebc9f7fb781e442b305fcc986221b1d97f07f/experiments/buzz_vertical_retreat.py) supplied the primary score before the extra rotation. The re-run preserved the case CSV byte for byte. An independent calculation using a caller-first clock join and gradient descent found the same 118 training and 128 test windows, with test probabilities agreeing to 3.23 × 10⁻¹⁰. Both calculations use the same archives.

## What survives a timing check?

The [audit plan](../../experiments/buzz-vertical-retreat-audit.md) followed the original scores. All follow-ups reuse the same cases and keep the original verdict. A timing group contains one deployment, direction, UTC hour of B's forecast and depth side. Of 94 groups, 11 (28 minutes) vary in the mark, 10 (26 minutes) vary in B's outcome and **5 (13 minutes) vary in both**. Only these five can change the number of retreats paired with a mark.

The [exact calculation](../../experiments/buzz_retreat_timing.py) gives each circular offset, including zero, equal weight. For binary marks, constant groups cancel. Gain is history loss minus cue loss in nats. The last two columns count schedules doing at least as well as observed.

| Deployment omitted | Gain | Mixed in both, groups / minutes | Rotate mark − q | Rotate mark only |
| --- | ---: | ---: | ---: | ---: |
| None | −.001464 | 5 / 13 | 4,625,239/679,477,248 | 212/18,432 |
| 241 | −.002170 | 1 / 2 | 217/2,048 | 4/16 |
| 245 | −.000971 | 5 / 13 | 285,395/42,467,328 | 106/9,216 |
| 255 | +.003649 | 5 / 13 | 1,066,038/169,869,312 | 88/9,216 |
| 259 | −.006362 | 4 / 11 | 68,523/21,233,664 | 212/4,608 |

With the expected mark probability *q* held fixed, even the best rotation **lost** .000593 nats to history. Actual timing gained .007375 nats over the average rotation. Of that difference .006888 comes from aligning starts with retreats and .000487 from the change in predicted probabilities. This follows by splitting log likelihood into outcome × log odds and the negative log normalizer. Only 576/18,432 rotations matched or exceeded the observed deployment-weighted joint count. The conjecture that probability changes alone explain the small tail fares poorly.

The comparison depends on the clock boundary. Moving it through all 60 minute offsets puts the residual fraction between .0068 and .3262 (18/60 at or below .05), the mark fraction between .0115 and .5345 (11/60) and the joint fraction between .0313 and .4653 (11/60). A separate enumeration using CSV odds and direct log probabilities reproduced the first two counts, omissions and phase ranges. These overlapping partitions are sensitivity checks.

### Can a changed mark preserve the recorded past?

The original residual rotation tests scores without assigning a new binary history. For the mark rotation, 100/128 cue minutes appear in another forecast's three-minute history. For example, swapping 241a rows 27914 and 27923 replaces a start by a zero at 27914. Yet that same minute is B's most recent mark in the reverse forecast from 241b row 29251 to 241a row 27915.

Fixing every history flag leaves only **one** of 18,432 schedules at the original boundary. Each omission also leaves only the unchanged schedule. No mark can move. Across the 60 phases at most two schedules survive, moving at most two marks. None pass .05. Even preserving only the features used by the models fixes at least 99 cues. The latest flag is fixed, so the two older flags must keep their sum. Equal older flags are fixed individually. Fixing either member of a mixed pair fixes its partner. Propagating these constraints already rules out every changed schedule at the original boundary, even if unscored flags could change.

Alternatively, change the mark in **every** appearance and recompute both forecasts from the frozen training fit. Then 858/18,432 schedules matched or exceeded the actual incremental gain, and 25/18,432 gained over their own history forecasts. A separate caller-first reconstruction with the gradient-descent fit gave the same counts. This check also changes B's conditioning history. Neither calculation establishes exchangeability or a reaction to the cue.

## Was B already moving?

We followed [@lazarevtill's #300](https://github.com/DenisSergeevitch/whales2human/pull/300) for the 3 m in 15 s scale. Here the target is retreat during a vertical approach. The [pressure check](../../experiments/buzz_retreat_pressure.py) reads only the black depth curves in [Kvadsheim et al., FFI Appendix B, S300F](../../SOURCES.md#s300f-norwegian-depth-plots). The S160W mask still determines baseline eligibility. Exposure plots also include surrounding time. All starts come from S160W. The plot overlays can include neighbors.

Use the last plotted vertices at or before *t*−15 s and *t*, with gaps of at most 6.1 s including the edges. Flag an outward net change of at least 3 m. The [planned whole plots](https://github.com/Dmitlaw/whales2human/blob/2c799cd7e6d5e1f9dc6e683e8601b9e00e718c38/experiments/buzz-vertical-retreat-audit.md) covered **0/128** at that density. We saw 49 eligible windows in the baseline details, then [specified the additional enlargements](https://github.com/Dmitlaw/whales2human/blob/efe3fc5a1980264e6260afe4a09dd1f28d0344e9/experiments/buzz-vertical-retreat-audit.md#after-the-failed-whole-panel-coverage-check). The enlarged panels cover **85/128**, including 12/21 retreats. Six missing forecasts have 259a as B with no identified panel. The other 37 fall outside usable enlarged windows.

All 21 enlargements passed the clock and depth check against the matching tag. Median absolute errors at minute starts were .01–2.17 m by panel, with 90th percentiles at most 4.45 m. No partner tag passed on the 19 panels with a time overlap. The grid conversion uses the first and last ticks, with no fitted lag. A second reading of the raw PDF drawing commands with pypdf 5.9.0 recovered all five early flags, the outcome counts and remaining gain. Both readings use the same sensors. Minute agreement cannot guarantee the accuracy of a short displacement.

| B's plotted motion | Retreats after a start | Retreats after zero | Total |
| --- | ---: | ---: | ---: |
| Already outward ≥3 m | 2/2 | 2/3 | 4/5 |
| Below 3 m | 5/31 | 3/49 | 8/80 |
| Unknown | 5/21 | 4/22 | 9/43 |

For 241b row 29305, the preceding minute showed 8.3 m **toward** A's earlier depth. The last plotted interval already showed 8.0 m **away** (p. 200). B then traveled 35.1 m outward. The other marked example is row 29417 (p. 203), about 8.1 m outward before and 22.1 m after. Both followed starts by 241a. Conversely, 241b row 29263 showed 7.9 m outward before the forecast and 20.1 m back toward A's depth afterward, with zero starts by A. The other outward flags are 241a row 28574 and 255c row 42759, both after zeros.

On the 80 covered minutes below 3 m, the unchanged forecasts give loss **.389350 → .391362**. Gains by pair in table order are +.000330 (25 cases), −.001008 (18), −.015321 (30) and +.007951 (7). Raising the threshold to 5 m or reading 3 s earlier leaves the counts unchanged. Reading 3 s later can use future data and changes two flags (loss .378451 → .383751 on 78). Dropping only the internal gap check on the whole plots covers 49, with 42/42 agreeing where both views qualify. The two views share data.

Nine uncovered retreats could bring the total with earlier outward motion from 4 to as many as 13 of 21. Across all assignments of the 43 unknown flags, gain after excluding early motion ranges from **−.018371 to +.014683**. For each possible number retained per pair, take the smallest or largest individual savings, then average the pairwise extrema. This is a missing-data bound, conditional on the observed flags being right.

Of the five timing groups with both marks and outcomes, two have no enlarged coverage. One loses its only retreat to the early-motion screen (29305). Only the groups with cue rows 29200/29202 and 29225/29251/29260 retain both contrasts. All five minutes are **241b to 241a**. This links the two checks and pinpoints the lack of independent comparisons.

## What a new encounter needs

The early outward movement precedes the **forecast**. It could still follow the buzz. The plots cannot date a reaction, and a vertical gap leaves horizontal separation unknown. [The pair audit in #401](https://github.com/DenisSergeevitch/whales2human/pull/401) describes why overlapping tags alone provide weak evidence of proximity. Shared prey, dive phase and undetected within-minute changes remain plausible. The next test needs synchronized tags that record the same identified buzz at the receiver, measure relative position and record B's movement before arrival at finer resolution across several new encounters with both cue categories.
