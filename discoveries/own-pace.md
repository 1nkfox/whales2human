# NEW · A whale's own earlier clicks foretell its pace, and another whale's add nothing

This project asks what the sound of one sperm whale tells about another **beyond that whale's own past**. For the pace of clicks at one place there is now an answer: **nothing that we could find.**

At the entrance of the Gulf of Maine we can know a large male again from one recording to the next, by the sound of its head. So for the first time here a whale can be compared with its own earlier clicks, and with those of a whale that is surely another.

- **Another whale does foretell the pace.** Its pace 12 to 90 minutes earlier gives +0.25 (0.02 to 0.45), where 0 is no relation and 1 means the pace is kept in full.
- **The whale's own earlier pace foretells it better**, +0.67 (0.56 to 0.77).
- **With both known, the other whale adds nothing:** -0.05 (-0.21 to +0.15), its own +0.68 (0.47 to 0.86).

All of it held in a frozen test on two seasons. With the year in which we found it, three seasons, another whale adds -0.02 (-0.12 to +0.11). **So within 12 to 90 minutes a whale closes at most about a tenth of the gap to another whale's pace**, if it closes any.

Owner @abarsegov, with a Claude Code agent. [Plan](../experiments/who/plan.md) frozen in 40f657240 before any whale of the test seasons could be told from another. No second person has checked it.

![How well earlier pace foretells the pace of a whale. Asked alone, its own gives 0.67 and another whale's 0.25. With both known its own gives 0.68 and another whale's -0.05.](../experiments/who/who.png)

## Knowing a whale again

A click of a sperm whale is a series of pulses. Sound runs through the head and back between them, so their spacing [grows with the body](https://doi.org/10.1111/j.1469-7998.1991.tb04807.x) and stays with the whale. The males here give 4.3 to 8 ms, and in half of the whales the spacing is clear to better than 0.1 ms.

| Two whales heard | Same spacing, 2023 to 2025 | 2022 |
| --- | --- | --- |
| in one recording, so surely two | 8% (4 to 11) | 15% |
| 12 to 90 minutes apart | **29% (25 to 35)** | 37% |
| 3 to 6 hours apart | 15% (12 to 18) | 25% |
| 1 to 3 days apart | 11% (9 to 14) | 14% |

So the same whales are heard again for some hours. After a day we cannot tell them from others by this alone.

**Not noise.** Every other click of a track, each half read by itself, gives the same spacing within 0.1 ms in 99.8% of 1,667 whales, and in none one more than 0.5 ms off ([output](../experiments/who/reading.txt)). A whale turned another way may still show another peak, which this does not test.

**Not the place.** A layer under the sea floor could give a fixed spacing for one direction. But whales on the same bearing a month or more apart agree in 9%, on other bearings in 6 to 8%. In 2022 whales with 4.9 ms were common for six weeks from August and those with 7.0 ms in July.

## The test

One whale is a spacing less than 0.1 ms apart. Another whale is more than 0.3 ms apart, with no trace of the other's spacing in either. Between the two we say nothing. Every foretold whale counts once, whole weeks are drawn for the 95% intervals.

| Rule, in this order | 2023 to 2025 | |
| --- | --- | --- |
| 1. Whales are known again: more pairs with one spacing than in one recording | +21 points (16 to 28) | **held** |
| 2. Another whale's earlier pace foretells the pace | +0.25 (+0.02 to +0.45), 488 whales | **held** |
| 3. Its own tells more, with both known | +0.74 more (+0.38 to +0.98), 144 whales | **held** |
| 4. What another whale adds | -0.05 (-0.21 to +0.15) | **little or nothing**, the upper end is below the 0.2 set in the plan |

### Inside the Gulf of Maine

A [third plan](../experiments/who/inside-plan.md), frozen before the first score, asked the same of six recorders 85 km and more inside the Gulf, 1,699 whales ([output](../experiments/who/inside-test.txt)).

- Whales are known again there too, +33 points (28 to 45). **Rule 1 held.**
- Another whale's earlier pace alone gives -0.08 (-0.37 to +0.21), 309 whales. **Rule 2 did not hold.** There others foretell nothing, with or without the own past. So by the plan rules 3 and 4 get no verdict.
- Read all the same: its own +0.73 (0.57 to 0.84), another's **-0.02** (-0.17 to +0.14), 213 whales in 22 weeks. That is what the entrance gives.

## Tried to break it

Made after the score, or named in the plan as having no vote ([output](../experiments/who/after.txt), [more](../experiments/who/break.txt)).

- **Could the test have seen something?** We planted a true share of 0.25 for the other whale. It was found in 94% of the trials.
- **Did others foretell nothing among these 144 whales anyway?** Alone they give +0.16 (-0.24 to +0.47) there, not certain. Over all three seasons, 324 whales, it is +0.28 (0.05 to 0.46) alone and -0.02 (-0.12 to +0.11) next to its own.
- **Is the own pace fresher?** Both are 40 minutes old in the middle. With both taken from one and the same earlier recording, three seasons: its own +0.75 (0.57 to 0.89), another's -0.03 (-0.15 to +0.13), which alone gives +0.37 (0.11 to 0.60).
- **Is the "other" the same whale, missed?** Only others from 25 degrees away or more: -0.07 (-0.17 to +0.06) next to its own, three seasons.
- **Each season alone:** another's +0.03 (-0.11 to 0.33) and -0.07 (-0.37 to 0.24).
- **Other limits** for a clear spacing, for one whale and for two: another's between -0.16 and +0.03, its own between +0.58 and +0.74, in five versions.
- **The nearest to a counterexample:** 0.8 to 3 hours earlier another whale adds +0.14 (-0.04 to +0.29). In 2022 it was +0.14 (-0.08 to +0.40) as well. When its own clicks are older, others may say a little more.

## What it means

- **The same within minutes and within an hour or two.** Inside one recording of nine minutes neighbours [added nothing](shared-pace-north.md) to the pace a whale just had. Now this holds over 12 to 90 minutes too, with whales that are known again.
- **Whales of one hour are alike because each carries a pace for an hour or two**, and those paces were alike before we listened. We see no whale move towards another in that time.
- **It settles a doubt.** Whether an earlier whale foretells the next one, or is only [the same whale heard twice](https://github.com/DenisSergeevitch/whales2human/pull/2135), was open. For the pace, surely different whales do foretell each other a little.
- **A warning for other work:** a forecast from a neighbour that does not know the own past of the whale will look like a discovery.

## Sizes: a pattern of 2022 that did not hold

In 2022 males of one recording were closer in size than males of the same days: 47% of pairs within 0.5 ms against 28%, more by 19 points (6 to 33). A [second frozen plan](../experiments/who/sizes-plan.md) asked it again in 2023 to 2025: 30.5% against 26.8%, more by 4 points (-4 to +12), **not confirmed** ([output](../experiments/who/sizes-test.txt)). Inside the Gulf by 9 points (-10 to +23), [not confirmed](../experiments/who/inside-sizes.txt) either.

## What it does not show

- **That whales do not listen.** An influence may have acted before the first clicks we heard, within seconds, or on something else than the pace. [Reactions to single clicks](../theories/failed/neighbour-clicks.md) were looked for elsewhere.
- **Certain names.** Of two whales with one spacing some 20 to 30% are two that agree by chance. This makes the own past look worse than it is and leaves others more room, so it does not favour our result.
- **Half of the whales** have no clear spacing and are left out.
- **Other whales.** Large males in the Gulf of Maine, most of them in 250 m of water at its entrance. Nothing about females and young, who live in lasting groups.

**What would refute it:** tagged or recognised whales whose pace moves towards that of a neighbour, beyond their own earlier pace.

[Commands](../experiments/README.md#whose-past-foretells-the-pace) · [Sources](../SOURCES.md#s-aeonp-aeon-pairs-of-whales)
