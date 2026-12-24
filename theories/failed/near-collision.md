# T-2655 · A hunting sperm whale dodges when its click and a neighbour's nearly collide

**No sign of it.** Hunting sperm whales click about twice a second and listen for echoes. If a neighbour's click arrives at nearly the same moment, a whale could put its next click a little later to keep the two apart. On eight days with two whales tagged at once they did not. A delay of 30 ms after each near-collision, about 6% of the usual gap, would almost surely have shown. So would 20 ms, and probably 15 ms.

**This holds if the whale heard its neighbour for at least part of the time.** Nobody knows how far apart these whales were. A small dodge *away* from the arriving click, later or sooner depending on which came first, would have been missed.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2655](https://github.com/DenisSergeevitch/whales2human/pull/2655) · 24 December 2026 · [plan, public before the score](../../experiments/near-collision/plan.md) · [output](../../experiments/near-collision/score.txt) · [replay](../../experiments/near-collision/README.md) · source [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)

## Why ask again

Several tests found no steady push from a neighbour's clicks above 3 to 4 ms: [T-429](next-click.md) on these same tags, [T-1171](../current/side-by-side.md) on a towed array. They fit one smooth wave around the neighbour's rhythm. Only 5.5% of the clicks here (15,536 of 283,851, by one assumed delay) lie within 15 ms of an arrival, so a dodge at those clicks alone almost vanishes in the wave.

| Planted dodge | Seen by T-429's score | Seen by this test |
| --- | ---: | ---: |
| 30 ms, when clicks come within 15 ms | 4 of 40 | **39 of 40** |
| 50 ms, within 15 ms | 28 of 40 | 40 of 40 |
| 80 ms, within 40 ms | 40 of 40 | 20 of 20 |

The last row is about what [free-tailed bats](https://doi.org/10.3389/fphys.2013.00140) do. **So a dodge like a bat's was already excluded by T-429. New here is the smaller, narrower one.** The first column was measured after the score. The plan had 0 of 5 from a shorter trial.

## Result

For each click we took the change from the last gap to the next, and asked whether these changes agree among clicks that stand at the same delay from a neighbour's click. Chance is the same pair with one clock wrong by 2 to 20 minutes (216 clocks). Scores are in standard deviations of wrong clocks, averaged over dates.

| | Real pairs | Needed | p |
| --- | ---: | ---: | ---: |
| **Change of the gap ("step")** | **−0.18** | about +0.5 | **.81** |
| The same without using the listed time of the click ("skip") | +0.44 | | .037 |
| Change *before* the click, the mirror in time | −0.05 | | .52 |

**How often would a planted dodge score as low as the real whales?** The plan says "no dodge" if 30 ms does so in at most 5 of 100.

| Planted, always later | As low as the real pairs |
| --- | ---: |
| 15 ms | 3 of 100 |
| 20 ms | 0 of 100 |
| **30 ms** | **0 of 100** |
| 50 ms | 0 of 100 |

**Verdict by the rule fixed before the score: no dodge of 30 ms.** By the same rule 15 ms is excluded too, but only just.

**The skip row is not a hint we follow.** It served only as a guard against faulty lists. It leans upward even when the clock is slightly wrong and pace still matches (p = .09 against such clocks), and it loses its p without 29 April 2014 or Norway. A real dodge moves the step score more, and that is at chance.

## Each date

| Date | Step score | p alone |
| --- | ---: | ---: |
| 29 April 2014, Dominica | +0.46 | .24 |
| 2 March 2015, Dominica | −1.56 | .99 |
| 19 March 2015, Dominica | +0.23 | .23 |
| 31 March 2015, Dominica | −0.63 | .80 |
| 1 April 2015, Dominica | −0.06 | .51 |
| 20 May 2018, Dominica | +0.84 | .09 |
| 29 August 2019, Norway, a sonar experiment | −0.78 | .86 |
| 3 August 2021, Azores | +0.08 | .45 |

Without any one date p stays between .47 and .91. [10 September 2003](../../experiments/near-collision/extra.txt) in the Mediterranean, never scored click by click before, gives +0.01 (p = .47). Its clock is weak, so it was kept out of the verdict and tells little.

## Trying to break the "no"

All chosen after the score, 60 made-up data sets a row ([output](../../experiments/near-collision/after.txt), [more](../../experiments/near-collision/more.txt)).

| If in truth … | It would score as low as the real pairs in |
| --- | ---: |
| 30 or 50 ms, but the neighbour is heard only half of the time | 0 and 0 of 60 |
| 50 ms, heard a quarter of the time | 0 of 60 |
| 80 ms within 40 ms, heard a tenth of the time | 0 of 60 |
| The whale foresees the collision and shifts before it, 30 or 50 ms | 0 and 0 of 60 |
| Each whale dodges or not by the toss of a coin, 30 or 50 ms | 0 and 0 of 60 |
| 50 ms, but only in half of the near-collisions | 0 of 60 |
| 50 ms away from the arrival, to either side | 0 of 60 |
| **30 ms away from the arrival, to either side** | **18 of 60, not excluded** |

- **The closest minutes.** We leave out 30 s around clicks that both lists hold, because one whale's clicks may be written down for both. With 5 s instead, the step score is still −0.18 (p = .79).
- **A second program**, written from the plan without shared code, gives the same scores on every date to two decimals. The same agent wrote both.

## What this does not show

- **Not that whales do not hear each other.** They may hear and carry on. An overlap at one click in twenty may simply cost them little, which we did not test.
- **Not a dodge of 30 ms or less to either side,** nor one in rare moments or at very short distance only.
- **No new animals.** All eight dates were used before, six are from Dominica.
- **It rests on T-429's clocks.** An error of 9 to 17 s would hide everything. T-429 checked three of its pairs at one time of day only.
- A tag list can miss a click. We planted missing and misplaced clicks, and they do not make a false yes. We did not plant them together with a dodge.

**What would reopen it:** two tagged whales with sound, so that each arrival and the distance are measured, and the closest minutes can be kept.

Data: Tiago A. Marques and the tag teams, S429C, no licence stated, link only. Clocks and filters: @lazarevtill's [T-429](next-click.md).
