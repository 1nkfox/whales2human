# T-1976 · Whales that hunt off Cape Hatteras share a course too

At Blake Escarpment (BLE), a site east of Florida, whales that hunt at the same time [tend to swim the same way](shared-course.md). A first [planned test at four other sites](../theories/failed/shared-course-elsewhere.md) did not confirm it.
We repeated that test, not one line of its measure changed, on an earlier season that nobody had searched for whales. **This time it held: a score of +0.56** (0.22 to 0.88), where +1 means always the same way, 0 no relation and -1 opposite ways.
**Nearly all of it comes from one place, Cape Hatteras**, 730 km north of BLE.

So the common course is not a peculiarity of one recorder. It is a shared situation, and **no evidence that one whale listens to another**.

Owner @abarsegov, with a Claude Code agent. Scored once under this [plan](../experiments/adeon/far-first-plan.md). No second person has checked it.

![Four sites together: +0.06 in the first planned test and +0.56 in the second. Hatteras alone is above zero in three seasons, Virginia canyons in two.](../experiments/adeon/far-first.png)

## Result

Four recorders on the sea floor, each with four hydrophones, tell the direction of every click but not the distance. Two whales on the same side of a recorder that swim the same way drift the same way round.
Sites: Virginia canyons (VAC), Hatteras (HAT), Jacksonville (JAX) and Charleston Bump (CHB), December 2017 to November 2018. A station-day is one recorder on one date.

| Planned rule | Needed | Found | |
| --- | --- | --- | --- |
| 95% interval over station-days | above 0 | 0.22 to 0.88 | met |
| Score against strangers, whales of other days heard in the same directions | above +0.23, the level of 95% of them | +0.56, p .0005 | met |
| Station-days with a pair | at least 15 | **15** | met, with none to spare |

77 pairs of whales, 12 of 15 station-days above 0. HAT gives 71 pairs on 13 days, JAX 6 pairs on two. VAC and CHB had no pair.
One recorder, AMAR375 at VAC, stayed out by a rule of the plan: only 33% of its loud clicks fit one array shape, 80% needed. It had two whales and no pair, so this changes nothing.

Planned variations: every day counted the same +0.59 (0.22 to 0.90), without the two heaviest days +0.76, days in a row as one +0.56 (0.36 to 0.97), six wrong verticals +0.38 to +0.58. [All output](../experiments/adeon/far-first-test.txt).

## Two tests, one failed

| Planned test | Score | Pairs, station-days | Mostly from |
| --- | --- | --- | --- |
| 2018-2019 | +0.06 (-0.12 to 0.32), **failed** | 112 on 29 | VAC |
| 2017-2018 | +0.56 (0.22 to 0.88), **held** | 77 on 15 | HAT |
| Both together | +0.25 (0.06 to 0.51) | 189 on 44 | |

The two tests mostly ask different places. So the second does not overturn the first.

- **HAT** points the same way in every season: +0.62, +0.64 and +0.46, together +0.59 (0.35 to 0.82) on 31 station-days. Only the first of these is a planned test on unread recordings.
- **VAC** stays unclear: +0.04 on the days of the first test, +0.26 on all days of that season, +0.64 a year later.
- We had expected days with a common course and days without. **The data do not show such days.** Recordings of one day agree no more with each other than recordings of different days (p .43 here, .65 over all three seasons).

## Tried to break it

The first three checks came after the score.

- **One whale heard in two directions?** Then the clicks of both would keep a steady lag. They do so in 8% of cases (median), and chance gives up to 10%. Without the four pairs above chance the score is +0.59.
- **A recorder that turns?** It would move all whales at the same rate. In 36% of the pairs the rates differ by more than two errors, where 5% would be chance. At BLE whales on opposite sides drift opposite ways, which a turn cannot do. HAT has only one such pair, so we cannot repeat that check here.
- **Other animals?** The sound was recorded up to 4 kHz only, too low to tell species by pitch. But 98% of the whales at HAT click every 0.35 to 1.2 s, as sperm whales do when they search for food.
- **The Gulf Stream?** This is the strongest rival. HAT lies at its edge, in 296 m of water. We asked an ocean model, under a [plan](../experiments/adeon/far-current-plan.md) written after the score and before we read the currents.
  Whales that swim at random at 1 m/s and are carried by such currents reach +0.56 in 4.2% of draws at 50 m depth, and in 0.1% at 150 and 250 m. **By that plan the current is neither ruled out nor the main rival.**
  One more check, added afterwards, speaks against it. The current there runs the same way on most days, so it would carry whales of different days alike too. They do not swim alike (-0.03). Currents that explain both numbers appear in at most 0.3% of draws. The model ends in 2015, so it tells what is usual there and not what happened on the day.

## Weak points

- **13 of 15 station-days come from one site**, and 63 of 77 pairs from two weeks, 28 June to 5 July and 3 to 7 October 2018.
- **Whales close together in direction carry the result.** Pairs 12 to 20 degrees apart give +0.71, 20 to 30 degrees +0.49 (0.05 to 0.87), and beyond 30 degrees +0.37 (-0.33 to 0.98) from only 19 pairs.
- **Food, a slope or a plan made earlier** can give whales a common course. None of this is tested here. HAT stands on the edge of the shelf, where whales may simply follow the slope. But a fixed route would show in whales of other days, and it does not.

## What to keep

Whoever tests whether a whale's movement answers another's call has to beat the common course first, at Hatteras as at BLE. A neighbour's sounds carry its position, and with it the course of the group.

[Commands and tables](../experiments/README.md#shared-course-off-hatteras) · [Source](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) · [Ocean model](../SOURCES.md#shycom-ocean-currents-from-a-global-model)
