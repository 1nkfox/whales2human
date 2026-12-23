# T-2135 · Earlier whales foretell the next whale's course, instruments do not

**Whales heard 12 to 90 minutes earlier tell something about where the next one is heading. An echosounder, a thermometer and a clock at the same spot do not.** In a frozen test on two seasons the earlier whales took a further **16%** (6 to 26) off the squared error. All instruments together took off nothing (0%, -3 to +3).

**For click pace the test is undecided.** The instruments again gave nothing (+2%, 0 to +4). The earlier whales gave -25%, but the interval reaches +11%.

**This is no sign that whales listen.** Only earlier whales in a similar direction help. Whales 60 degrees away or more add nothing. That fits companions that travel together. Some may be the same whale, heard again.

Owner @abarsegov, with a Claude Code agent. [Plan](../experiments/instruments/plan.md) frozen in 1844a4c33 before the echosounder and thermometer files of the two test seasons were opened. The paces and courses had been used before for other questions. No second person has checked it.

![Change of the error of the forecast for the pace and the course of the next whale. Every instrument stays near zero. Earlier whales reach -22 percent for pace with an interval across zero, and -16 percent for course with an interval below zero.](../experiments/instruments/instruments.png)

*Seasons 2017-2018 and 2019-2020. Below zero is a better forecast than the usual value. Bars are 97.5% intervals over whole weeks.*

## Why ask

Hunting whales heard at one place within an hour or two resemble each other in [course](shared-course.md), [depth](shared-depth.md) and [click pace](https://github.com/DenisSergeevitch/whales2human/pull/1978). The strongest rival of any contact is a [shared situation](https://github.com/DenisSergeevitch/whales2human/pull/2097): the same food, the same water, the same time of day. We had always inferred it from the whales. At Hatteras and Virginia Canyons the landers carried instruments that measure part of it. This project had not used them.

## The test

| | Hatteras, 291 m deep | Virginia Canyons, 212 m deep |
| --- | --- | --- |
| Echosounder, 12 minutes of every hour | 26,177 hours, 2017 to 2020 | 21,075 hours, 2017 to 2020 |
| Used to find the rules | November 2018 to October 2019 | November 2018 to August 2019 |
| Used for the test | the seasons before and after | the seasons before and after |

- **Instruments:** strength of the echo near the bottom, in the middle and near the surface at two frequencies, its mean depth, temperature at the bottom and its change in a day, time of day. For pace also the noise and the loudness of the whale. They may even use the hour that follows.
- **Earlier whales:** the mean of all whales heard 0.2 to 1.5 hours before, 15 degrees away or more.
- Every week is foretold from the other weeks.

| Change of the squared error, 97.5% | Course, 655 whales in 64 weeks | Pace, 543 whales in 58 weeks |
| --- | --- | --- |
| All instruments | -0.2% (-2.8 to +2.9) | +1.5% (+0.2 to +3.9) |
| Earlier whales | **-16.0% (-25.7 to -5.8)** | -22.2% (-43.8 to +10.9) |
| Earlier whales beyond all instruments | **-16.0% (-26.0 to -5.5)** | -24.8% (-48.2 to +10.6) |
| Verdict of the plan | **held** | **undecided** |

2018-2019, where the rules were made, gave -10% for course and -20% for pace, and nothing for the instruments ([output](../experiments/instruments/development.txt)).

## Could the instruments have been found?

Yes. We let the pace follow the echo or the temperature, as strongly as whales an hour apart resemble each other. [The instruments then took off 33 to 38%](../experiments/instruments/planted.txt), and the earlier whales added nothing in 30 of 30 runs. The real data show the opposite.

## Tried to break it

- **Is the forecast from the instruments too simple?** A forest of 500 trees finds nothing either: course -1% (-6 to +5), pace 0% (-9 to +10). It does find a planted effect (-33 and -35%). Beyond it the earlier whales give -10% (-16 to -5) for course and -23% (-34 to -13) for pace. Made after the score, so the verdict for pace stays ([output](../experiments/instruments/trees.txt)).
- **One week?** Without any single week the gain for course is 14 to 18%. For pace it is 18 to 38%. A few weeks with one to nine whales swing it both ways.
- **Is it the same whale again?** Two whales in one recording are surely two. At 12 to 60 degrees apart they are as alike as whales an hour apart: course +0.55 and +0.78 against +0.50 and +0.66 (0 no relation, 1 the same). So the same whale is not needed. It is not excluded.
- **Does direction matter?** Yes. With earlier whales 60 degrees away or more, at most 45 minutes before, nothing is left: course -0.5% (-7 to +9), pace -1% (-3 to 0). This reading was named in the plan ([output](../experiments/instruments/after.txt)).

## What it does not show

- **Food where the whales hunt.** The echosounder sees the water above the recorder. The whales are some kilometres away, often over deeper water. A patch of squid there would escape it.
- **Currents.** Nothing here measured them. Water that carries all whales the same way remains possible.
- **Listening.** No sound of one whale was matched to a reaction of another.

**What would refute it:** an instrument nearer to the whales, such as an echosounder on a ship or a current meter, that foretells their course as well as the earlier whales do.

## What to keep

Of everything measured at this spot, an earlier whale is the best guide to the next one. For a claim that a neighbour matters, a control with a whale from the hour before is therefore stricter than one with depth of the prey layer, temperature or time of day. The [hourly table](../experiments/instruments/hours-other.csv) and the [program](../experiments/instruments/echosounder.py) are there for other questions. New source: [SADEONE](../SOURCES.md#sadeone-adeon-echosounders).
