# T-2692 · Sperm whales off Alaska do not go along with the survey ship in numbers that show

**At first sight they follow.** A survey ship fishes one station a day along the coast of Alaska, and sperm whales come to take the fish. After a day with whales, whales were at the next station in **59%** of cases. After a day without, in 29%.

**But the ship is not the reason.** At neighbour stations visited three or more days apart it is the same: 60% and 40%. Some stretches of coast and some years are simply good. With place, year and distance taken out, nothing is left for "the ship was here yesterday": **−0.04**. In made-up surveys where 30 to 40% of the whales go along, this number is 0.29 to 0.42.

**Single whales do follow.** Of seven tagged whales that stayed in these waters, two went north with this very ship in 2007. Our result says that this is not what usually fills the next station.

No whale is named here and no sound was heard. So this says nothing about how whales find a ship, and nothing about codas.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2692](https://github.com/DenisSergeevitch/whales2human/pull/2692) · 24 December 2026 · [plan, public before the score](../../experiments/ship-followers/plan.md) · [output](../../experiments/ship-followers/output.txt)

## Why we asked

A longline is a fishing line with hundreds of hooks. In [trials off Alaska](https://doi.org/10.1121/1.2749450) sperm whales came when a ship's engine was cycled, with no fishing gear near. That is a sound with a known meaning for whales. If they also travelled with the ship for days, one could study how the sound leads them.

That some do is in print. [Straley and others (2014)](https://doi.org/10.3354/esr00595) tagged whales that "closely followed" the survey ship. [Hill and others (1999)](https://repository.library.noaa.gov/view/noaa/61384) report whales known by scars that followed boats for days. Off [South Georgia](https://doi.org/10.1093/icesjms/fsy118) one stayed with a ship for 6 days and 182 km. How common it is was open. Off [Crozet and Kerguelen](https://doi.org/10.1016/j.fishres.2018.04.019) robbing became less likely once a ship had moved more than 60 km.

## Result

33 stations on the slope, 27 survey years between 1998 and 2025, 888 station-days, whales on 396 (45%). Neighbour stations lie 27 to 93 km apart.

| Neighbour stations visited | Pairs | Whales, after whales at the first | Whales, after none | Likeness beyond place and year |
| --- | ---: | ---: | ---: | ---: |
| **1 day apart** | 600 | 161 of 271 (59%) | 94 of 329 (29%) | 0.13 |
| 2 days | 134 | 44 of 70 (63%) | 27 of 64 (42%) | 0.03 |
| **3 or more days** | 124 | 31 of 52 (60%) | 29 of 72 (40%) | 0.29 |

"First" is the eastern station, which the ship nearly always visits first. Likeness is above 0 when both stations had whales, or both had none, against expectation. Following would make the top row more alike than the bottom one. It is not.

| | Day link |
| --- | ---: |
| **Real survey** | **−0.04** |
| Limit for "no", set before the score | below 0.10 |
| Limit for "yes" | 0.20 or more |
| Made-up surveys, no whale follows | −0.02 to 0.02 (scatter 0.10) |
| Made-up surveys, 30 to 40% follow for days | 0.29 to 0.42 (scatter 0.12 to 0.14) |

The day link is the extra likeness of two stations one day apart, beyond their distance. By the rule fixed before the score the verdict is **no**. Made-up surveys with such followers were wrongly called "no" in 0.3 to 6% of cases.

## Every planned check

| Check | Result |
| --- | --- |
| Without any one year | −0.07 to −0.01. No year carries it |
| Without one of four sections, from the east | −0.01, −0.18, −0.01, **0.13**. Without the last, stations 81–76, the number would be "undecided": higher than in 95% of made-up surveys without following, and as low in 14% of those with 30% followers |
| Only pairs between two port calls | 0.08. Followers give 0.30 to 0.35 on average, none give about 0 |
| Only stations with damaged fish (296) | −0.03 |

## Trying to break it, after the score

- **Is the comparison unfair?** The long gaps come mostly from four places. If these are special, following could hide. So we also used the short gaps alone, which need no comparison. Their likeness is 0.13. If 30% of whales followed, it would be about 0.42, and none of 1,000 made-up surveys was as low as the real one.
- **How much could still hide?** One whale in twenty that stays on for days fits the data. One in ten hardly does (as low a likeness in 1 to 4% of made-up surveys), one in seven does not (0.6%).
- **If a sixth of the whale days had been missed**, following by 30% would still show.
- **Other ways to measure.** Five shapes of the day link and three distance curves give −0.06 to 0.00. A logistic model with place and year finds no extra chance after one day either (−0.21, error 0.33).
- **2007, the year of the two tagged followers.** Whales were at the ship on all 8 slope stations from 12 to 21 July, and on all 7 from 31 July to 10 August. That is what following would look like. But six of 27 years have a run of 8 or more, and made-up surveys without any following have 4 to 6 such years. With 30% followers there would be 14 ([output](../../experiments/ship-followers/runs.txt)).
- **By period** the link is −0.10, 0.09 and −0.12 (1998–2006, 2007–2015, 2016–2025). The middle one is the period of the tags. We make nothing of it: the scatter of a third of the data is larger.

These checks were chosen after the score ([program](../../experiments/ship-followers/after.py), [output](../../experiments/ship-followers/after.txt)).

## Limits

- **The order of stations hardly ever changes**, from east to west in 836 of 858 cases. The best test, the same pair with and without a break, was not possible. We compare places with places.
- **The made-up whales are simple.** They live on a line and come to the ship within 15 km. All shares above depend on this. In them a follower is at the ship every day until it leaves for good. A whale that trails a day behind would not be seen at the ship and would not count here.
- **The mirror in time is no help**, as the plan says: likeness of two days is the same in both directions.
- The survey notes whales, yes or no, not how many or which.
- One survey ship a year that moves about 50 km a day. Fishing boats often stay on one ground, and whales may well stay with them there.
- We saw T-2624's pooled counts and the total of 396 before the plan.

## What would show that sound leads them

Named or tagged whales, and a ship whose sound changes while its fishing does not: hauls with and without the changes in propeller speed that whales seem to come to. Photographs from this survey exist. Biologists took them on board from 2006 to 2011, except 2008 (Straley and others 2014). A list of which whale was at which station on which day would settle how many follow. We found no open copy and have not asked.

## Replay

```sh
# TABLE: station_rows.csv, made from the NOAA file by spread.py extract of T-2624; REPORTS: the cruise reports 2018-2023 and 2025 as 2018.pdf ...
cd experiments/ship-followers
python3 -I follow.py schedule TABLE REPORTS      # days and distances only
python3 -I follow.py selftest TABLE REPORTS 1000 0   # made-up whales that do not follow; 1 for followers, about 90 s each
python3 -I follow.py score TABLE REPORTS         # 2 s; expect day link -0.042, VERDICT: NO
python3 -I after.py TABLE REPORTS 1000           # 3 min
python3 -I runs.py TABLE REPORTS                 # longest runs of stations with whales
python3 -I check.py TABLE REPORTS                # second count, no numpy
```

Needs numpy and `pdftotext`. The programs check the SHA-256 of the inputs. How to get them: [plan](../../experiments/ship-followers/plan.md#data) and [T-2624](https://github.com/DenisSergeevitch/whales2human/pull/2624).

## Checks

A second program by the same agent, with its own reader and arithmetic, gives the same 888 and 396, the same counts in all three rows and the same −0.042 ([output](../../experiments/ship-followers/check.txt)). The number of whale stations read from each report agrees with the number in its text in all seven. Nobody else has checked this page yet.

Data: NOAA Alaska Fisheries Science Center, Auke Bay Laboratories, [Longline Sablefish Survey](https://www.fisheries.noaa.gov/inport/item/17218) and its cruise reports by C. Lunsford, C. Rodgveller, P. Malecha, K. Siwicke and others. US government data, no restriction stated.
