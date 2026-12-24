# T-2746 · One humpback group's leap or slap does not often set off another group's

**We looked for it and did not find it.** Off Australia several groups of humpbacks were followed at the same time by separate teams. When one group began to leap or to slap the water, a quiet group 1 to 10 km away began within 10 minutes in **22 of 191** chances. The same neighbours, at their own other quiet minutes, lead us to expect **20.4**.

**What this rules out, and what not.** An answer by one quiet neighbour in five would almost surely have shown. An answer by one in twenty would not. For groups within 5 km there are only 60 chances, too few to say much. Whales side by side in one group were not tested.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2746](https://github.com/DenisSergeevitch/whales2human/pull/2746) · 24 December 2026 · [plan, public before the score](../../experiments/leap-follow/plan.md) · [output](../../experiments/leap-follow/output.txt)

## The idea we tested

A leap out of the water, called a breach, and a slap with tail or fin are loud and can be seen from far. Many take them for signals. The *Encyclopedia of Marine Mammals* says that "breaches by one animal may trigger breaches by neighbors" ([Würsig and Whitehead 2018](https://doi.org/10.1016/B978-0-12-804327-1.00040-6), of which we read an excerpt). [Whitehead (1985)](http://whitelab.biology.dal.ca/hw/scientificamerican0385-84.pdf) reports that Roger Payne saw this in southern right whales, and that leaping humpbacks on their breeding ground lay in clusters about 10 km wide. That article gives no table for it. Wind raises leaping too, so neighbours may leap together without any answer.

[Dunlop and others (2017)](https://doi.org/10.1098/rspb.2017.1901) released every act they noted at Peregian Beach in 2014 and 2015, with time and place: [data](https://doi.org/10.5061/dryad.gd0qc), CC0. We used 1,544 leaps and 5,796 slaps of 159 groups. We found no earlier test of whether one group's act brings on another's.

## Result

A start is a group's first leap or slap after 10 quiet minutes. Each neighbour is compared with itself 20 to 45 minutes earlier and later, so wind, hour and the sort of group stay the same. The day is the unit, 20 days.

| Neighbours that | Chances | Started | Expected | Extra (95% range) | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Are 1 to 10 km away, planned** | **191** | **11.5%** | **10.7%** | **+0.8 points (−3.6 to +5.2)** | **.35** |
| Are 1 to 5 km away | 60 | 6.7% | 9.9% | −3.2 (−9.3 to +2.9) | .83 |
| Are 5 to 10 km away | 131 | 13.7% | 11.1% | +2.6 (−3.9 to +9.2) | .18 |
| Are 10 to 30 km away, far control | 142 | 12.0% | 13.5% | −1.5 (−7.8 to +4.8) | .69 |
| Hear a first act that is a leap | 82 | 12.2% | 10.4% | +1.8 (−6.7 to +10.4) | .34 |
| Hear a first act that is a slap | 109 | 11.0% | 11.0% | 0.0 (−5.4 to +5.5) | .50 |
| Answer within 5 min | 191 | 8.4% | 6.5% | +1.8 (−2.3 to +6.0) | .16 |
| Answer within 15 min | 191 | 14.1% | 14.0% | +0.1 (−5.4 to +5.5) | .49 |

"Hear" is short for "were in range of". Nobody measured what a group heard. By the rule fixed before the score the verdict is **NO**: p is above .05 and the top of the range is under +7 points. The other planned rows are all without a sign too: ship trial or not, land or boat teams, and the 10 minutes *before* the start ([output](../../experiments/leap-follow/output.txt), with every single chance).

**Which cases count.** Of 331 starts, 41 came in the first 10 minutes of watching or after a hole. For 122 of the other 290 at least one quiet, watched neighbour was in range. Seven groups noted twice by two teams were counted once, and nine pairs that ever came within 1 km were left out.

## Can the test see an answer?

In [made-up worlds](../../experiments/leap-follow/trial.txt) each group's own series is turned round, which keeps its rhythm and cuts any link. Then answers are planted.

| Quiet neighbours set off | Test says yes | Test says no | Extra |
| ---: | ---: | ---: | ---: |
| none | 1% | 88% | −1.1 points |
| 1 in 20 | 18% | 40% | +2.2 |
| 1 in 10 | 47% | 15% | +4.9 |
| 1 in 7 | 68% | 5% | +7.1 |
| **1 in 5** | **87%** | **0%** | +9.6 |

If only groups within 5 km answer, the planned test is nearly blind: it finds one in five in 14% of worlds. The row for 1 to 5 km would find it in 63%, and it points the other way.

**A real case where the link must show.** Seven groups were followed by two teams at once. Taken as if they were two groups, the second record starts within 10 minutes of the first in **7 of 8** cases, 0.6 expected. So clocks and program work.

## Attempts to break it

Chosen after the score ([program](../../experiments/leap-follow/after.py), [output](../../experiments/leap-follow/after.txt)).

- Quiet for 5, 15 or 20 minutes instead of 10; four other sets of comparison minutes; pairs that came within 1 km put back; strong or weak wind; with or without a calf. The extra lies between −3.1 and +2.8 points, and no p is below .16. Some of these ranges reach +9.
- **A leap answered by a leap** comes nearest to an effect: 7.3% against 3.1%, 82 chances, p = .13. Six cases. It is one of many looks.
- No single day makes the result: −0.4 to +1.7 points with any one day left out.
- **No clusters either.** Pairs 1 to 10 km apart were both active in 588 minutes, 614 by chance (479 to 751). So we do not see the 10 km clusters of the breeding ground on this migration path.
- A [second program](../../experiments/leap-follow/check.py), written from the text of the plan without shared code, gives [22 of 190](../../experiments/leap-follow/check.txt), 20.0 expected. The one lost chance comes from whole seconds in place of steps of 10 s.

## Limits

- **Close groups and close companions stay open.** The same team [estimates](https://doi.org/10.1121/1.5047744) that humpback social sounds reach about 4 km here in usual wind, and that slaps and leaps carry better than calls. Only 38 chances lie within 4 km. There 5.3% started and 10.2% were expected (−5.0 points, −11.2 to +1.3).
- Other groups leapt that nobody followed for this table. A neighbour may have answered them, which blurs a real effect.
- Most chances (150 of 191) have a group in a ship trial, with air guns firing or silent. The 41 others show nothing either, but are few.
- A shared cause that comes and goes within the hour could in principle hide or fake an answer. A strong one gives a false yes in 7 to 12% of made-up worlds.
- This is one place, in the season of travel. Payne's right whales stay for months in one bay, and his finding is not refuted here.
- The plan names Whitehead alone as author of the encyclopedia chapter. It is by Würsig and Whitehead.

## What follows for sperm whales

This project asks whether a sound of one whale tells what another does next. Here the sender's act is certain, the listener is another group, and time and place are noted. Even so, the loud act of one group told us almost nothing about the next act of the other beyond that group's own habit. **What does not follow:** that leaps carry no message, since a group may answer by turning, calling or joining, which we did not test. And nothing here speaks about codas, about sperm whales, or about whales side by side. What can be carried over is the method: compare a listener with its own quiet minutes nearby, and check it on a case where the link is known.

## Next test

The same table names the acting animal in about half of the records. With a table that names it always, one could ask whether a mother's leap is followed by her calf's. For groups within 4 km some 200 chances would be needed, by the table of made-up worlds above, against 38 here. The same team's longer series (2003 to 2024) could hold them, but it is shared only under a signed agreement with the University of Queensland.

## Replay

Python with numpy. The input is `BRAHSS1415_Dataset_ALL.csv` from the [Zenodo copy](https://zenodo.org/records/4983428), SHA-256 `c819a765d5697bdf232ff1c37b0dd7c00a7ac7a3e584ff0593bacca8ab03792b`.

```sh
cd experiments/leap-follow
python3 -I leaps.py BRAHSS1415_Dataset_ALL.csv score        # output.txt, seconds
python3 -I leaps.py BRAHSS1415_Dataset_ALL.csv trial 400    # trial.txt, some minutes
python3 -I near_trial.py leaps.py BRAHSS1415_Dataset_ALL.csv
python3 -I after.py leaps.py BRAHSS1415_Dataset_ALL.csv
python3 -I check.py BRAHSS1415_Dataset_ALL.csv              # no numpy needed
```
