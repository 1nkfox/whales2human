# [NEW] · Whales that hunt together click at a similar pace

A hunting sperm whale clicks once every half second to second. **Whales heard at the same time keep a similar pace.** On a scale where 1 means always the same pace and 0 as different as whales of other days, they score **+0.49** in recordings kept for the tests (0.28 to 0.65), exactly as in the recordings where we found it.
In company two whales typically differ by 10%, whales of different days by 18%.

**The likeness lasts for hours, not days. Body length, as far as the clicks show it, does not explain all of it.** So the clicks of one whale tell roughly how another nearby will click, but this is a shared situation and **no evidence that they listen to each other**.

**One of three planned tests did not confirm it**, the first and main one, at Blake Escarpment. The other two, at four other sites, did.

Owner @abarsegov, with a Claude Code agent. Scored under this [plan](../experiments/adeon/pace-plan.md). No second person has checked it.

![Likeness of pace by the time between two whales. About 0.5 in the same recording, 0.4 to 0.5 up to 1.5 hours, 0.2 to 0.3 up to 6 hours, near zero after a day, alike in both sets of recordings.](../experiments/adeon/pace.png)

## The tests

Recorders on the sea floor of the western Atlantic tell the direction of every click. A whale is a steady train of clicks from one direction, its pace the median interval. We compare two whales heard together for two minutes or more, at least 12 degrees apart. Every station-day, one recorder on one date, counts once.

| Recordings | Score | Pairs, station-days | Whales of other days, 95% below | |
| --- | --- | --- | --- | --- |
| 2018-2020, six recorders, where we found it | +0.49 (0.37 to 0.60) | 3,372 on 113 | +0.09 | |
| **Test 1.** Blake Escarpment 2017-2018 | +0.24 (**-0.17** to 0.60) | 1,693 on 31 | +0.19 | **not confirmed** |
| **Test 2.** Hatteras and Jacksonville 2017-2018 | +0.63 (0.21 to 0.88) | 54 on 15 | -0.03 | held |
| **Test 3.** Savannah Deep and Wilmington 2017-2019 | +0.59 (0.36 to 0.76) | 160 on 30 | +0.01 | held |
| All three tests together, no vote | +0.49 (0.28 to 0.65) | 1,907 on 76 | -0.05 | |

Test 3 was added after we had seen the first two, with the same code and rule and a promise to add no fourth. We had counted its pairs but not looked at a pace.

**Forecast.** The planned forecast took a whale's pace in the second half of a recording from its neighbours in the first half. In test 1 it **failed**: 29% more squared error than the mean of the season. In test 3 it removed 33% (13 to 48), in test 2 the interval is too wide to tell. The plan gave only test 1 a vote. Beyond the whale's own pace in the first half the neighbours added nothing certain in any test.

## Tried to break it

All of this came after the scores. [Output](../experiments/adeon/pace-after.txt).

- **One whale counted twice?** An echo follows its whale with a steady delay, and a train split in two makes one steady train again. Both occur in about 1% of pairs, as often as after one whale's clicks are shifted by 37 s. Without them the score is +0.50.
- **Noise, loudness, number of whales in the recording, time of day or year?** Each taken out alone leaves +0.36 to +0.48. Missed clicks matter most in both sets and leave +0.36 and +0.39.
- **Why did test 1 fail?** Ten of its 31 station-days hold a single pair, and each counts as much as a day with 727. The same recordings counted by a stricter program that also knows depth give +0.37 (0.18 to 0.56). This was found afterwards and does not turn the verdict.
- **Whales with company against lone ones.** A whale with no other in the recording clicks 7 to 8% more slowly, averaged over days. An early version of our measure mixed the two and gave +0.62. Now only whales with company are compared.

## Where it may come from

- **Similar size.** [Tested](#is-it-size) under a plan of its own. Measured length does not explain all of it. Errors in that measure leave some room.
- **The same food.** At Blake Escarpment whales within 75 m of depth of each other are most alike, +0.58 in 2018-2020 and +0.57 in 2017-2018. More than 200 m apart in depth it is +0.34 and +0.28. The usual pace at each depth is taken out. Size alone would not do this, unless whales of one size also keep to one depth.
- **Listening.** Neighbours of the same moment tell a little more than whales heard 1 to 24 hours before (weight 0.37 and 0.31, both above 0). But within a recording their slow changes of pace [do not go together](../theories/failed/neighbour-clicks.md), r +0.002 (-0.015 to 0.018), and a weak coupling would have shown there. So they share a level and do not follow each other from minute to minute.

Food and listening are not separated yet.

## Is it size?

In the Gulf of Mexico larger whales click more slowly ([Solsona-Berga et al. 2022](https://doi.org/10.1002/rse2.278)). Companies of young males and families of females would then differ in pace. Inside families size did [not matter](../theories/failed/size-pace.md).
Each click is a series of pulses, and their spacing grows with the body ([Gordon 1991](https://doi.org/10.1111/j.1469-7998.1991.tb04807.x), [Growcott et al. 2011](https://doi.org/10.1121/1.3578455)). We read it from the same recordings where it was clear, and took from the pace all that a curve in length can take. [Plan](../experiments/adeon/length-plan.md), frozen before any length outside Blake Escarpment was computed.

| | Blake Escarpment 2018-2020, looked at first | Other sites 2018-2020, planned test |
| --- | --- | --- |
| Pairs, station-days | 615 on 48 | 140 on 46 |
| Likeness of pace | +0.44 (0.29 to 0.58) | +0.39 (0.13 to 0.60) |
| **Likeness of pace, length taken out** | +0.31 (0.13 to 0.47) | **+0.37 (0.11 to 0.60), rule met** |
| Likeness of length | +0.46 (0.28 to 0.63) | +0.29 (-0.03 to 0.61), **not confirmed** |
| Click interval when the spacing is 10% longer | +2.2% (1.6 to 2.9) | +0.3% (-1.8 to 3.0), **not confirmed** |

- At Blake Escarpment whales of one company are of similar length, and longer whales click more slowly. Neither was confirmed at the other sites, where most whales are longer (middle spacing 4.05 against 3.07 ms).
- The spacing there does not go with a whale's angle, distance or depth, so it is no reflection from the sea floor.
- **What an imperfect measure leaves open.** Errors in length make size look weaker than it is. Size could carry the whole likeness if no more than 45% of the spread in our measured length were true at Blake Escarpment, or 20% at the other sites. Two halves of a whale's clicks agree within 0.08 ms, but a wrong peak would repeat in both.
- At the other sites measured length told almost nothing about pace. Taking it out could change little there, so that test alone is a weak trial of size.
- The spacing is clear for 38% of the whales at Blake Escarpment. The others may differ.

## Weak points

- The same whales may return in several recordings of a day. The interval is therefore taken over station-days, but days in a row are not independent either.
- In the test recordings whales on opposite sides of the recorder, 90 to 180 degrees apart, are not alike (+0.04, -0.24 to 0.35). In the first set they are (+0.32, 0.13 to 0.48). They may belong to different companies.
- Species was told by pitch and rhythm, not seen.

## What to keep

Anyone who tests whether one whale answers another by its click pace has to beat the common pace of the company first, as with [course](shared-course.md) and [depth](shared-depth.md).

[Commands and tables](../experiments/README.md#shared-click-pace) · [Checks of the length](../experiments/adeon/length-after.txt) · [Source](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
