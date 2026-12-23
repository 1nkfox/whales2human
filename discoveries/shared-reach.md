# NEW · Hunting whales kilometres apart are as alike as close neighbours

**Two sperm whales that hunt 3 km apart or more go the same way and click at a similar pace, no less than two within 1.5 km.** This held in a frozen test on two seasons at one site. In all three seasons together the likeness in click pace is +0.28 for close whales and +0.30 for far ones, difference -0.02 (-0.17 to +0.14).

**So what they share is not a matter of close company.** It covers at least 3 km around one recorder. That fits one big group spread out over kilometres, or water and prey that all of them meet. It does not fit whales that match only their nearest neighbour.

**A whale's clicks therefore tell about whales far away too.** Sperm whales can hear each other over such distances, so this does not rule out contact. It shows none either.

Owner @abarsegov, with a Claude Code agent. [Plan](../experiments/moves-together/reach-plan.md) frozen in 46ad075bb before any likeness was sorted by distance in the two test seasons. The seasons had been used before for other questions. No second person has checked it.

![Likeness of course and of click pace by the distance between two whales of one recording. It does not fall with distance. Whales of other days show none at any distance.](../experiments/moves-together/reach.png)

## The test

A seafloor lander tells the direction and the distance of every whale. We took two whales of one recording, at least 15 degrees apart, so they are certainly two. Likeness is 0 for none and about 1 for the same.

| 97.5% intervals, 2017-2018 and 2019-2020 | Closer than 1.5 km | 3 km apart or more | Near less far |
| --- | --- | --- | --- |
| Course | +0.47 (+0.18 to +0.74), 199 pairs | **+0.96 (+0.24 to +1.76)**, 214 pairs | -0.50 (-1.32 to +0.26) |
| Click pace | +0.36 (+0.15 to +0.67), 323 pairs | **+0.41 (+0.15 to +0.92)**, 419 pairs | -0.05 (-0.46 to +0.25) |

| Prediction | Verdict |
| --- | --- |
| Whales 3 km apart are alike in course and in pace | **Held for both** |
| Closer whales are not more alike | **As predicted: none shown.** For course the test could not have seen a moderate difference |

2018-2019, where the plan was made, gave the same: pace +0.18 near and +0.21 far ([output](../experiments/moves-together/reach-development.txt), [test](../experiments/moves-together/reach-test.txt)). Whales of other days at the same distances give -0.04 to +0.01.

**The test can see closeness.** With a likeness [planted in close whales only](../experiments/moves-together/reach-planted.txt), pace gives near less far +0.45 (+0.14 to +0.82).

## Tried to break it

[Output](../experiments/moves-together/reach-after.txt), made after the score, 95% intervals.

- **Wrong distances?** If both ranges were a third too long, pairs that are still 3 km apart give +0.48 (+0.09 to +1.18) for pace. For course only 49 pairs are left, +0.81 (-0.33 to +2.20), too few.
- **One day?** Without any single station-day the far whales stay at +0.75 to +1.15 for course and +0.30 to +0.48 for pace.
- **Only whales in one direction?** No. Far pairs 60 degrees apart or more give +0.99 (+0.35 to +1.67) and +0.32 (+0.13 to +0.66).
- **The last point disagrees with our [test at Hatteras and Virginia Canyons](https://github.com/abarsegov/whales2human/blob/claude/whales-or-instruments/discoveries/whales-or-instruments.md).** There whales 60 degrees away, up to 45 minutes earlier, added nothing to a forecast. Those landers give no distances and stand in shallow water, where whales pass on one side.

## Depth, for the record

Depth was left out, because it is measured together with distance. But we checked whether the [shared depth](shared-depth.md) could be an error that goes with the place. We replaced both whales of a pair by whales of other days [at the same places](../experiments/moves-together/place.txt), same range and same bearing.

| Season | Real pairs | Strangers at the same places | Difference |
| --- | --- | --- | --- |
| 2017-2018 | +0.24 | 0.00 | **+0.25 (+0.14 to +0.66)** |
| 2018-2019 | +0.39 | +0.02 | **+0.38 (+0.19 to +0.57)** |
| 2019-2020 | +0.23 | +0.20 | +0.03 (-0.16 to +0.34) |

The place does not explain the shared depth in two seasons. In 2019-2020 nothing certain is left, as [@yesetsissenov's check of the range](shared-depth.md#is-it-only-the-range) had shown.

## What it does not show

- **Other sites.** Nearly all pairs come from Blake Escarpment, 850 to 900 m deep.
- **How far it goes.** Beyond 5 km there are few pairs and rough distances.
- **Very close companions.** Whales less than 15 degrees apart are left out.
- **Why.** One group and one patch of prey look the same here.

**What would refute it:** another site with distances where whales 3 km apart are no more alike than whales of other days.

[Commands](../experiments/README.md#how-far-apart-whales-are-still-alike) · [Sources](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
