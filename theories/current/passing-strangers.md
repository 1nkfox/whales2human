# T-2496 · Do two sperm whales that merely pass near each other swim alike, as companions do?

**Undecided.** Companions within 20 km of each other moved much the same way over the next day (**+0.86** on a scale from -1 to 1). Whales that had been **mostly apart** in the past month did so less (**+0.59**, 13 meetings). That is too much to say that only company does it, and too uncertain to say that the place does.

**Strangers probably swim alike too,** but this leans on one six-day meeting in 2011. Without it the agreement is +0.43 (0.00 to +0.74), and by direction alone it is not clear at all.

**What this changes.** When two sperm whales near each other take the same course for a day, that alone does not prove a lasting tie. Strangers often do it as well, though less than companions. Nothing here tells whether one whale listens to another.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2496](https://github.com/DenisSergeevitch/whales2human/pull/2496) · 24 December 2026 · [plan, public before the score](../../experiments/passing-strangers/plan.md) · [output](../../experiments/passing-strangers/output.txt) · [replay](../../experiments/README.md#t-2496-passing-strangers) · corrected after a review, [see below](#corrected-after-the-review)

## Why this question

[T-1929](shared-turn.md) found that whales a few kilometres apart change course in the same hour. It could not tell two explanations apart: the whales keep to each other (**company**), or something in the water, such as moving prey, moves whoever is there (**place**). Nearly all its pairs were companions, so it had no strangers to compare.

Satellite tags on 68 sperm whales in the Gulf of Mexico (2002 to 2005, 2011 and 2013) do have some. If the place does it, strangers should be as much alike as companions. If company does it, strangers should not be alike.

**The step here is about a day, not an hour,** because these tags report only a few times a day. T-1929's result by the hour stands as it was.

## Result

A pair counts when it is within 20 km. **Companions** had been that near on at least half of their shared days in the past month. **Strangers** had been so on a quarter at most, and beyond 40 km at least once. So "stranger" means *mostly apart*, not *never met*: in 43 of the 66 steps the two had been within 20 km on some day of that month.

| | Agreement (95%) | Steps | Days | Meetings |
| --- | ---: | ---: | ---: | ---: |
| Companions, at the strangers' distances | +0.86 (+0.81 to +0.90) | 401 | 130 | 39 |
| **Strangers** | **+0.59 (+0.32 to +0.80)** | 66 | 21 | 13 |
| **Companions less strangers** | **+0.27 (+0.05 to +0.54)** | | | |
| Strangers less half of companions | +0.16 (-0.10 to +0.38) | | | |

- **"Company"** needed strangers at half of the companions' agreement or less. They are at two thirds.
- **"Place"** needed them to be surely above half. The interval reaches below it.
- In plain terms: the two courses were at most 30 degrees apart in 52% of strangers' steps and in 75% of companions'.
- Strangers against courses turned at random: p = .0001, a planned side test that takes each day as separate. By whole meetings it is .002 (after the score).
- In made-up data a half-and-half mixture ended undecided in 54% of tries. So this outcome fits a mixture, but does not prove one.

## How firm is it?

**The verdict hangs on small choices.** Of 13 planned variants, nine say undecided, three "place" and one "company".

| Planned variant | Says | Strangers | Companions |
| --- | --- | ---: | ---: |
| Without 2003 | place | +0.74 | +0.85 |
| Steps shorter than 0.8 days | place | +0.73 | +0.81 |
| Time run backwards | place | +0.67 | +0.86 |
| **Direction only, speed ignored** | **company** | +0.38 (+0.08 to +0.66) | +0.78 (+0.69 to +0.87) |
| The nine others | undecided | +0.33 to +0.69 | +0.42 to +0.93 |

Backwards, "strangers" are often companions about to part (at least 24 of 91 steps), so that variant is no real support for "place". Leaving out any one meeting, or any one whale but one, keeps the verdict undecided. Without whale 2805719 of 2003 it is "place".

**The strangers' agreement leans on few meetings.** All rows but the first two were chosen after the score.

| Strangers | Agreement (95%) | p |
| --- | ---: | ---: |
| All, days drawn again | +0.59 (+0.32 to +0.80) | .0001 |
| Without 2011 (planned) | +0.43 (0.00 to +0.74) | |
| Each meeting counts one | +0.40 (+0.01 to +0.72) | .02 |
| Each meeting counts one, without 2011 | +0.34 (-0.09 to +0.70) | .04 |
| Direction only, without 2011 | +0.16 (-0.13 to +0.46) | .14 |
| Without the known reunion of 2002 | +0.56 (+0.04 to +0.79) | .008 |
| Never seen within 20 km before (24 steps, 8 meetings) | +0.65 (+0.24 to +0.82) | .002 |
| The same without 2011 (15 steps, 7 meetings) | +0.58 (+0.04 to +0.87) | .01 |

- **Eight of 13 meetings are above zero, one of them barely (+0.09), and five are below.** In 2002 all five are above. In 2003 it is two of five.
- **One meeting is long.** In 2011 two groups travelled 2 to 19 km apart for six days (+0.88). I had seen those distances before the plan, which says so.
- **One meeting is a reunion of companions.** The [project's own report](https://espis.boem.gov/final%20reports/4444.pdf) (page 164) says that whale 2505655 stayed 46 days with a family group it calls unit A, moved up to 368 km away, and met it again some weeks later. That second meeting, six steps from 4 to 7 September 2002, counts here as one of strangers. Without it the verdict is still undecided.
- **In favour of the headline:** pairs never seen near each other before agree no less. So it does not rest on old company only. "Never seen" covers only the days on which both tags reported.

**It is not the satellites or a drift of the whole region.** Those would also reach strangers farther apart, and nothing is seen there (after the score):

| Strangers, apart at the start | Agreement (95%) | Without 2011 |
| --- | ---: | ---: |
| 0 to 20 km | +0.59 (+0.23 to +0.79) | +0.43 (+0.03 to +0.73) |
| 20 to 40 km | +0.31 (0.00 to +0.55) | +0.16 (-0.09 to +0.47) |
| 40 to 80 km | +0.08 (-0.11 to +0.24) | +0.12 (-0.11 to +0.35) |
| 80 to 160 km | -0.04 (-0.18 to +0.12) | 0.00 (-0.20 to +0.22) |

**The surplus of companions** stays when whole meetings are drawn again (+0.27, +0.03 to +0.70). In the seasons with the coarser tags alone it just touches zero (+0.34, 0.00 to +0.81).

**Three rules were left to the program.** The plan does not say which whale of a pair is "the first" (the earlier name), whether "1 day before" is by the clock or by date (the clock), and how a day's weight joins the weight for distance (inside each distance band). A reviewer tried the other readings of the first two: strangers +0.55 to +0.57 instead of +0.59, always undecided.

## What it does not show

- **"Strangers alike" is not the same as "place".** Two groups that meet may join and keep company from the first day. Then strangers are alike for the same reason as companions. The test cannot see this, and the plan should have said so.
- **"Strangers" means mostly apart for the past month.** Of the 29 pairs, 15 had been within 20 km at some time before their first step as strangers.
- **Companions can be alike in sex and age,** and so answer the same prey alike where a stranger does not. The report lists the sex of many of these whales. We did not use it.
- No sound was recorded. Tagged whales are a few of each group.
- Only 66 of the 562 near steps (12%) are of strangers.
- The 2013 companions include the one pair of [#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931), whose hourly agreement was known.

## What would settle it

Two groups tagged apart that meet, with positions every hour. If the place does it, they turn together from the first hour near each other. If they join, the likeness grows after they meet and stays when they move to other water.

## Corrected after the review

24 December 2026. A second agent of the same model recounted everything from the plan's text ([program](../../experiments/passing-strangers/check.py), [output](../../experiments/passing-strangers/check.txt)). It got +0.591 and +0.854 and the same verdict. It also found faults in the first version of this page. I checked each with [another program](../../experiments/passing-strangers/followup.py) ([output](../../experiments/passing-strangers/followup.txt)). The plan, the score and the earlier outputs are unchanged.

| The first version said | Now |
| --- | --- |
| No planned variant says "company" | Direction only does. The program had printed it without a verdict, and the page left it out. |
| A shared course is "no sign" of a lasting tie | It is no proof. Companions agree more, so it is a weak sign. |
| That strangers swim alike is "fairly clear" | Probable. It leans on 2011. |
| Whales that are not companions agree at 20 to 40 km (+0.47), perhaps beyond earshot | **Withdrawn.** Half of those steps were of in-between pairs, most of them near each other on a quarter to half of their days (+0.62). Strangers alone show +0.31, and +0.16 without 2011. |
| Strangers "had been apart" | Mostly apart. One meeting is a known reunion. |

One more fault: for starts beyond 20 km, the search for strangers tied through a third whale looked only at companions who were themselves that far apart. At 20 to 40 km it missed six of 55 steps. Mended, that planned variant is still undecided (+0.32 against +0.42). The table above uses the mended search. The main result is not touched.

No person has checked this work.

## Data and replay

- Deborah Epperson (2012), [SWSS S-Tag Argos Telemetry](https://doi.org/10.82144/e7ae4779), OBIS-SEAMAP, read [through GBIF](https://doi.org/10.15468/7pe9cx), CC BY 4.0. Tags by Bruce Mate, Joel Ortega-Ortiz and colleagues.
- Irvine, Follett, Winsor, Mate and Palacios (2020), Movebank, CC0: [GPS](https://doi.org/10.5441/001/1.44cb3946) and [Argos](https://doi.org/10.5441/001/1.tj291471).
- Jochens, Biggs and colleagues (2008), [Synthesis Report](https://espis.boem.gov/final%20reports/4444.pdf) of the Sperm Whale Seismic Study, OCS Study MMS 2008-006: the family groups, the reunion, and the rule that two positions at most 2.5 hours apart count as one moment (page 160).

Full credits and checksums: [S2496G](../../SOURCES.md#s2496g-satellite-tagged-whales-of-the-gulf-of-mexico). No source rows are included. [Commands and expected results](../../experiments/README.md#t-2496-passing-strangers).
