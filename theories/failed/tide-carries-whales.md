# T-1977 · A regular tide carries hunting whales on their common course

**Ruled out as the main cause.** At Blake Escarpment (BLE) whales that hunt at the same time [tend to swim the same way](../../discoveries/shared-course.md). A current could do that without any whale minding another.
The main tide of this coast turns every 12.42 hours, on the clock, for months. If it carried the whales, whales of different days would swim alike at the same phase of the tide. They do not.

Owner @abarsegov, with a Claude Code agent. The question came from @yesetsissenov. Rules fixed in a [plan](../../experiments/adeon/tide-plan.md) before the two test seasons were scored by the tide. The recordings had been used for the common course before.

## Result

Shared velocity in m²/s² per component. A tide that carries all whales would give the same value in the second and third column.

| Season | Whales at the same time | Whales of different days, by phase of the tide | Strongest tide still allowed | Half of the shared velocity, the planned limit |
| --- | --- | --- | --- | --- |
| 2019-2020, test | +0.173 | -0.012 | below 0.04 | 0.087 |
| 2017-2018, test | +0.422 | +0.017 | below 0.12 | 0.211 |
| 2018-2019, development | +0.166 | -0.006 | below 0.03 | |

Both test seasons pass, with 44 and 40 station-days. The limits leave a tide wrongly excluded in 5% of cases. By the letter of the plan the first limit is 0.01, because the value happened to fall below 0. We made it more careful after the score and count such values as 0.

**The method can see a tide.** We gave every day of the development season a random shift in time and planted a tide of 0.09, half of the shared velocity there. It came back as +0.03 to +0.16 in 90% of draws. Without a tide 90% lie between -0.01 and +0.02.

Of four weaker tides none stands out in both seasons. The largest value is +0.10 for the daily tide K1 in 2017-2018 (p .01, one of ten looks), and -0.01 in 2019-2020. That period cannot be told from habits that follow the sun.

## A second prediction failed

In the development season the common course seemed to swing within a visit: whales 12.4 hours apart swam alike (+0.137), whales 6.2 hours apart did not (-0.032). We predicted the same difference for the test seasons. It is **-0.012** (-0.153 to 0.079) instead of +0.170, from 12 runs of days. The swing was chance, or belongs to that season.

## What stays open

- **Tides inside the ocean** can lose their phase within days, and this test would miss them. The second prediction looked for them and found none, but it is weak.
- **Slow currents** and those made by wind were compared with an ocean model in [#1522](https://github.com/DenisSergeevitch/whales2human/pull/1522). They are far too weak in 2017-2018 and unlikely in 2019-2020.
- **Food or a slope that all whales follow** is untouched. A common course is still a shared situation and no evidence that one whale listens to another.

[Commands](../../experiments/README.md#a-tide-instead-of-whales) · [Scores](../../experiments/adeon/tide-score.txt), [careful limits](../../experiments/adeon/tide-careful.txt), [hours apart](../../experiments/adeon/tide-lags.txt) · [Source](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
