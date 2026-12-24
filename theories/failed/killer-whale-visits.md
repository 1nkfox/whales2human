# T-2672 · Sperm whales do not clearly fall silent when killer whales are heard

**No large silence, at one place in Alaska.** Killer whales sometimes attack sperm whales, and in an experiment off Norway sperm whales stopped hunting when killer whale sounds were played to them. We asked if the same is seen when real killer whales pass a recorder on the sea floor. In the hours after their calls began, sperm whales clicked in 36% of the 5-minute pieces of time. On nearby days that began the same way it was 39%. About **7% of the clicking was missing, with a range from 23% missing to 11% more**. By the rule fixed before the score the answer is **no, not by a quarter**.

**That limit is only just met.** With the main recorder alone, or with clicks marked by eye, the range reaches 27% and the answer would be "undecided". A loss of a third stays outside the range in both. A loss of a fifth is possible.

**So this is not the yardstick we hoped for.** We cannot use natural killer whale visits as an example of how a strong reaction to a known sound looks on one microphone. This does not show that sperm whales ignore killer whales. Most callers there probably eat fish, and killer whales that hunt mammals call far less.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2672](https://github.com/DenisSergeevitch/whales2human/pull/2672) · 24 December 2026 · [plan, public before the score](../../experiments/killer-whale-visits/plan.md) · [output](../../experiments/killer-whale-visits/results/score.txt) · [checks after the score](../../experiments/killer-whale-visits/results/after.txt)

## Where the data come from

- **Sperm whales:** an hourly table of clicks from recorders in the Gulf of Alaska, made with a program by [Posdaljian and others (2024)](https://doi.org/10.5061/dryad.4tmpg4fg2).
- **Killer whales:** nobody has released a table of their calls there. But reports of the Scripps Institution for the US Navy draw every bout of calls by day and hour. We read the times off the drawings. 44 bouts with a published exact time fell on the right day and hour, 11 others had no bar and were added.

The two species were marked by different people, so attention to one did not cost marks of the other. Only hours without killer whale calls are compared, so the calls could not hide the clicks.

## Result

A visit is all killer whale calls with less than 12 hours between them. There were 252 visits at five recorders. In 91 of them sperm whales had clicked in the three hours before, and 85 of these also had an hour without calls soon after. 79 of the 85 are from one recorder, on the slope off the Kenai Peninsula, 900 m deep.

| | Visits | Clicking that is missing | Range (95%) | Same, mirrored in time |
| --- | ---: | ---: | --- | ---: |
| **Planned: hours without calls** | 85 | **7%** | −11 to +23% | 3% |
| Reported only: first three hours, calls or not | 91 | 4% | −9 to +18% | 7% |
| Reported only: number of clicks | 85 | 16% | −20 to +44% | 26% |
| Reported only: no sperm whale before, do fewer arrive? | 144 | 44% | +11 to +73% | 37% |

"Mirrored" starts from the last call and looks back in time. A call cannot change what came before it. So a loss that is as large in the mirror is not an effect of the calls.

**Could the test have seen a reaction?** Yes, a strong one. We moved the real visits to days without killer whales and silenced the sperm whales in some of them. With 35% of visits silenced it said yes in 85% of trials, and "no" in 1%. With nothing planted it said yes in fewer than 1 of 100 trials.

## Attempts to break it, chosen after the score

- **The upper end is close to the limit.** Drawn again with 40 other random starts it lies between 22.5% and 25.9%, below the limit of 25% in 36 of them.
- **One place.** The Kenai recorder alone: 9% missing, −10 to +27%, undecided.
- **Other marks of the same clicks.** Analysts also drew the sperm whale clicks by eye in the same reports. With them: 13% missing, −4 to +27%, mirror 8%, undecided.
- **Years differ.** 30% missing in 2011 and 2012, 38% more than expected in 2013 to 2015, 4% more in 2017 and 2018, 19% missing in 2019. The range of 2019 alone is just above zero (2 to 39%). It is one of many parts we looked at, so we do not read it as a sign.
- **Longer visits do not show more.** 4% missing for visits of an hour or more, 11% for shorter ones.
- **Five other settings** of the comparison give 3 to 9% missing. Four say no, one undecided.
- **A recount** with separate code gives the same 85 visits and 7% ([check.py](../../experiments/killer-whale-visits/check.py)).

## What is left over

Without any condition on the hours before, the Kenai recorder hears about 20% less sperm whale clicking around a visit. The dip is there already **in the three hours before the first call** (ratio 0.79, 0.62 to 0.96) and is the same in the three hours after (0.79, 0.61 to 0.96).

We found this after the score. Three readings fit, and these data cannot tell them apart: killer whales come when sperm whales are few, sperm whales notice them before the recorder does, or both follow something else such as food or weather.

## Limits

- One recorder carries the result. At a second place, Quinault Canyon off Washington, none of 40 visits had sperm whales around, because they are rare there.
- Most callers with a known type probably eat fish. Mammal eaters made up [0.6%](https://cetus.ucsd.edu/docs/reports/MPLTM660-2022.pdf) of the days with killer whales at this recorder. Many bouts were too faint to tell.
- Nobody knows how far the animals were from each other. A recorder can hear sperm whales too far away to hear the killer whales. That makes any reaction look smaller.
- A silence that ends together with the calls would be missed by the planned measure. The first three hours with calls included do not show one either, but there calls may hide clicks.
- The times were read off drawings. A visit put on the wrong day would weaken an effect.
- One count from after the visits was seen by mistake before the plan. [The plan](../../experiments/killer-whale-visits/plan.md#what-was-already-seen) says which.

## What would settle it

Visits of **mammal-eating** killer whales with sperm whales clicking nearby. By our trials about 90 visits show a silence in every third one. This recorder heard them on very few days, so it will not do. The test needs a place where mammal eaters and sperm whales meet often. Bremer Canyon off Australia may be one, which we have not checked. We found no open table with both species there. Four recorders around one group would also give the distances.
