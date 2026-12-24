# T-2632 · Does a sperm whale mother lose the company of the other adults when a calf is born?

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2632](https://github.com/DenisSergeevitch/whales2human/pull/2632) · 24 December 2026 · [Plan, public before the score](../../experiments/newborn-company/plan.md) · [Replay](#replay)

**Not in the five families we could test.** At nine births the mother was seen with another adult about as often as before, compared with the rest of her family on the same days: **+0.05 on a scale from 0 to 1 (90% range −0.06 to +0.15)**. The published drop, −0.31 in our measure, is ruled out as a rule for these families. A small loss is not.

**The published claim rests on two mothers of one family, and one of the two drops comes from how time was cut.** With the two-hour periods that the paper names, Mysterio's company does not fall (1.06 → 1.14). Pinchy's does.

There is no sound in this table. Nothing about codas follows.

## Why ask

The best way to see whether whales act on each other is to watch what changes when one of them is gone or new. A birth is such an event. [Gero, Gordon and Whitehead 2013](https://doi.org/10.1098/rspb.2013.1113) wrote that mothers "showed sharp drops" in company in the first year of a new calf. Later work repeats it for mothers in general ([2019](https://doi.org/10.1093/beheco/ary143), [2023](https://doi.org/10.1007/978-3-031-35651-3_19)). It comes from Pinchy and Mysterio, both of family F.

## What we compared

Researchers off Dominica photographed named whales from 2005 to 2016 ([S1645B](../../SOURCES.md#s1645b-dominica-sighting-records)). They noted how many adults lay together, within about 40 m. For each mother we took the share of her groups at the surface that held another adult. From it we took away the same share for the other adults of her family **on the same day**. So the boat, the weather, the season and the state of the family cancel out. Then we compared the first season of the calf with her other years.

| Family | Mother | First season | Days then / in other years | Change beyond the others | Her own share with company, then / other years |
| --- | --- | --- | ---: | ---: | ---: |
| A | Atwood | 2010 | 7 / 26 | −0.12 | .45 / .61 |
| A | Oryx | 2010 | 8 / 8 | −0.02 | .43 / .20 |
| A | Lady Oracle | 2016 | 15 / 19 | +0.19 | .57 / .48 |
| J | Jocasta | 2010 | 11 / 35 | +0.04 | .38 / .36 |
| J | Sophocles | 2016 | 5 / 28 | +0.28 | .15 / .30 |
| N | 5739 | 2010 | 6 / 9 | +0.02 | .27 / .54 |
| R | Raucous | 2015 | 12 / 13 | +0.03 | .31 / .44 |
| R | Rita | 2015 | 10 / 13 | +0.25 | .44 / .36 |
| T | Tina | 2010 | 14 / 8 | −0.11 | .40 / .44 |
| **Mean, one family one vote** | | | | **+0.05 (−0.06 to +0.15)** | |
| F, the published family, not in the test | Mysterio | 2006 | 5 / 68 | −0.17 | .46 / .50 |
| F | Pinchy | 2008 | 11 / 76 | −0.45 | .05 / .48 |

**Verdict by the plan: NOT AS IN F.** The whole range lies above −0.20.

**Could the test have seen it?** With other whales as stand-ins and a drop of −0.31 planted, the rule finds it in 90% of tries. With nothing planted it gives a false "less" in 5.1%. A drop of −0.10 would be found in only 23%, so **a small loss stays open**.

## Planned checks

| Check | Change (90% range) | Reading |
| --- | ---: | --- |
| Only groups in which she was photographed diving | +0.01 (−0.09 to +0.11) | the same. One birth has too few days |
| Number of other adults, not yes or no | +0.05 (−0.12 to +0.22) | the same |
| Groups without a mature male | +0.07 (−0.03 to +0.17) | the same |
| Each family left out in turn | +0.02 to +0.09 | the same in all five |
| Only groups without a calf | −0.03 (−0.26 to +0.20) | undecided, 5 births in 4 families |
| Last season before the birth | +0.11 (−0.34 to +0.56) | undecided, mostly 2 to 4 days per mother |

## Trying to break it

All of this was chosen **after the score**. [Program](../../experiments/newborn-company/after.py), [output](../../experiments/newborn-company/after.txt).

- **The mother against herself alone**, without the others: −0.07 (−0.18 to +0.05). Again no drop as in F.
- **The others are the odd ones.** Against themselves, the other adults of these families had *less* company in the same seasons: −0.20 (−0.36 to −0.05). We did not plan to look at this, so it is a lead only. If it is real, the comparison with the others makes a mother look better than she fares. The row above does not have that weakness and still excludes −0.31.
- **Two births have a second possible mother.** With Rounder for Aurora the mean is +0.02, still "not as in F". With 5699 in family T it is +0.09 and the rule would say "more". So "more company after a birth" cannot be excluded either.
- **Fewer years.** Only years before the birth: −0.09 (−0.33 to +0.15). Only the last season before it: +0.01 (−0.38 to +0.40). Both are undecided. The answer needs the years after the birth as well.
- **The paper's own index at the new births is undecided:** −0.20 beyond the others (−0.98 to +0.58, 7 births in 3 families, two-hour periods). It swings too much from season to season.
- **Are the two drops in F unusual?** 3 of 54 whale-seasons of other whales fell by as much as Pinchy, 16 by as much as Mysterio. Two drawn together do so in 6%.
- **A second program**, sharing no code with the first, gives the same nine numbers and the same range.

## What the published figure shows

We rebuilt Figure 2a of the paper from the open photographs. Its index adds up, over all members of the family, the share of time spent in the same group. The paper says that time was cut into **two-hour periods**. The 25 points of 2005 to 2009 fit whole **days** instead (mean distance 0.01, against 0.29 with two hours). The five points of 2010 fit two hours (0.002, against 0.86 by day).

| Season before → season with the newborn | Figure | By day | By two hours |
| --- | ---: | ---: | ---: |
| Mysterio, 2005 → 2006 | 1.87 → 1.05 | 1.87 → 1.05 | **1.06 → 1.14** |
| Pinchy, 2007 → 2008 | 1.75 → 0.68 | 1.75 → 0.64 | 1.24 → 0.67 |

- By day, a pair counts as together if it shared one group at any time that day. That happens more easily when the boat photographs more groups per day: 3.2 per whale in 2005, 1.6 in 2006. This fits Mysterio's drop.
- **Pinchy's drop is real in the photographs.** In 2008 she was hardly ever seen with another adult. Other members of F also fell that season, but less.
- Our rebuilt values take photographs of every quality, because only that fits the figure. The text says quality 3 or better. With those alone, by two hours, Pinchy goes 0.69 → 0.67 and Mysterio 1.01 → 1.02, calves included.
- This is our reading of a figure. We have not asked the authors and may be missing a step. It concerns Figure 2a only. The main point of the paper, that calves are at the centre of the family, is not touched.

## Limits

- **Five families, nine births, one island.** Five births are from one season, 2010.
- Company here means lying close together at the surface. Whales keep in touch by sound over kilometres.
- The table does not say when a calf was born. "First season" means that its family was counted one or two years earlier without it.
- We picked births because the other events are too few. An adult vanishes from a family that is then followed for 20 days or more in **three** families (A, F, J). Mature males arrive 31 times with a field day on both sides. If a loss moves company as unevenly as one whale's seasons do (spread 0.28), finding a change of 0.31 in four tries of five takes about 7 families with one loss each, and a change of 0.10 about 50.

## Next step

The Dominica archive goes on after 2016. The lead that is worth a planned test there is the other one: after a birth, do the **other** adults of a family spend less time together?

## Replay

Standard library only. [Checksums](../../experiments/newborn-company/inputs.sha256). Files: [photographs](https://zenodo.org/records/4937636), [families](https://zenodo.org/records/4932377), both CC0.

```sh
cd experiments/newborn-company
python3 -I company.py PHOTOS.xlsx FAMILIES.xlsx counts      # who qualifies
python3 -I company.py PHOTOS.xlsx FAMILIES.xlsx blind       # false alarms and power, 10 s
python3 -I company.py PHOTOS.xlsx FAMILIES.xlsx synthetic   # invented company, 100 s
python3 -I company.py PHOTOS.xlsx FAMILIES.xlsx score       # +0.047 (-0.058 to +0.151), NOT AS IN F
python3 -I after.py PHOTOS.xlsx FAMILIES.xlsx               # checks after the score
python3 -I recount.py PHOTOS.xlsx                           # second program, main row
```

The points of Figure 2a are typed into `after.py`. We read them off [the author's copy](http://whitelab.biology.dal.ca/hw/Gero_et_al_2013_PRSB.pdf) (SHA-256 `f891120a09196d5dbfaf1b174c219c8ccfa233a2cf723d56fec5e35ccdd433f6`) with [figure.py](../../experiments/newborn-company/figure.py).
