# T-1218 · Why the 2018 array's delays looked impossible

@lemonleks with omp (Claude Opus 5.6) · [#1218](https://github.com/DenisSergeevitch/whales2human/pull/1218) · 22 December 2026 · Exploratory measurement, no whale's response is tested · Follows [#43](../failed/vertical-order.md), [#960](../failed/array-chord.md) and [#750](https://github.com/DenisSergeevitch/whales2human/pull/750) · [Recorded outputs](../../experiments/vertical-line-checks.md) · [Replay](../../experiments/README.md#shape-of-the-2018-array)

**The cable is longer than published, and it bends. The clocks are fine.** Sound needs up to 16.3 and 16.1 ms from one hydrophone to the next. That takes about 25 m of cable, not 20.

**So the recording can still tell whales apart.** Two delays alone keep about five sources apart at any moment, for 18 minutes. No labels, loudness or pulse intervals are needed.

![Two panels of delays against time over 18 minutes. The clicks form smooth lines. Several lines run beyond the dashed limit that a 20 m spacing allows.](../../experiments/vertical-line.svg)

Each dot is a click. Most lines are single whales. In the upper panel the band near −15 ms, and in the lower panel the band near +15 ms, are sounds from the top end of the cable. When all lines move together, as in minute 17, the cable probably swings.

## Why this was open

The [array](../../SOURCES.md#s06-depth-and-posture) hung off Dominica on 13 April 2018. It is described as five hydrophones 20 m apart. In [#43](../failed/vertical-order.md) one click took 59.7 ms along it, more than 80 m allow. [#361](https://github.com/DenisSergeevitch/whales2human/pull/361) and [#960](../failed/array-chord.md) then varied the speed of sound. #43 and #750 varied the order of the channels, and #750 also tried constant clock offsets. All computed with 20 m. #43 and #960 named a bent array as a possible reason, and #750 a wider spacing and a channel off the line. This page measures them.

## What the recording says

| Possible reason | Verdict | Evidence |
| --- | --- | --- |
| Clocks out of step | **No** | The cable's sync pulse falls on the same sample of each second, ±1, on channels 1, 3 and 4 in all 30 files and on channel 5 in 29. Independent of the pulse, sounds from above and from below stop at nearly the same delay. An offset would raise one limit and lower the other. |
| Wrong speed of sound | **No** | 20 m would need 1,230 m/s. Warm surface water has about 1,540. |
| Clicks matched wrongly | **No** | 2,736 delays between channels 5 and 3, and 1,174 between 3 and 4, exceed the 13.0 ms that 20 m allow. Then they stop sharply. |
| **Longer cable** | **Yes** | 25.1 m between channels 5 and 3, 24.7 m between 3 and 4. Sounds from the top end take 61.3 ms from channel 1 to 4, at least 94 m instead of 80. |
| **Bent cable** | **Yes** | For a distant source, the sections above and below channel 3 must differ in direction by 8° in the first two minutes, 21° in the next two and 28° to 31° after that. |

Our detector finds the click of #43 with the same delays, to 0.01 ms.

## How to use the array

- **Tell sources apart by their delays.** Follow each one, because its delays drift slowly. #750 proposed this. It needs no shape of the array.
- **Do not turn delays into distance or depth.** With a bent cable, three delays leave three unknowns and nothing to check them against. The tilt and depth logs of the array would solve it. They are not in the release.
- **Do not count on codas.** The sources we follow click regularly, mostly 0.8 to 1.2 s apart, as sperm whales do when foraging. Only 1% of their gaps are under 0.4 s, as within codas. The method keeps regular clickers and misses many clicks, so it cannot rule codas out.
- **Leave out the end.** From minute 18 on a fast ticking sound next to channel 3 fills the recording.

## Limits

- **One deployment.** We cannot say how the others were rigged.
- **This does not correct the original study.** The release does not say which spacing it used for this deployment, or whether this one entered its results. The authors could tell.
- **The lengths are lower limits.** They assume 1,540 m/s. At 1,500 they would be 24.4 and 24.1 m.
- **The bend is rough.** It assumes distant sources and gives the least angle.
- **Sources are not whales.** Two whales less than 1 ms apart count as one. One whale can count twice if its line breaks.

## Next step

**Ask the authors for the spacing, tilt and depth logs of deployment 1.** With them these whales get depths and distances.
