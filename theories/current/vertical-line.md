# T-1218 · Why the 2018 array's delays looked impossible

@lemonleks with omp (Claude Opus 5.6) · [#1218](https://github.com/DenisSergeevitch/whales2human/pull/1218) · 22 December 2026 · Exploratory measurement, no whale's response is tested · Follows [#43](../failed/vertical-order.md), [#960](../failed/array-chord.md) and [#750](https://github.com/DenisSergeevitch/whales2human/pull/750) · [Recorded outputs](../../experiments/vertical-line-checks.md) · [Replay](../../experiments/README.md#shape-of-the-2018-array)

**The cable is longer than published, and it bends. The clocks are fine.** Sound needs up to 16.3 and 16.9 ms from one hydrophone to the next. That takes about 25 and 26 m of cable, not 20.

**So the recording can be used after all.** Two delays alone keep three to seven whales apart, minute after minute, for 20 minutes. No labels, loudness or pulse intervals are needed.

![Two panels of delays against time over 22 minutes. Each whale forms a smooth line. Several lines run beyond the dashed limit that a 20 m spacing allows.](../../experiments/vertical-line.svg)

Each dot is a click, each line a whale. The lines at −15 ms (above) and +15 ms (below) are sounds from the top end of the cable. When all lines move together, as from minute 17 to 19, it is the cable that swings.

## Why this was open

The [array](../../SOURCES.md#s06-depth-and-posture) hung off Dominica on 13 April 2018. It is described as five hydrophones 20 m apart. In [#43](../failed/vertical-order.md) one click took 59.7 ms along it, more than 80 m allow. [#361](https://github.com/DenisSergeevitch/whales2human/pull/361) and [#960](../failed/array-chord.md) varied the speed of sound, [#750](https://github.com/DenisSergeevitch/whales2human/pull/750) the order of the channels and their clocks. All kept the 20 m.

## What the recording says

| Possible reason | Verdict | Evidence |
| --- | --- | --- |
| Clocks out of step | **No** | The cable's sync pulse falls on the same sample of each second, ±1, on channels 1, 3 and 4 in all 30 files and on channel 5 in 29. One sample is 0.0035 ms. |
| Wrong speed of sound | **No** | 20 m would need 1,230 m/s. Warm surface water has about 1,540. |
| Clicks matched wrongly | **No** | Thousands of clicks exceed 13.0 ms, the most that 20 m allow, and their number drops to almost none at 16.3 ms (channels 5 and 3) and 16.9 ms (3 and 4). |
| **Longer cable** | **Yes** | 25.1 m and 26.0 m between those hydrophones. Sounds from the top end take 61.4 ms from channel 1 to 4, at least 95 m instead of 80. |
| **Bent cable** | **Yes** | In the first two minutes a straight line fits 71% of clicks within 0.5 ms, later 5%. From minute 4 to 18 the section below channel 3 hangs roughly 30° off the one above. |

Our detector finds the click of #43 with the same delays, to 0.01 ms.

## How to use the array

- **Tell whales apart by their delays.** Follow each source, because its delays drift slowly. This is the fallback that #750 proposes, and it works on far more clicks than a fit to a straight 20 m line.
- **Do not turn delays into distance or depth.** With a bent cable, three delays leave three unknowns and nothing to check them against. The tilt and depth logs of the array would solve it. They are not in the release.
- **Do not expect conversations.** These whales are foraging. Their clicks come about once a second, and only 2% of the gaps are under 0.4 s, as within codas. The open tracks that need localized codas need another recording.

## Limits

- **One deployment.** We cannot say how the others were rigged.
- **This does not correct the original study.** The release does not say which spacing it used for this deployment, or whether this one entered its results. The authors could tell.
- **The bend is a rough lower limit.** It assumes distant whales. At 250 m it can come out up to 6° too large.
- **The lengths are lower limits,** though delays stop at the same edge from both ends. They assume 1,540 m/s. At 1,500 they would be 24.4 and 25.3 m.

## Next step

**Ask the authors for the spacing, tilt and depth logs of deployment 1.** With them these whales get depths and distances, and this becomes the first recording here in which foraging whales are followed in space without tags.
