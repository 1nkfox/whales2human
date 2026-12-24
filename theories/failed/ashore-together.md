# T-2707 · Sperm whales follow each other ashore within days

**Not found.** When a sperm whale is found on a beach, another one is hardly more likely to be found on a different beach, 50 to 300 km away, within the next ten days. The tables of five countries hold 19 such pairs, and chance gives 15.3 (*p* = .18). Large baleen whales, which mostly live alone, show the same small surplus.

**What this rules out, and what it does not.**

- One more stranding for every 25, within ten days, would rarely look as weak as this. One for every 33, or a rarer following, could easily have been missed.
- **A following spread over a month would almost always have been missed.** After the score we saw a hint of bunching over weeks. It is a lead and no finding ([below](#a-hint-over-weeks-seen-only-after-the-score)).

No sound is involved here. The question was only whether whales that are no longer side by side still share a course or a trouble.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2707](https://github.com/DenisSergeevitch/whales2human/pull/2707) · 24 December 2026 · [plan, public before the score](../../experiments/ashore-together/plan.md) · [score](../../experiments/ashore-together/output.txt) · [checks after the score](../../experiments/ashore-together/check.txt) · [what could be missed](../../experiments/ashore-together/missed.txt)

## The question

Sperm whales are known to come ashore in series. [Smeenk and Evans (2018)](https://zodion.nl/sites/default/files/publications/Lutra%2061%281%29_Smeenk%20%26%20Evans_2018.pdf) list such winters around the North Sea, and [Pierce and others (2018)](https://zodion.nl/sites/default/files/publications/Lutra%2061%281%29_Pierce%20et%20al_2018.pdf) show that years with strandings come in runs. In Ireland [two females](https://doi.org/10.1002/ece3.70056) were found within a day of each other in 2022, in a similar state of decay. We found no count of whether separate strandings lie *days* apart more often than chance. We may have missed one. The idea of counting pairs that are near in both place and time is old: [Norman and others (2011)](https://doi.org/10.1111/j.1748-7692.2011.00507.x) used it for harbour porpoises.

## How we counted

- **One stranding** is all whales of one species found within 30 km and 7 days of each other. A group on one beach counts once.
- **A near pair** is two strandings of one species, 50 to 300 km and at most 10 days apart.
- **Chance** is the same table with every date moved by up to 30 days either way.
- **The surplus** compares near pairs with pairs 11 to 60 days apart, and takes out the season with pairs that lie whole years apart. It says how many further strandings each one brings.
- **The control** is minke, fin, sei and humpback whales on the same coasts. Storms, drift and eager reporters should bunch them as well.
- The winters 1994/95 and 2015/16 were left out in advance, because their famous series are why one asks. With them the answer is the same: 20 near pairs, 16.3 by chance.

## Result

| | Strandings | Near pairs | By chance | Further strandings for each one (90% interval) |
| --- | ---: | ---: | ---: | ---: |
| **Sperm whales** | 340 | **19** | 15.3 | 0.012 (−0.010 to 0.033) |
| Baleen whales, control | 1,118 | 110 | 100.6 | 0.015 (0.000 to 0.030) |
| Beaked whales | 566 | 49 | 29.5 | 0.055 (0.032 to 0.077) |
| Pilot whales | 1,222 | 360 | 306.1 | 0.061 (0.030 to 0.092) |

The intervals of the last two rows were worked out after the score. The near pairs of sperm whales involve 33 of the 340 strandings.

The plan asked for five things, and needed all of them for a yes:

| Planned condition for a yes | Found | Met |
| --- | --- | --- |
| More near pairs than chance, *p* ≤ .05 | *p* = .18 | no |
| More than baleen whales | difference −0.003 (−0.026 to 0.019), ratio 1.09 (0.69 to 1.56) | no |
| Both regions point the same way (above 1) | Europe 1.49, Mediterranean and USA 0.84 with 3 pairs | no |
| Holds without the winter with most pairs, 1997/98 | 15 pairs, 13.2 by chance | no |
| Holds without the coast with most pairs, Scotland and northern England | 8 pairs, 6.1 by chance | no |

The verdict is **no** and not "undecided", because the interval ends at 0.033, below the 0.06 fixed in advance.

**The count does find bunching where there is some.** Beaked whales, deep divers of the same offshore water, come ashore together far more often than chance (*p* = .001). Their strongest winter in our tables is 2007/08, already [described in print](https://doi.org/10.1017/s175526720999114x). They still bunch without it.

## How large a following could have been missed?

Worked out after the score. We made 600 tables for each row in which every stranding brings another one with a known chance, and ran the whole planned rule.

| Planted following | Rule says yes | Rule says no | A surplus as low as the real one |
| --- | ---: | ---: | ---: |
| None | 1% | 98% | 87% |
| 1 in 50, within 10 days | 22% | 76% | 29% |
| 1 in 33, within 10 days | 47% | 46% | 12% |
| 1 in 25, within 10 days | 63% | 28% | 3.5% |
| 1 in 17, within 10 days | 90% | 6% | 0.2% |
| **1 in 25, spread over 30 days** | **2%** | **95%** | **70%** |
| **1 in 12, spread over 30 days** | **6%** | **87%** | **48%** |

- Read the "no" as "not one in 17, probably not one in 25, and only within ten days". It makes little difference if the following happens in 8 winters only.
- These are strandings *in the tables*. If only half of all strandings are recorded, the real following could be about twice as large.
- **The best known series is hardly in our data.** The two famous winters give 13 and 7 strandings and a single near pair. Germany and Denmark are missing, and the British table ends in 2008. A series on those beaches would pass unseen.

## A hint over weeks, seen only after the score

We tried six widths of the time window. Only the widest stand out:

| Window, compared with later weeks | Sperm whales, times the level that season gives | Baleen whales | *p* for sperm whales |
| --- | ---: | ---: | ---: |
| 0 to 3 days | 1.81 | 1.21 | .18 |
| 0 to 5 days | 1.81 | 1.19 | .15 |
| 0 to 10 days, planned | 1.29 | 1.19 | .21 |
| 0 to 14 days | 1.51 | 1.17 | .10 |
| 0 to 20 days | 1.67 | 1.14 | .03 |
| 0 to 30 days | 1.96 | 1.19 | .004 |

Here chance is made by shuffling the years within each coast and decade, so the planned row has .21 and not .18. Counting all six windows, *p* is about .01. The level is near 2 in both regions (39 and 9 pairs) and stays without the winter with most pairs. We do **not** claim it:

- It was found by looking. We also varied distances, regions and seasons, and no untouched table is left here to repeat it.
- Whales need not follow each other for this. If half of the strandings fall into a few bad weeks of each winter, a ratio as high comes up in 12% of made-up tables.
- Counted as further strandings for each one, the surplus is not clearly above that of baleen whales (difference −0.019 to 0.070).

It does change how to read the main count. If strandings bunch over weeks, the pairs 11 to 60 days apart are not a calm comparison. Against days 31 to 120 the ten-day surplus of sperm whales is 0.026 (0.007 to 0.045). That is above zero, but baleen whales have 0.019 (0.002 to 0.037) by the same count. The answer "no more than baleen whales" stays.

## Other attempts to break it

All chosen after the score.

| Change | Surplus for each stranding |
| --- | --- |
| Near pairs within 3, 5 or 14 days | 0.010, 0.015, 0.027; each interval includes zero |
| Up to 150, 200 or 500 km | 0.010, 0.007, 0.037; each interval includes zero |
| Up to 1,000 km | 0.057 (0.002 to 0.113), baleen whales 0.034 (0.008 to 0.059) |
| Strandings joined more or less widely | 0.011 and 0.015 |
| No correction for season | 0.020 (−0.001 to 0.041) |
| The uncertainty of the season correction added | 0.012 (−0.013 to 0.037) |
| Without dates on the 1st and 15th, which may be filled in | 0.009 |

A second count in plain Python, by the same agent, gives the same 340 strandings, 19 near and 58 later pairs. It reads the table through the same loader, so it does not check that step.

## Limits

- The date is the day of finding. A dead whale may have drifted for days or weeks, which blurs a true following.
- The tables do not say reliably whether a whale came ashore alive, so we could not look at live whales alone.
- The comparison cannot tell following from a shared cause such as squid, noise or a magnetic storm. A yes would have had the same gap.
- Denmark, Germany, Norway, Ireland, New Zealand and Tasmania are missing.

## What to keep

- **For this project:** strandings give no sign that separated sperm whales act together within days. Nothing here speaks about calls.
- **Next test:** the weeks. Fix one rule in advance (0 to 30 days against 31 to 120, 50 to 300 km, baleen whales as the control) and run it once on tables not used here, such as New Zealand, Tasmania, Denmark and Germany. We have not checked whether those are open.

## Data and replay

Open tables read through [GBIF](https://www.gbif.org) on 24 December 2026: the [Natural History Museum](https://doi.org/10.82144/5230b344) (UK, CC BY-NC 4.0), [Observatoire Pelagis](https://doi.org/10.82144/ced6f51b) (France, CC BY-NC 4.0), [Naturalis](https://doi.org/10.15468/6363ua) (Netherlands, CC0), [Belgian Marine Mammals](https://doi.org/10.15468/m9j4d4) (CC0) and the Smithsonian NMNH (USA, CC0). Versions and checksums are in the [plan](../../experiments/ashore-together/plan.md#data), every record left out in [plan-output.txt](../../experiments/ashore-together/plan-output.txt). Many Smithsonian records of sperm whales have no position (747) or no full date (279) and could not be used. No table is copied here.

```sh
python3 -I experiments/ashore-together/fetch.py DIR uk fr nl be nmnh   # about 7 minutes
python3 -I experiments/ashore-together/strand.py score DIR             # needs numpy; output.txt
python3 -I experiments/ashore-together/check.py DIR                    # check.txt
python3 -I experiments/ashore-together/missed.py DIR                   # missed.txt, about 8 minutes
```

The score repeats to the last digit. The made-up tables of the *plan* do not quite: the program goes through the coasts in an order that changes from run to run. The two later programs fix that order.
