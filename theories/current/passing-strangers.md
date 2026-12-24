# T-2496 · Do two sperm whales that merely pass near each other swim alike, as companions do?

**Undecided between company and place.** But one thing is fairly clear: **strangers swim alike too.** Two tagged whales that had been apart and came within 20 km of each other moved much the same way over the next day (**+0.59** on a scale from -1 to 1, 13 meetings). Companions at the same distances did so more (**+0.86**).

**What this changes.** When two sperm whales near each other take the same course for a day, that alone is no sign of a lasting tie between them. How much of it is the place and how much is company, these data cannot say. Nothing here tells whether one whale listens to another.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2496](https://github.com/DenisSergeevitch/whales2human/pull/2496) · 24 December 2026 · [plan, public before the score](../../experiments/passing-strangers/plan.md) · [output](../../experiments/passing-strangers/output.txt) · [checks after the score](../../experiments/passing-strangers/attack.txt)

## Why this question

[T-1929](shared-turn.md) found that whales a few kilometres apart change course in the same hour. It could not tell two explanations apart: the whales keep to each other, or something in the water, such as moving prey, moves whoever is there. Nearly all its pairs were companions, so it had no strangers to compare.

Satellite tags on 68 sperm whales in the Gulf of Mexico (2002 to 2005, 2011 and 2013) do have some. If the place does it, strangers should be as much alike as companions. If company does it, strangers should not be alike.

**The step here is about a day, not an hour,** because these tags report only a few times a day. So this speaks about the course of a day. T-1929's result by the hour stands as it was.

## Result

A pair counts when it is within 20 km. **Companions** had been that near on at least half of their shared days in the past month. **Strangers** had been so on a quarter at most, and beyond 40 km at least once. Only the past decides the class.

| | Agreement (95%) | Days | Meetings |
| --- | ---: | ---: | ---: |
| Companions, at the strangers' distances | +0.86 (+0.81 to +0.90) | 130 | 39 |
| **Strangers** | **+0.59 (+0.32 to +0.80)** | 21 | 13 |
| **Companions less strangers** | **+0.27 (+0.05 to +0.54)** | | |
| Strangers less half of companions | +0.16 (-0.10 to +0.38) | | |

- **"Company"** needed strangers at half of the companions' agreement or less. They are at two thirds.
- **"Place"** needed them to be surely above half. The interval reaches below it.
- Strangers against courses turned at random: p = .0001, a planned side test that takes each day as separate. By whole meetings it is .002 (after the score).
- In made-up data a half-and-half mixture ended undecided in 54% of tries, so this outcome fits a mixture. It does not prove one.

A second program that shares no code gives the same +0.591 and +0.857. The same agent wrote both.

## How firm is it?

**The verdict hangs on small choices.** Of twelve planned variants with a verdict, nine say undecided and three say "place": without 2003, steps shorter than 0.8 days, and time run backwards (classes from the future, 48 days of strangers, +0.67). None says "company".

**The strangers' agreement leans on few meetings.** The rows below "all" were chosen after the score, except the second.

| Strangers | Agreement (95%) | p |
| --- | ---: | ---: |
| All, days drawn again | +0.59 (+0.32 to +0.80) | .0001 |
| Without 2011 (planned) | +0.43 (0.00 to +0.74) | |
| Each meeting counts one | +0.40 (+0.01 to +0.72) | .02 |
| Each meeting counts one, without 2011 | +0.34 (-0.09 to +0.70) | .04 |
| Only the first step of each pair | +0.45 (+0.09 to +0.75) | .006 |
| Never within 20 km in the month before | +0.38 (+0.01 to +0.70) | .03 |

- **Eight of 13 meetings agree and five do not.** In 2002 all five do. In 2003 it is two of five.
- **One meeting is long.** In 2011 two groups travelled 2 to 19 km apart for six days (+0.88). I had seen those distances before the plan, which says so.

**It is not the satellites or a drift of the whole region.** Whales that are not companions agree when they start up to 40 km apart, and not beyond (after the score):

| Apart at the start | Agreement (95%) | Without 2011 |
| --- | ---: | ---: |
| 0 to 20 km | +0.58 (+0.33 to +0.73) | +0.48 |
| 20 to 40 km | +0.47 (+0.27 to +0.62) | +0.25 (0.00 to +0.53) |
| 40 to 80 km | +0.09 (-0.06 to +0.23) | +0.10 |
| 80 to 160 km | -0.07 (-0.21 to +0.08) | -0.04 |

Hunting clicks carry about [16 km](https://doi.org/10.1007/s00265-002-0548-1). Agreement at 20 to 40 km would fit something wider than earshot. It is a lead, not a result.

**The surplus of companions** stays when whole meetings are drawn again (+0.27, +0.03 to +0.70). In the seasons with the coarser tags alone it just touches zero (+0.34, 0.00 to +0.81).

## What it does not show

- **"Strangers alike" is not the same as "place".** Two groups that meet may join and keep company from the first day. Then strangers are alike for the same reason as companions. The test cannot see this, and the plan should have said so.
- **"Strangers" means apart for the past month.** They may have been companions earlier.
- **Companions can be alike in sex and age,** and so answer the same prey alike where a stranger does not.
- No sound was recorded. Tagged whales are a few of each group.
- Only 66 of the 562 near steps (12%) are of strangers.
- The 2013 companions include the one pair of [#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931), whose hourly agreement was known.

## What would settle it

Two groups tagged apart that meet, with positions every hour. If the place does it, they turn together from the first hour near each other and still do at 20 to 40 km. If they join, the likeness grows after they meet and stays when they move to other water.

## Data and replay

- Deborah Epperson (2012), [SWSS S-Tag Argos Telemetry](https://doi.org/10.15468/7pe9cx), OBIS-SEAMAP through GBIF, CC BY 4.0. Tags by Bruce Mate, Joel Ortega-Ortiz and colleagues.
- Irvine, Winsor, Follett, Mate and Palacios (2020), Movebank, CC0: [GPS](https://doi.org/10.5441/001/1.44cb3946) and [Argos](https://doi.org/10.5441/001/1.tj291471).

No source rows are included. Hashes are checked by the program. Under a minute each, `test` about eight.

```sh
D="$HOME/whales2human-inputs"   # keep the tables outside the repository
E=experiments/passing-strangers
python3 -I $E/fetch.py $D/swss.csv
python3 -I $E/passing.py counts $D/swss.csv $D/GPS.csv $D/ARGOS.csv
python3 -I $E/passing.py test   $D/swss.csv $D/GPS.csv $D/ARGOS.csv
python3 -I $E/passing.py score  $D/swss.csv $D/GPS.csv $D/ARGOS.csv
python3 -I $E/attack.py         $D/swss.csv $D/GPS.csv $D/ARGOS.csv
python3 -I $E/recount.py        $D/swss.csv $D/GPS.csv $D/ARGOS.csv
```
