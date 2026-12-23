# T-2097 · What hunting whales share lasts an hour or two

**Sperm whales that hunt near one seafloor recorder resemble each other in four ways: course, depth, click pace, and whether they are going down or up.** The likeness fades over some six hours and is gone after three days.

**So one whale tells how another will hunt.** Whales heard up to an hour and a half later, and too far away to be the same animal, still kept its course (+0.53, 0.34 to 0.74), its depth (+0.38, 0.15 to 0.63) and its pace (+0.28, 0.15 to 0.43).

**Nothing here needs listening.** Whales heard in the very same minutes are not clearly more alike than whales heard an hour apart. A place and an hour are enough to explain it.

Owner @abarsegov, with a Claude Code agent. The sharing of "down or up" is new and was a [planned test](../experiments/moves-together/plan.md). The comparison of the four was made after it and is **exploratory**. All these recordings had been used before for other questions, and most come from one site, Blake Escarpment. No second person has checked it.

![Likeness of two whales in course, depth, going down or up, and click pace. High in the same recording, somewhat lower up to 1.5 hours, near 0.1 to 0.2 up to 6 hours, zero after three days. Whales that are certainly different animals show the same.](../experiments/moves-together/hour.png)

*Seasons 2017-2018 and 2019-2020. Each point is the likeness of a whale and its partners, 0 for none, 1 for the same.*

## The planned test: going down or up

If one whale is on its way down, is another one too? We took the vertical speed of two whales in minutes no more than three apart, less what is usual at their depth. The two were at least 15 degrees apart as seen from the recorder. Every echo of a whale comes from its own bearing, so no echo can pose as the second whale.

| | Likeness | Pairs, station-days | Whales three days apart, 95% below |
| --- | --- | --- | --- |
| 2018-2019, where we found it | +0.15 (0.02 to 0.33) | 560 on 30 | +0.09 |
| **2017-2018 and 2019-2020, planned** | **+0.17 (0.07 to 0.32), held** | 946 on 45 | +0.07 |

**It held, but it does not mean that they dive together.** Replace the second whale by one from another recording, 12 to 90 minutes earlier or later, and on the same days the likeness is as high: +0.17 against +0.15, difference -0.02 (-0.11 to +0.05).

So in some hours the whales of a place tend to be heard going down, in other hours level or going up. That agrees with [starts and stops of clicking](https://github.com/DenisSergeevitch/whales2human/pull/2069), which are independent from whale to whale.

## The four side by side

Seasons 2017-2018 and 2019-2020. The last row compares the first two on the same station-days.

| Second whale from | Course | Depth | Down or up | Pace |
| --- | --- | --- | --- | --- |
| the same recording | +0.53 (0.29 to 0.83) | +0.48 (0.28 to 0.72) | +0.13 (0.01 to 0.26) | +0.46 (0.29 to 0.69) |
| 0.2 to 1.5 hours away | +0.30 (0.17 to 0.41) | +0.25 (0.12 to 0.39) | +0.17 (0.06 to 0.31) | +0.36 (0.24 to 0.49) |
| 1.5 to 6 hours away | +0.11 (0.02 to 0.20) | +0.10 (-0.04 to 0.24) | +0.12 (0.02 to 0.24) | +0.21 (0.09 to 0.37) |
| three days away or more | 0.00 | -0.03 | -0.01 | -0.02 |
| **same recording less 0.2 to 1.5 hours** | +0.05 (-0.09 to 0.21) | +0.07 (-0.06 to 0.20) | +0.06 (-0.06 to 0.19) | +0.05 (-0.05 to 0.17) |

2018-2019 gives [the same picture](../experiments/moves-together/hour-development.txt).

## The same at other places, one measure each

These recorders give no distance, so the second whale can be the first one again. All of it was seen before we asked this question.

| Whales of different recordings | Up to 1.5 or 2 hours | Up to 6 hours | Later |
| --- | --- | --- | --- |
| Course, Virginia canyons, two seasons ([#1976](https://github.com/DenisSergeevitch/whales2human/pull/1976)) | +0.27 (0.18 to 0.38), +0.38 (0.18 to 0.58) | +0.04, +0.08 | 0 after a day |
| Course, Hatteras, three seasons (#1976) | +0.35, +0.42, +0.31, all above 0 | +0.02, +0.32, +0.27 | 0 after a day in one season, some +0.2 for days in two |
| Pace, Gulf of Maine, three years ([#2022](https://github.com/DenisSergeevitch/whales2human/pull/2022)) | +0.37 (0.25 to 0.48) | +0.18 (0.07 to 0.29) | 0.00 after six hours |
| Pace, California ([#1979](https://github.com/DenisSergeevitch/whales2human/pull/1979)) | +0.58 | +0.09 (-0.14 to 0.32) | |

So an hour or two looks like a common length in both oceans. Hatteras is the exception. There a lasting current or the slope may add to it.

## What tagged whales say

There the two are certainly different animals, and near each other.

- **Pace agrees.** @AndreyBobrov ([#2003](https://github.com/DenisSergeevitch/whales2human/pull/2003)) finds that the pace of a companion goes along almost as well one hunt earlier or later (+0.36) as in the same hunt (+0.45), on six pairs.
- **Depth goes further.** Four companions in the Gulf of California hunt at more similar depths in the same dive than in the dives beside it, found by @Danikanik ([#1566](https://github.com/DenisSergeevitch/whales2human/pull/1566)). @katymyk ([#2040](https://github.com/DenisSergeevitch/whales2human/pull/2040)) puts about half of the agreement into the single dive. The rest fades within some hours.

**So "not the moment" does not hold for the depth of close companions.** Our pairs are 15 degrees apart or more, usually more than a kilometre, and miss them.

## Tried to break it

- **The same whale heard twice.** An hour later the "second" whale may be the first one again, and it surely resembles itself. So we kept only partners further away than a whale could swim at 2 m/s in the time between. The likeness an hour apart stays: course +0.53, depth +0.38, pace +0.28. Down or up gets too weak to tell, +0.09 (-0.08 to 0.24). At 2.5 m/s nothing changes.
- **Then the same moment may count a little.** Among these certain strangers, whales of the same recording are more alike than whales an hour apart by 0.15 to 0.22 in all four, but every interval includes 0, and in 2018-2019 two of the four turn round. A part of up to about 0.4 for course and depth is not ruled out. This is the open end for a listener.
- **A group that nears the recorder** could fake a common descent, because depth is worked out from the echo and the distance. With one constant distance for each whale the planned score is +0.18.
- **Single days.** Without any of the three heaviest it stays between +0.18 and +0.19.
- **Whales at the same distance** from the recorder could share an error in depth. What distance explains was taken out of depth, vertical speed and pace before the comparison.

**Turns.** Do two whales turn in the same minutes? We see no sign of it, -0.06 (-0.20 to +0.08) of their own variance on 19 station-days. The measure is blunt and a weak tie would be missed.

## Is the pace only a shared depth, or the clock?

Whales of an hour share a depth, and a deeper whale clicks faster. That alone could make them click alike. Or prey rises and sinks with the light, and the hour of the day sets the pace. We [planned a test](../experiments/moves-together/cause-plan.md) on 2018-2019 and scored it once on the two other seasons, 999 whales on 107 station-days.

| | 2018-2019 | 2017-2018 and 2019-2020, planned |
| --- | --- | --- |
| A whale's own depth and its pace, deeper is faster | -0.31 (-0.48 to -0.15) | **-0.15 (-0.28 to -0.02), held** |
| Pace of whales 0.2 to 1.5 hours apart | +0.45 (0.18 to 0.83) | +0.45 (0.33 to 0.61) |
| The same with the own depth taken out | +0.44 (0.18 to 0.79) | **+0.50 (0.36 to 0.69), held** |
| Pace of whales on other days, same time of day | 0.00 (-0.06 to 0.05) | **+0.07 (0.00 to 0.14), undecided** |
| Depth of whales on other days, same time of day | +0.03 (-0.03 to 0.08) | **-0.03 (-0.08 to 0.01), held** |

**The shared pace is not just the shared depth.** Our depths have errors. Even if only 40% of their spread were true, a shared depth would explain about +0.12 of the +0.45.

**The clock is at most a small part.** It does nothing for depth that we can see. For pace the upper end, +0.14, is just over the limit of our plan, +0.12.

## What it means for finding a listener

A forecast of a whale from its neighbours can look good only because they share the hour. **The fair rival is another whale of the same place, heard an hour earlier or later.** That whale can be known without any contact at the moment in question. We advise it as a standard control for every claim about neighbours.

## Limits

- Nearly all the weight is at Blake Escarpment. Course and pace have been tested at other sites on their own pages: [course](shared-course.md), and pace in [#1978](https://github.com/DenisSergeevitch/whales2human/pull/1978), [#1979](https://github.com/DenisSergeevitch/whales2human/pull/1979) and [#2022](https://github.com/DenisSergeevitch/whales2human/pull/2022).
- A recorder hears ascending whales badly, as they fall silent. "Down or up" is mostly down against level.
- What the hour brings is not known. For pace, hunting depth is not the main reason and the clock hardly one. Left are the prey of the hour, the kind of company, or both.
- Recordings last 5 to 9 minutes, about three an hour. Ties that need a longer view are not seen.

**What would refute it:** at another site with distances, certain strangers an hour apart that are no more alike than whales of other days.

[Replay](../experiments/README.md#an-hour-not-a-moment) · Source: [SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
