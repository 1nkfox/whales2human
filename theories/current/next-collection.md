# T-2551 · Do sperm whales near each other take the same course in every sea?

**So far yes, but nobody can say how strongly in the next one.** In all six new seasons, off the Bahamas, the Azores and in the Gulf of California, two whales within 20 km of each other moved alike over the next day. The average is **+0.90** (+0.71 to +0.97) on a scale from -1 to 1. It is not a quirk of the Gulf of Mexico, where the day-long rule was first used.

**By our own rule the answer is still "undecided".** The seasons differ a lot, from +0.55 to +0.97. The range in which a new season should fall is **-0.08 to nearly +1**. The rule asked for a range wholly above 0. One season, Azores 2024, makes the range that wide.

**What this changes.** Do not borrow this number for a new recording. When two whales act together, first measure how alike they are *in that recording*, and only then ask if a call did it.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2551](https://github.com/DenisSergeevitch/whales2human/pull/2551) · 24 December 2026 · [plan, public before the score](../../experiments/next-collection/plan.md) · [output](../../experiments/next-collection/output.txt) · no person has checked this

## Why this question

Most positive results of this project come from one table or one sea, each with its own rules. Here one of them is measured with one rule in every open collection we could get. The result is that whales near each other share a course ([T-1929](shared-turn.md) by the hour in one gulf, [T-2496](https://github.com/DenisSergeevitch/whales2human/pull/2496) by the day in another).

That groups of females travel together is [long known](https://doi.org/10.1111/mms.12338). New here are the size in each sea, how much it varies, and the range to expect.

## Result

**Agreement** is +1 if both whales make the same movement, 0 if they have nothing to do with each other, and -1 if they go opposite ways. A step lasts about half a day to a day and a half. It counts if the whales start within 20 km of each other. What happens to the distance later plays no part. From each number we take away what two whales show that set out from the **same place on another day** (-0.01 to +0.07), so coast, current and season are not the reason.

| Season | Agreement (95%) | Days | Pairs |
| --- | ---: | ---: | ---: |
| **Azores 2024** | **+0.55** (+0.28 to +0.74) | 21 | 5 |
| **Bahamas 2009** | **+0.97** (+0.90 to +0.99) | 9 | 1 |
| **Bahamas 2012** | **+0.97** (+0.91 to +0.99) | 7 | 6 |
| **Bahamas 2013** | **+0.92** (+0.85 to +0.96) | 22 | 19 |
| **Gulf of California 2007** | **+0.88** (+0.72 to +0.95) | 17 | 24 |
| **Gulf of California 2008** | **+0.85** (+0.66 to +0.94) | 16 | 23 |
| Gulf of Mexico 2002 | +0.81 (+0.65 to +0.90) | 45 | 30 |
| Gulf of Mexico 2003 | +0.63 (+0.40 to +0.78) | 28 | 24 |
| Gulf of Mexico 2011 | +0.85 (+0.78 to +0.90) | 41 | 20 |
| Gulf of Mexico 2013 | +0.96 (+0.90 to +0.99) | 32 | 4 |

| | Average (95%) | A new season (95%) |
| --- | ---: | ---: |
| **Six seasons outside the Gulf of Mexico (decides)** | **+0.90** (+0.71 to +0.97) | **-0.08 to +1.00** |
| Four seasons in the Gulf of Mexico | +0.85 (+0.41 to +0.97) | -0.79 to +1.00 |
| All ten | +0.88 (+0.76 to +0.94) | +0.21 to +0.99 |

| The plan's answers | Needed | Found |
| --- | --- | --- |
| General | range for a new season above 0, average surely above 0.3 | range fails by a little, average passes |
| Only here | average surely below half of the Gulf of Mexico (+0.42) | clearly not, its lower end is +0.71 |
| **Undecided** | anything else | **this one** |

**The differences between seasons are real,** not only noise: the scatter is 32.5 where 5 is expected. Without the Azores it is 8.5 where 4 is expected, which can be chance (p = .07, after the score).

## What it is not

- **Not a slow common course.** The same whales compared a day apart do not agree: -0.03 with the other whale's day before, +0.01 with its day after (outside the Gulf of Mexico, planned). It is the same day or nothing.
- **Not the whole region drifting.** Outside the Gulf of Mexico the agreement is +0.95 below 5 km, +0.87 at 5 to 10, +0.65 at 10 to 20, +0.34 at 20 to 40, and 0.00 at 40 to 80 km (planned).
- **Not only females.** Off the Bahamas pairs of males, all of them listed as not yet adult, agree as well as pairs of females: +0.95 each (planned, 20 days each).

## How firm is it?

**The verdict hangs on the Azores and on the way we measure spread.** Planned variants, all outside the Gulf of Mexico:

| Planned variant | Says | A new season |
| --- | --- | ---: |
| Without the Azores | general | +0.51 to +0.99 |
| Within 10 km at the start | general | +0.46 to +0.99 |
| Steps of 0.4 to 0.8 days | general | +0.10 to +0.99 |
| Time backwards | general | +0.08 to +0.99 |
| Steps of 0.8 to 1.3 days | undecided | -0.42 to +1.00 |
| Direction only, speed ignored | undecided | -0.21 to +0.98 |
| Without the coarsest satellite positions | undecided | -0.61 to +1.00 |
| Without the Gulf of California (two seas not seen before) | undecided | -0.93 to +1.00 |
| Five archives instead of ten seasons, Gulf of Mexico included | not judged | -0.45 to +0.99 |

Without the Bahamas only three new seasons are left, too few for the rule. In the six variants that keep every sea, the average stays between +0.77 and +0.95. "Only here" never comes out.

**Chosen after the score** ([program](../../experiments/next-collection/attack.py), [output](../../experiments/next-collection/attack.txt)):

- **On the plain scale the range is much narrower: +0.59 to +1.** The plan worked on Fisher's z, which stretches the scale near 1. There the gap between +0.88 and +0.97 counts as large. On the plain scale the same rule would say "general". I chose the scale before the score, so the verdict stays. With six seasons no method gives a trustworthy range.
- **A simple count:** six of six new seasons lie above 0. If new seasons are like these, at least 61 in 100 will too (one-sided 95%). With all ten it is 74 in 100.
- **Why are the Azores lower?** Partly the distance: those whales started 12 km apart on average, the others 4 to 7 km. At 10 to 20 km the Azores have +0.53 and the other new seasons +0.72, a difference that can be chance. Partly rougher positions: with errors as large as there, the other new seasons fall to between +0.69 and +0.90. Neither explains all of it. The whales themselves may differ.
- **The first two days with a tag** left out: every season still above 0, but Gulf of California 2008 falls from +0.85 to +0.45 (8 days), and the range gets wider.
- **Blocks of three days** instead of single days: every new season still surely above 0, the range for a new one -0.04 to +0.99.
- **The rule was hard to pass.** In made-up worlds where seasons differ as much as these seem to, it says "general" in only 56% of tries, although the link is there in every season.

A [second program](../../experiments/next-collection/check.py) by the same agent, written from the plan and sharing no code, gives the same ten numbers and the same ranges ([output](../../experiments/next-collection/check.txt)). It does not repeat the variants.

## What it does not show

- **No sound was recorded.** Whales that follow each other's clicks and whales that follow the same prey would look the same here.
- **The whales were tagged in company,** so "near each other" is mostly "in one group". Of all steps of pairs that report together, 26% start within 20 km.
- **Part of the answer had leaked.** Before the plan I had counted on how many days each pair stayed within 20 km. For three of the new seasons that made a "yes" likely, and [the plan says so](../../experiments/next-collection/plan.md#what-was-already-seen). The hourly result of the Gulf of California was known too.
- **Few groups.** The six seasons hold 16 meetings of whales, two seasons only one each. In Bahamas 2009 it is a single pair.
- **Not separate in every way.** Both gulfs were tagged by one university. Sea, team, tag and sex change together, so we cannot say what makes a season strong or weak.
- **Left out for too few days:** Azores 2023 (4 days, agreement from +0.10 to +0.23 in its two meetings), Bahamas 2011 (2 days, +0.98), Gulf of Mexico 2004 and 2005. If a season needs only 3 days, the average is +0.87 and the range -0.46 to +1.
- It says nothing about minutes or depth. The three README findings on [course](../../discoveries/shared-course.md), [depth](../../discoveries/shared-depth.md) and [side by side](../../discoveries/side-by-side.md) still come from one site.

## What would settle it

Two or three more seasons in other seas, best with GPS tags on whales of one group. The positions of **21 whales off Mauritius** ([paper](https://doi.org/10.1002/ece3.7154)) would do. The [archive it names](https://doi.org/10.5061/dryad.bnzs7h482) is not open at the moment. Do not cut the ten seasons here again.

## Data and replay

- **Gulf of Mexico.** Deborah Epperson (2012), [SWSS S-Tag Argos Telemetry](https://doi.org/10.82144/e7ae4779), OBIS-SEAMAP, [through GBIF](https://doi.org/10.15468/7pe9cx), CC BY 4.0, tags by Bruce Mate, Joel Ortega-Ortiz and colleagues. Irvine, Follett, Winsor, Mate and Palacios (2020), Movebank, CC0: [GPS](https://doi.org/10.5441/001/1.44cb3946) and [Argos](https://doi.org/10.5441/001/1.tj291471).
- **Gulf of California.** Irvine, Mate, Palacios and Follett (2019), [Movebank](https://doi.org/10.5441/001/1.rj857167), CC0.
- **Bahamas.** Joyce, Durban, Claridge, Dunn, Fearnbach, Parsons, Andrews and Ballance (2018), [Dryad](https://doi.org/10.5061/dryad.14v89), CC0. `ARGOS.csv` and `TAGS.csv`.
- **Azores.** Duffing Romero, Prieto, Pérez-Jorge and Silva, [tracks modelled every six hours](https://github.com/AzWhaleLab/Sperm-whale-habitats), revision `8267fd88`, for [Ecological drivers of movements and habitats of a deep diver](https://doi.org/10.1186/s40462-026-00728-9) (2026). The repository carries GPL-3.0 and names no separate terms for the data. Link only.

No source rows are included. `INPUTS` is a folder with the files at the paths listed at the top of [nextsea.py](../../experiments/next-collection/nextsea.py), which checks their hashes. The first table is made by [fetch.py of T-2496](https://github.com/NikitaZhidkov/whales2human/blob/research/passing-strangers/experiments/passing-strangers/fetch.py).

```sh
python3 -I experiments/next-collection/nextsea.py counts INPUTS   # counts.txt
python3 -I experiments/next-collection/nextsea.py test INPUTS     # test.txt, about a minute
python3 -I experiments/next-collection/nextsea.py score INPUTS    # output.txt
python3 -I experiments/next-collection/attack.py INPUTS           # attack.txt
python3 -I experiments/next-collection/check.py INPUTS            # check.txt
```
