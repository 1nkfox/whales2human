# Hunting whales spread out side by side

At the surface, groups of foraging sperm whales have long been seen in ranks, spread across their direction of travel. **We find the same shape hundreds of metres down, while they click.
A neighbour is usually to the side, seldom ahead or behind.**

Owner @abarsegov, with a Claude Code agent. [#1256](https://github.com/DenisSergeevitch/whales2human/pull/1256), builds on the [shared course](shared-course.md). **Scored as planned.** Four of the seven test deployments met the [entry rule](../experiments/adeon/heading-plan.md#outcome-2026-12-22). Nearly all data come from one of them.

![Positions of neighbours around a whale whose group swims up the page. They form a band across the course.](../experiments/adeon/formation.png)

Each pair of whales is drawn once per minute, seen from both of its members. Only recordings with a group speed above 0.4 m/s are drawn.

## Result

One seafloor lander gives the position of each clicking whale and the common course of the group. For each pair we take the angle between the line that joins them and the course. The score is -1 for whales side by side, 0 for no relation and
+1 for one behind the other. The [plan](../experiments/adeon/formation-plan.md) and the code were frozen after looking at 2018-2019 only.

| | 2018-2019, exploratory | 2019-2020, plan fixed first |
| --- | --- | --- |
| Pair-minutes, station-days | 1,636 on 39 | 781 on 27 |
| Score | -0.284 (-0.443 to -0.079) | **-0.496 (-0.602 to -0.281)** |
| Same positions, random courses | -0.009, sd 0.086 | -0.026, sd 0.131. None of 500 as low |
| Closer than 600 m | -0.244 | -0.317 (-0.557 to 0.133) |
| 600 to 1,500 m | -0.271 | -0.454 (-0.651 to -0.176) |
| Beyond 1,500 m | -0.347 | -0.648 (-0.791 to -0.499) |
| Neighbours nearer to abeam than to ahead or behind, group speed above 0.4 m/s | 67% (56 to 75) | 78% (65 to 86), random courses 52% |

Intervals are 95% and resample station-days. The last row was added after the test. [Every station-day](../experiments/adeon/formation-days.csv).

## Tried to break it

- **Could one lander imitate a rank?** It places whales poorly along its line of sight and sees movement only across it. The random courses keep every position, time window and noise level. They give no rank.
- **Whales close together in direction.** Without CHB, and with pairs at least 15 degrees apart, the score is -0.574 (-0.653 to -0.396).
- **One heavy day.** Without it the score is -0.456 (-0.608 to -0.190).
- **Course seen along one axis only.** When whales surround the lander and the course is well fixed on both axes, the score is -0.437 (-0.638 to 0.114). The sign holds, the interval does not exclude 0.
- **Files of [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060).** Without its 15 files, and without CHB, the score is -0.482 (-0.608 to -0.263).
- **A change after the first look.** We removed the days on which the old and new landers recorded side by side, after scoring the first test site with them. That earlier score was -0.371 (-0.517 to -0.250).

## Where it did not show

- Of 27 station-days, 15 score below 0, ten above and two have no usable course. The ten carry 14% of the weight. The heaviest of them, 7 June 2020, scores +0.09 over 43 pair-minutes.
- The weighting by squared group speed was chosen on the 2018-2019 data. There, without weights, the score was -0.100 (-0.27 to 0.06).
- BLE gives almost all of the weight. SAV agrees on four days (-0.593, -0.851 to 0.285). WIL has five pair-minutes. CHB has three, from one recording, and scores the other way (+0.44). Its vertical is doubtful. Without CHB the score is -0.504 (-0.614 to -0.272).
- **[Bahamas, 2002](../experiments/adeon/bahamas-plan.md): unresolved.** Three whales on one course scored -0.185, which random courses reach 43% of the time. The two nearest, 1.3 km apart, were side by side (-0.95). The others, 4 to 5 km apart, were not.
  One way of joining the tracks gave -0.63. We rejected it because it glued two whales together.

## Why it matters for listeners

A whale in a rank hears its neighbours from the side. The strong beam of a usual click points forward ([Møhl et al. 2003](https://doi.org/10.1121/1.1586258)), so neighbours in a rank hear the weaker sound beside it. A whale can keep its place by ear, but the rank alone does not show that it does. It may be the simplest
way for a group to search fresh water without crossing each other's path. The next test is what happens when a gap between neighbours grows or shrinks.

Surface ranks: H. Whitehead (1989), *Canadian Journal of Zoology* 67. We know this paper from later citations and have not read it. In a short search we found no earlier measurement of ranks at depth.

[Commands](../experiments/README.md#side-by-side) · [Sources](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
