# Whales that hunt together hunt at similar depths

Sperm whales in a group keep [one course](shared-course.md) while they hunt. **They also hunt at similar depths for an hour or two, and a whale drifts slightly towards the depth of its neighbours.**

Owner @abarsegov, with a Claude Code agent. [#1257](https://github.com/DenisSergeevitch/whales2human/pull/1257), builds on the shared course. **Scored as planned.** Four of the seven test deployments met the [entry rule](../experiments/adeon/heading-plan.md#outcome-2026-12-22). Nearly all data come from one of them.

![Depths of two whales correlate at 0.35 to 0.4 in the same minute and not at all after two hours. A whale moves down slightly more when its neighbours are deeper.](../experiments/adeon/depth.png)

## Result

A seafloor lander hears each click directly and again after it bounces off the surface. The delay gives the depth. We looked at 2018-2019 first, froze the [plan](../experiments/adeon/vertical-plan.md), code and coefficients, then scored 2019-2020 once.

| | 2018-2019, exploratory | 2019-2020, plan fixed first |
| --- | --- | --- |
| Correlation of depths, same minute | +0.40 (0.18 to 0.64) | **+0.36 (0.15 to 0.79)**, 1,818 pair-minutes on 30 station-days |
| Same, after removing what range explains | +0.37 (0.16 to 0.60) | +0.19 (0.04 to 0.54) |
| Whales 2 to 4 hours apart | -0.02 | +0.04 (-0.09 to 0.24) |
| Neighbours' depth and a whale's next two minutes, given its own depth and movement | +0.08 (-0.01 to 0.15) | **+0.13 (0.06 to 0.26)**, 656 forecasts on 17 station-days |
| Error removed from the forecast | 0.7% (-0.9 to 1.9) | 1.7% (0.8 to 3.0) |
| Neighbours' vertical speed, same test | -0.01 (-0.11 to 0.12) | +0.08 (-0.08 to 0.30) |

Intervals are 95% and resample station-days. The effect is small. When its neighbours are 300 to 600 m deeper, a whale sinks about 0.15 m/s faster than its own history suggests.

**One prediction failed.** We expected the neighbours' vertical speed to be useless within ±0.2. The interval reaches 0.30, so that question is open.

## Where it comes from

- **The depth where the group fed earlier does not explain it.** With the depth of whales in recordings up to 1.5 hours before, the neighbours still count: +0.15 (0.07 to 0.26). We added this after the main test and froze it for the four deployments that had no tracks yet. They gave two forecasts, so **it still waits for an independent test**.
- **The day explains about half.** We gave each whale the neighbours of another whale from the same day. Half of the effect stayed (p = 0.05 for the rest, both periods pooled).
- **It shows in whales that are diving**, +0.13 (0.04 to 0.23), not clearly in whales that swim level, +0.04 (-0.04 to 0.21). A whale that starts its dive later than the others will follow them down whether or not it hears them.

The simplest reading is one food layer and dives that begin at about the same time. **This is not evidence that a whale listens.** The next step is to ask whether a whale turns to its neighbours' depth in the middle of a level swim.

**Tags have shown one such pair before.** In Norway two whales, sw19_241a and b, dived in step: their depths correlate at +0.50 over 994 minutes ([T-339](../theories/failed/buzz-copy.md#after-scoring-two-whales-diving-in-step)). They are the only Norwegian tag pair with [evidence of being close together](../theories/failed/norway-pair-separation.md). Our whales are not tagged, but there are many pairs, and the match lasts an hour or two.

## A mistake worth sharing

We first asked whether the group's depth *around* the time explains the effect, 1.5 hours before and after. It seemed to explain all of it. The recordings made afterwards contained the same whale at the depth it was swimming to. With earlier recordings only, the answer reversed. Any control that looks at the group should stop at the moment of the forecast.

## Weak points

- One site gives most of the data: 1,776 of 1,818 pair-minutes come from BLE, one site in another season. SAV agrees in sign on four days, WIL has too few. CHB has five, from one recording, and its vertical is doubtful. Without CHB the main result is +0.12 (0.05 to 0.24).
- Four of the 17 station-days go the other way. The heaviest is 9 June 2020 with 67 forecasts.
- Depth is stretched by an unknown constant for each whale when its range is wrong. This adds no movement, but it blurs who is deeper.
- Old and new landers recorded side by side for some days. Those days were dropped before this question was asked.
- Without the 15 files of [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) by @rskvazh, and without CHB: +0.29 (0.14 to 0.59) and +0.11 (0.04 to 0.22).

[Commands](../experiments/README.md#shared-depth) · [Sources](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) · [Three whales with depth tags in Norway, T-95](../theories/failed/shared-foraging.md)
