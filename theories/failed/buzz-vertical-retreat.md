# T-1010 · Feeding buzzes during vertical approach and the next depth move

The feeding-buzz forecast raised equal-deployment log loss from **0.495421 to 0.496884** on 128 held-out minutes. A smaller positive weight could save at most **0.18%** on these same forecasts, below the planned 1%. Only one of the four deployments supplied the planned balance of cue and outcome categories. The prediction missed its target in this archive. The behavioral effect remains inconclusive.

@Dmitlaw with OpenAI Codex · [PR #1010](https://github.com/DenisSergeevitch/whales2human/pull/1010) · [T01](../current/dive-intention.md) · [plan before scoring](https://github.com/Dmitlaw/whales2human/blob/7f873f856b2bb5477927cd25e264b9919d9b6648/experiments/buzz-vertical-retreat-plan.md) · [replay](../../experiments/README.md#feeding-buzzes-and-vertical-retreat)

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
| **Equal weight per deployment** | **12/54** | **9/74** | **.495421** | **.496884** | **−.001464** |

Loss also rose with every minute weighted equally (.472592 to .475421). Omitting the largest deployment, 241, leaves a loss increase of .002170. The central 95% of the 256 ordered complete-deployment resamples gives a saving range of −.012438 to +.009189 nats. Four deployments give a descriptive range with limited resolution. Only 241 clears five of each cue value and three of each outcome.

Of 8,774 test recipient minutes, exclude 24 for B's history and eight for missing follow-up at an edge, 1,716 outside B's baseline, 2,856 without an eligible A window and 217 outside A's baseline. The remaining exclusions are 3,226 for the depth or gap, 392 for too little approach by A and 207 for retreat already underway by B. Each exclusion is assigned at its first failing screen. These minute counts include repeated observations of the same whales.

After a buzz at 241b row 29813, the forecast of retreat by 241a rose from 35.5% to 44.0%. Over its next minute, 241a moved 57.9 m in the direction of A's earlier depth and passed it by 14.4 m (rows 28477–28478). In the other direction, a zero at 241a row 28522 cut the forecast from 52.7% to 46.0%, and 241b retreated 27.2 m (rows 29862–29863). Row locators are the original R row names.

## Could timing or a smaller weight rescue it?

Four of 999 local rotations of the cue residual matched or beat the observed score. Only 28 minutes were in strata with both cue values. In a post hoc sensitivity, we rotated the marks and held the expected probability of a mark in each case fixed. Seventeen of 999 did as well. The actual cue had a smaller loss increase than most rotations. The history-only forecast still had lower loss, and these local shifts approximate exchangeability within each hour, direction and depth side.

Let *g(w)* be the equal-deployment log loss saved by adding *w* × (mark − *q*) to the history forecast's log odds, where *q* is the expected probability of a start. Binary log loss is convex in the log odds, so *g* is concave and *g(0)* is zero. The observed saving is negative at *w₀* = log(1.5), so concavity makes it negative at every greater weight. Below *w₀*, the tangent gives *g(w)* ≤ *w₀ g′(0)* = 0.000875 nats, versus 0.004954 required. This post hoc bound holds for this update on these exact forecasts.

The [frozen scorer](https://github.com/Dmitlaw/whales2human/blob/da2ebc9f7fb781e442b305fcc986221b1d97f07f/experiments/buzz_vertical_retreat.py) supplied the primary score before the extra rotation. The re-run preserved the case CSV byte for byte. An independent calculation using a caller-first clock join and gradient descent found the same 118 training and 128 test windows, with test probabilities agreeing to 3.23 × 10⁻¹⁰. Both calculations use the same archives.

## What a new encounter needs

The tags attribute starts to the individual wearers. The minute summaries give neither arrival at B nor the time of any within-minute movement. A vertical gap also leaves horizontal separation unknown. [The pair audit in #401](https://github.com/DenisSergeevitch/whales2human/pull/401) describes why overlapping tags alone provide weak evidence of proximity. Shared prey, dive phase and undetected within-minute changes remain plausible. The next test needs synchronized tags that record the same identified buzz at the receiver, measure relative position and record B's prior movement at finer resolution across several encounters with both cue categories.
