# T-NEWPR · Do sperm whale units that spend time together grow more alike in coda timing?

@yesetsissenov with Claude Code (Opus 5.6) · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · 22 December 2026 · Related: [T-1054](../failed/fusion-across-years.md), [T-1016](unit-pairs.md) · [Replay](../../experiments/README.md#do-associated-units-grow-alike)

**The open tables cannot answer this.** Who spent time with whom can be read from open sighting records of 2005–2016. The codas are the thin part. If associated units had moved all the way to a common rhythm, the test would notice in 9% (type 1+1+3) or 10% (5R1) of simulations, and chance alone gives 5%. **We compared no coda timing after 2010.** About eight associating pairs with 20 recording dates per unit, before and after, would do.

## Question

Two units travel together for years. Does the timing of a coda type that both use become more alike afterwards? Learning from companions says yes. Rhythms that stay fixed in the family, or are shared by the whole clan, say that likeness does not follow company.

## What is known

- [Konrad et al. 2018](../../SOURCES.md#snewpra-repertoire-and-association) compared units at one time. How alike their codas are did not discernibly follow kinship or association. **We read only the abstract**, not the paper. A change over time is a different question. We found no test of it, but our search was short.
- Two related papers we know by title only: [Gero et al. 2015](https://doi.org/10.1016/j.anbehav.2015.01.008) on lasting bonds between these units, and [Rendell and Whitehead 2005](https://doi.org/10.1016/j.anbehav.2005.03.001) on stable coda use over time.
- [Konrad et al. 2018b](../../SOURCES.md#s1054k-unit-association-history) already described how F and U came together, and call it a merger of two units. They were also the most closely related pair, so likeness between them would not separate learning from kinship.
- [T-1054](../failed/fusion-across-years.md) looked for the rhythms of units F and U in their joint recordings of 2019 and could not recover them. Its checks on units A, J and N failed too.
- [T-1016](unit-pairs.md) told units apart on held-out days of 2005–2010.

## Who was with whom

[The sighting records of the Dominica Sperm Whale Project](../../SOURCES.md#snewprb-dominica-sighting-records) are public (CC0), 25,001 identifications from 2005 to 2016, none in 2013. For 10,028 of them the whale has no unit in the list, and they are left out. With the [published list of units](../../SOURCES.md#s1054k-unit-association-history) they give the [association of every pair in every year](../../experiments/unit-drift/association.csv). The index is the one of Konrad et al. 2018b: two units count as together on a day if they were seen within two hours of each other, and days together are divided by the mean number of days each was seen.

- **Check.** For F and U all eight yearly values equal the published ones (Table S4). For eight of eleven units the days seen are within three of the published count.
- **D, P and V are undercounted** (17 of 36 days, 3 of 12, 7 of 16), probably because the list names only whales of the genetic study. Their pairs, A–D and T–V among them, look weaker than they were.
- **Among units with usable codas in both periods, only F and U were close** (mean index .66 in 2005–2012). The next pair is A and J with .11.

## Why the codas are too few

Five-click codas of single units from [S28V](../../SOURCES.md#s28v-caribbean-repertoires), sorted by the nearest type in [S01](../../SOURCES.md#s01-dominica-dialogues). A date counts with at least five codas of the type. Shifts shared by all units of a year are removed.

| | 1+1+3 | 5R1 |
| --- | ---: | ---: |
| Units with usable dates in both periods | 6 (A F J N R U) | 4 (F J N U) |
| Difference between units, SD of the four gaps together | 30 ms | 8 ms |
| Change of one unit from day to day, SD | 53 ms | 21 ms |
| **Convergence noticed, if units moved all the way** | **9%** | **10%** |
| The same, if units differed twice as much | 20% | 19% |
| False alarms | 5% | 5% |
| A unit's own rhythm recognised after a decade, if fully kept | 32% | 43% |

The score is the association of a pair times the change of its distance in timing, summed over pairs. Gaps are scaled by their day-to-day spread, and the distance that noise alone adds is taken off. Chance comes from renaming the units. "All the way" means that F and U end with the same rhythm, and pairs with a lower index move less. We picked this score from five on simulated codas. The simulated codas have the sizes seen in 2005–2010 and the dates that exist.

- **F has no late date of its own.** All its five-click codas after 2010 come from two dates, and on both F was recorded together with U. One encounter would stand on both sides of the comparison. Without such dates, F and U cannot be tested at all. The simulation leaves this out.
- **The unit differences are uncertain.** Within a year, units differ in 5R1 (p .006) but not demonstrably in 1+1+3 (p .40).
- **More dates for the same units do not help much.** Forty dates each in both periods find 47% and 36%, because only one pair was close and there are few units to rename.
- **Year by year is no better.** Both units of a pair have usable dates in two successive years for three pairs in 1+1+3 and six in 5R1. F and U are never among them.
- **These figures are kind.** They take the day-to-day spread as known and assume that nothing else changes a unit's rhythm in ten years. F and U were already close in 2008, so part of the "before" is "after".

## What would answer it

Share of simulations that notice full convergence, with associating pairs at an index of .6:

| Pairs | Dates per unit in each period | 1+1+3 | 5R1 |
| ---: | ---: | ---: | ---: |
| 4 | 10 | 41% | 84% |
| 4 | 20 | 59% | 96% |
| 6 | 20 | 84% | 100% |
| 8 | 10 | 74% | 100% |
| **8** | **20** | **94%** | **100%** |

If units move only half the way, eight pairs with 20 dates find 73% and 100%. The high figures for 5R1 rest on units differing mostly where days differ little, which we know from 35 unit-dates only. If differences and noise were spread evenly over the four gaps, eight pairs with 20 dates would find 99% (1+1+3) and 82% (5R1), and four pairs with 20 dates only 43% in 5R1.

Dominica alone may not hold eight such pairs. Of the twelve listed units, three pairs reach an index of .3 over all years: F–U .74, A–D .49 and R–S .32. The recordings must begin before the pair becomes close, and known callers are needed, so that a change in who was recorded is not taken for a change in style.

**Next step.** The Dominica Sperm Whale Project has recorded since 2005. A count of recording dates by unit and year in its archive would show at once whether this can be reached.

## What this does not say

It is no evidence for or against learning between units. It only says that these tables cannot tell. The gaps of 2014–2019 were read by the program to drop copies, sort codas into types and count dates. No unit was compared with another, and no timing was set against association. Others have used them ([T-1054](../failed/fusion-across-years.md), [T-1421](tempo-decades.md)), so they are not fresh. An [earlier note](https://github.com/yesetsissenov/whales2human/commit/d571d4596315f45f3cd3cb4dab1ccb31f989653d) on this branch said that association was open for F and U only. That was wrong, and this page replaces it. A second agent of the same owner rebuilt the association table and the simulations with its own program and got 9% and 10%. Nobody else has checked them.
