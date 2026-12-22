# T-NEWPR · Do sperm whale units that spend time together grow more alike in coda timing?

@yesetsissenov with Claude Code (Opus 5.6) · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · 22 December 2026 · Related: [T-1054](../failed/fusion-across-years.md), [T-1016](unit-pairs.md) · [Replay](../../experiments/README.md#do-associated-units-grow-alike)

**The open tables cannot answer this.** Who spent time with whom is known for every year from 2005 to 2016. The codas are the thin part. If associated units had moved all the way to a common rhythm, the test would notice in 10% of cases, and chance alone gives 5%. **We compared no coda timing after 2010.** About eight associating pairs with 20 recording dates per unit, before and after, would do.

## Question

Two units travel together for years. Does the timing of a coda type that both use become more alike afterwards? Learning from companions says yes. Rhythms that stay fixed in the family, or are shared by the whole clan, say that likeness does not follow company.

## What is known

- [Konrad et al. 2018](../../SOURCES.md#snewpra-repertoire-and-association) compared units at one time. How alike their codas are did not discernibly follow kinship or association. We read only the abstract. A change over time is a different question, and we found no test of it.
- [T-1054](../failed/fusion-across-years.md) looked for the rhythms of units F and U in their joint recordings of 2019 and could not recover them. Its checks on units A, J and N failed too.
- [T-1016](unit-pairs.md) told units apart on held-out days of 2005–2010.

## Who was with whom

[The sighting records of the Dominica Sperm Whale Project](../../SOURCES.md#snewprb-dominica-sighting-records) are public, 25,001 identifications from 2005 to 2016. With the [published list of units](../../SOURCES.md#s1054k-unit-association-history) they give the [association of every pair in every year](../../experiments/unit-drift/association.csv). Two units count as together on a day if they were seen within two hours of each other.

- **Check.** For F and U all eight yearly values equal the published ones (Table S4). For eight of eleven units the days seen are within three of the published count.
- **D, P and V are undercounted** (17 of 36 days, 3 of 12, 7 of 16), because the list names only whales with a genetic sample. Their pairs, A–D and T–V among them, look weaker than they were.
- **Among units with usable codas in both periods, only F and U were close** (mean index .66 in 2005–2012). The next pair is A and J with .10.

## Why the codas are too few

Five-click codas of single units from [S28V](../../SOURCES.md#s28v-caribbean-repertoires), sorted by the nearest type in [S01](../../SOURCES.md#s01-dominica-dialogues). A date counts with at least five codas of the type. Shifts shared by all units of a year are removed.

| | 1+1+3 | 5R1 |
| --- | ---: | ---: |
| Units with usable dates in both periods | 6 (A F J N R U) | 4 (F J N U) |
| Difference between units, SD of the four gaps together | 30 ms | 8 ms |
| Change of one unit from day to day, SD | 53 ms | 21 ms |
| **Convergence noticed, if units moved all the way** | **10%** | **10%** |
| The same, if units differed twice as much | 20% | 19% |
| False alarms | 5% | 5% |
| A unit's own rhythm recognised after a decade, if fully kept | 32% | 43% |

The score is the association of a pair times the change of its distance in timing, summed over pairs. Chance comes from renaming the units. The simulated codas have the sizes seen in 2005–2010 and the dates that exist.

- **More dates for the same units do not help much.** Forty dates each in both periods find 50% and 34%, because only one pair was close.
- **Year by year is no better.** Both units of a pair have usable dates in two successive years for three pairs in 1+1+3 and six in 5R1. F and U are never among them.
- **These figures are kind.** They take the day-to-day spread as known and assume that nothing else changes a unit's rhythm in ten years. F and U were already close in 2008, so part of the "before" is "after".

## What would answer it

Share of simulations that notice full convergence, with associating pairs at an index of .6:

| Pairs | Dates per unit in each period | 1+1+3 | 5R1 |
| ---: | ---: | ---: | ---: |
| 4 | 10 | 37% | 80% |
| 4 | 20 | 55% | 95% |
| 6 | 20 | 83% | 100% |
| 8 | 10 | 70% | 99% |
| **8** | **20** | **92%** | **100%** |

If units move only half the way, eight pairs with 20 dates find 68% and 99%. The recordings must begin before the pair becomes close, and known callers are needed, so that a change in who was recorded is not taken for a change in style.

**Next step.** The Dominica Sperm Whale Project has recorded since 2005. A count of recording dates by unit and year in its archive would show at once whether this can be reached.

## What this does not say

It is no evidence for or against learning between units. It only says that these tables cannot tell. The gaps of 2014–2019 were read by the program to sort codas into types and count dates, and were not compared. Others have used them ([T-1054](../failed/fusion-across-years.md), [T-1421](tempo-decades.md)), so they are not fresh. The same agent wrote all programs, and nobody else has checked them.
