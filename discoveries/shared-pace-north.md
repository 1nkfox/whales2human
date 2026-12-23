# T-2022 · In the Gulf of Maine, too, whales heard within hours share a click pace

At the entrance to the Gulf of Maine we heard sperm whales for three years. **Whales heard together clicked at a similar pace in every year**: +0.39, +0.26 and +0.36, on a scale where 1 is always the same pace and 0 no relation. Each year was a planned test, and each held. The rule had been fixed on recorders 1,000 km and more to the south.

**The pace is all they share there.** They showed no common course in any year. And a whale's neighbours do not tell what it does next:

- The pace a whale just had is the better guide. Adding its neighbours did not improve the forecast in any year.
- When one whale speeds up or slows down, its neighbours do not (+0.03, -0.08 to 0.13).

So the likeness belongs to the place and the hour. The same food would explain it. **It is no evidence that whales listen to each other.**

Owner @abarsegov, with a Claude Code agent. No second person has checked it.

![Likeness of two whales in 2022, 2023, 2024 to 2025 and all years. Click pace lies between 0.26 and 0.39, always above zero. Course lies between 0 and 0.16 and never clearly above zero.](../experiments/aeon/years.png)

## The tests

AEON is a network of seafloor recorders with four hydrophones, which tell the direction of every click. @yesetsissenov [brought it into this project](https://github.com/DenisSergeevitch/whales2human/pull/1675). All programs and settings are those of the work on ADEON, the network before it: [shared pace](shared-pace.md) and [shared course](shared-course.md). The number of whales in the recording is taken out of the pace, because [off California](https://github.com/DenisSergeevitch/whales2human/pull/1979) it explained much of the likeness. The intervals draw whole weeks.

| Northeast Channel | Shared pace | Shared course | Neighbours added to the own pace |
| --- | --- | --- | --- |
| 2023, [first plan](../experiments/aeon/plan.md) | **+0.26 (0.15 to 0.40)** | +0.01 (-0.14 to 0.24) | -11% (-20 to +1) |
| 2022, [second plan](../experiments/aeon/sides-plan.md) | **+0.39 (0.26 to 0.53)** | +0.16 (-0.01 to 0.36) | -4% (-15 to +6) |
| 2024 to 2025, [last recorder](../experiments/aeon/sides-plan.md#the-last-recorder) | **+0.36 (0.16 to 0.51)** | 0.00 (-0.16 to 0.15) | -11% (-27 to +3) |
| All three, no vote | +0.35 (0.26 to 0.44), 850 pairs | +0.07 (-0.03 to 0.20), 1,050 pairs | |

- Whales of other days score as high as the pace in 0.05% of draws, each year.
- In 2022 and in 2024 to 2025 the vote was on whales less than 90 degrees apart: +0.41 (0.23 to 0.59, with 12 pairs of a second site) and +0.37 (0.12 to 0.58). The table shows all pairs, by the rule of the first plan.
- The last column is squared error removed. A minus means more error.

**No verdict elsewhere.** The Wilmington recorder of 2021 gave 14 recordings with two whales and the second AEON site 36. We had judged the supply by clicks, not by whales.

## A lead that fell

In 2023 only whales on the same side of the recorder were alike, not those on opposite sides. That would have ruled out noise, season and time of day as the cause. We wrote a plan and tested it twice on other years. **It failed twice**: near minus far +0.26 (-0.01 to 0.55), then +0.05 (-0.26 to 0.31). In the last year whales on opposite sides were alike too, +0.31 (0.12 to 0.49). By the rule of the plan we drop it, also for the older recordings where it had shown. All three years pooled give +0.26 (0.10 to 0.42), but they contain the year in which we found it.

## Tried to break it

All after the scores, three years together. [Output](../experiments/aeon/after.txt), [check for echoes](../experiments/aeon/twins.txt).

- **Only the same day?** Whales of one recording score 0.05 more than whales of the same day in other recordings (-0.03 to 0.14). Being heard together adds nothing we can see, as @siriusfreak found for [the first recorders](shared-pace.md#tried-to-break-it).
- **How long?** Up to 1.5 hours apart +0.42, 1.5 to 6 hours +0.23, later the same day +0.02.
- **Noise and loudness?** They matter. With both, the number of whales and the time of day taken out **+0.21 (0.13 to 0.29)** is left.
- **One whale counted twice?** Without pairs that look like an echo or a split train +0.36, only whales 20 degrees apart or more +0.30 (0.19 to 0.41).
- **Pilot whales?** They click faster. Only pairs in which both are slower than 0.45 s: +0.29 (0.19 to 0.40).

## Weak points

- One place. Whales may come back within a year and between years.
- **Course is a weaker test here.** Far whales drift slowly past a recorder, 0.22 degrees a minute in the middle, against 0.5 to 0.9 at Vacapes. We [planted a common course](../experiments/aeon/plant.txt) to see what it would score. In half of the recordings it would give +0.25 to +0.31, outside our interval. In a third +0.17 to +0.21, which we cannot exclude.
- In 2024 to 2025 all whales were near the horizon and the usual fit of the array failed. We used [one that needs only the horizon](../experiments/aeon/flat.py). On the other recorders it gives the same bearings within a degree. We chose it after the first test of the two sides had just missed, so that year is judged alone.
- Species was told by pitch and rhythm, not seen.

[Commands and tables](../experiments/README.md#click-pace-in-the-gulf-of-maine) · [Source](../SOURCES.md#s-aeonp-aeon-pairs-of-whales)
