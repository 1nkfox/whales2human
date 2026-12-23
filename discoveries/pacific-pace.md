# [NEW] · Off California, too, whales heard together click at a similar pace

**Sperm whales heard together off California click at a similar pace.** On a scale where 1 means always the same pace and 0 as different as whales of other encounters, they score **+0.53** (0.32 to 0.74). All three rules of a [plan frozen before the test](../experiments/pacific-pace/plan.md) were met on recordings kept aside.

**Much of it seems to be the kind of company, not the moment.** Where four or more whales click at once, they are small and fast. Where one to three click, many are large and slow. Take the number of whales out, and the likeness is no longer certain: +0.20 (-0.13 to 0.49). We saw this after the test.

So the clicks of one whale tell roughly how another nearby will click, because they tell what company it keeps. **This is no evidence that whales listen to each other.**

Owner @abarsegov, with a Claude Code agent. No second person has checked it.

![Two panels, pace against pulse spacing. One to three whales in the recording: spacing from 2 to 9 ms, half below 5.1 ms and pace half below 0.63 s. Four or more: nearly all between 2.5 and 4.5 ms, half below 3.5 ms and pace half below 0.50 s.](../experiments/pacific-pace/pacific-pace.png)

*Every dot is a whale in a two-minute recording. The spacing of the pulses inside a click grows with the body. The same whale may return in several recordings.*

## The test

NOAA's drifting buoys PASCAL 2016 and CCES 2018 carry two hydrophones, one above the other. The delay between them separates the whales. A whale's pace is its median interval between clicks. We looked at 177 recordings to build the method and scored 874 others once.

| Rule, fixed in advance | Result in the recordings kept aside | |
| --- | --- | --- |
| 1. Whales heard together share a pace | **+0.53** (0.32 to 0.74), 1,762 pairs, 21 days, 10 encounters. Whales of other encounters +0.04, chance at most 1 in 2,000 | met |
| 2. Neighbours tell something beyond the whale's own measured length | weight +0.42 (0.14 to 0.56), 220 whales | met |
| 3. Longer whales click more slowly | weight +0.36 (0.21 to 0.67), 220 whales | met |

PASCAL alone gives +0.50 (0.15 to 0.91), CCES +0.55 (0.35 to 0.75). Two whales heard together typically differ by 18% in pace, whales of other encounters by 24%. The likeness is real but loose.

[Whales of the western Atlantic](https://github.com/abarsegov/whales2human/blob/claude/adeon-click-pace/discoveries/shared-pace.md) had shown a common pace before, +0.49. There the number of whales in the recording explains none of it. The two results may have different causes.

## What it rests on

All of this came after the score. [Output](../experiments/pacific-pace/after.txt).

- **Do crowded recordings mislead the count of clicks?** Partly, at most. Within one day of an encounter the pace falls by 4% when the number of whales doubles, about 12% from two whales to sixteen. Between small and large companies it falls by 20%.
- **Company of similar size.** Pulse spacing is alike too, +0.59 (0.14 to 0.86). Among whales that are both small, under 5 ms, the likeness of pace is not certain, +0.12 (-0.14 to 0.32). Neither is it in recordings with two or three whales, +0.17 (-0.30 to 0.50).
- **It lasts an hour or so.** Whales of the same encounter are alike up to 1.5 hours apart (+0.58), not certainly from 1.5 to 6 hours (+0.09, -0.14 to 0.32).
- **Size is not ruled out.** Rule 2 was met. But if 40% of the spread in measured length were error, the neighbours would add nothing certain. We promised not to rule size out if less than half would do.

## Tried to break it

- **Are they real whales?** With the delays shuffled among the clicks our method finds 47 whales instead of 652. With the most regular ones only the score is +0.74 (0.43 to 0.91).
- **One whale counted twice?** The plan dropped echoes with a fixed delay. An echo from the sea floor drifts when its whale dives, and ten pairs of 1,762 are such copies. Without them +0.51.
- **One encounter alone?** Leaving out any one of the ten gives +0.44 to +0.60, always above 0.
- **Noise and loudness** taken out leave +0.38 (0.23 to 0.60).

## Weak points

- Ten encounters, and two of them hold 1,613 of the 1,762 pairs. A day counts by its pairs only up to five.
- Large males, over 6 ms, are 12 whales in 5 encounters. Nothing can be said about them.
- Pulse spacing is clear for 220 of the 364 whales with company. It is a rough measure of length and was not checked against any measured whale.
- Whether two recordings hold the same whale is unknown. The interval is therefore drawn over whole encounters.
- Some recordings kept aside had been opened before for other questions, five of them about [changes of pace](../theories/failed/california-rate-coupling.md) by @meowfield. That test found no reaction.

## Next

Follow one company from hour to hour. If its members keep a pace because of who they are, it stays. If food sets it, it moves with depth and time.

## Sources

[S285P](../SOURCES.md#s285p-pascal-recordings) and [S279A](../SOURCES.md#s279a-california-current-audio) by NOAA's Southwest Fisheries Science Center, detections [S285A](../SOURCES.md#s285a-adrift-markers) by Rankin et al. The split into encounters is by @yesetsissenov ([T-1507](../experiments/california-codas-plan.md)). That large whales click more slowly was shown in the Gulf of Mexico by [Solsona-Berga et al. 2022](https://doi.org/10.1002/rse2.278). Pulse spacing and length: [Gordon 1991](https://doi.org/10.1111/j.1469-7998.1991.tb04807.x), [Growcott et al. 2011](https://doi.org/10.1121/1.3578455).

[Replay](../experiments/README.md#click-pace-off-california) from the tables takes three minutes.
