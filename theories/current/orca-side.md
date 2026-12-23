# T-NNNN · Killer whales have no common side, but each tag seems to keep one of its own

**Sperm whales roll onto their back by the left side ([#1838](https://github.com/DenisSergeevitch/whales2human/pull/1838)). Killer whales as a kind show no side:** 46% of the rolls go by the left (95% from 36 to 57%, 16 tags, 298 rolls, p = .52). By the frozen plan that is undecided. **But the tags differ far more than chance allows,** from 12 to 90% by the left (p = .005), and one half of a tag's dives foretells the other (r = .72). It looks as if some killer whales are left-sided and some right-sided, as people are. That part was named in the plan without a vote, so it is exploratory.

![Share of rolls by the left side for each tag](../../experiments/orca-side/results/side.png)

2026-12-23 · main vote undecided, own side exploratory · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/orca-side/plan.md) in [2ed7eb9](https://github.com/boris-timofeenko/whales2human/commit/2ed7eb91d5322964904fe16027c831bfe09bed25), with 8 of 25 files here, power added in [e810f5f](https://github.com/boris-timofeenko/whales2human/commit/e810f5fa7c1a0b21e5aa82c437ce144d03e2cebf) with all of them, both before any side was looked at · [Output](../../experiments/orca-side/results/)

## Why ask

Is a side a matter of all whales, or does each kind have its own? Blue whales roll left in full turns ([Friedlaender and colleagues 2017](https://doi.org/10.1016/j.cub.2017.10.023)), Risso's dolphins spin right ([Visser and colleagues 2021](https://doi.org/10.1098/rsos.202320)). For killer whales we found no report from tags.

The data are new to this project: 25 tags on killer whales that eat salmon, northeast Pacific, 2009 to 2014, 99 hours, made and shared by Tennessen, Holt, Wright and colleagues.

## The planned vote

A roll over goes from upright (within 45 degrees) to upside down (beyond 135), as for the sperm whales, but below 5 m and not 100 m.

| | By the left side | Tags over half | p |
| --- | ---: | ---: | ---: |
| **Beyond 135 degrees, 16 tags, 298 rolls** | **46% (36 to 57)** | 7 | **.52** |
| Beyond 90 degrees, 19 tags, 522 rolls | 44% | 7 | .23 |
| Deeper than 20 m, 12 tags | 44% | 5 | .31 |
| Second program, 15 tags, 298 rolls | 49% | 7 | .84 |

A share of 62% like that of sperm whales would have been found in 88% of made-up sets if all tags were alike, and in 62% if they differ by 15 points. The interval reaches a little beyond the 40% that the plan allowed for "no common side", hence "undecided". A left side like that of the sperm whale lies outside the interval.

## A side of its own

Whole dives were dealt out to the tags anew, since rolls of one dive may go together.

| | Spread of the tags | By chance | p |
| --- | ---: | ---: | ---: |
| Beyond 135 degrees | 18.3 points | 12.8 | .005 |
| Beyond 90 degrees | 19.7 | 11.4 | .0002 |
| Second program | 2.3 times chance | | .002 |

**It keeps.** Every other dive against the rest gives r = .72 (13 tags, p = .003), beyond 90 degrees r = .53 (16 tags, p = .02). The first half of the rolls against the second gives r = .50 (p = .04) and .64 (p = .007).

In sperm whales the same test shows no side of their own once three faulty tags are left out (7.4 points against 6.4, p = .12).

## Trying to break it

- **The place of the tag.** A killer whale is far smaller than a sperm whale, and a tag on one flank might turn it. It does not: 5 tags sat on the left flank and 11 on the right, and the lean says nothing about the side (r = .10, p = .72, and .02 beyond 90 degrees). With the lean taken out the tags still differ (p = .03 and .0003).
- **A crooked zero of the roll.** Moved by 20 degrees either way the spread stays (p = .005 and .0007), and with the zero set by the surface too (p = .001). On five tags the roll at the surface is more than 30 degrees off level (09_234a, 10_261m, 10_264m, 10_265m, 11_224a). Without them 12 tags are left with 41% by the left, and they still differ (18.1 points against 12.0, p = .005).
- **Faulty axes.** The field of the earth dips by 68 to 72 degrees in all 25 files, right for that sea, also when the whale lies on its back. Only 10_264m is off by 10 degrees there. No file is mirrored between tag and whale.
- **Full turns** of 300 degrees need no zero. Alone they are too few to tell the tags apart, 81 on 11 tags (p = .14). But they go the same way as the rolls of the same tag (r = .64, p = .016).
- **One tag.** With each tag left out in turn the largest p is .03, without 14_263m, and .0007 beyond 90 degrees.

## What it may mean

- **A side of the kind and a side of the animal may be two things.** Sperm whales off Dominica have the first and not the second, killer whales perhaps the second and not the first.
- Killer whales share prey and hunt in company. A whale that always works on one side of the others, or along one shore, would look one-sided for a day without being so by nature.

**Next decisive test.** Killer whales tagged twice on different days, with names. Frozen: two tags of one whale differ less than tags of two whales, one-sided p < .05 by shuffling names, with at least 8 whales. If not, the side belongs to the day.

## Limits

- **A tag is not a whale.** The table that comes with the data gives sex and population and no names. If a whale wore two tags they count twice here. The two of 2014, on neighboring days, both lean to the left.
- Records last 1 to 8 hours. "Of its own" means for that time.
- Many tags have few rolls. Tags with 5 to 10 rolls can reach 90% by luck, and the test allows for that.
- Left is left by the convention of the tag files, as in #1838. If a file were mirrored in both sensors at once, nobody would see it, and such files would make false differences. All 25 come from one team.

## What to preserve

- Zenodo 13308835 holds 25 calibrated records of killer whales at 50 samples a second, with a table of catches. It can serve other questions here, but the roll of five tags needs a new zero.
- `reduce.py` cuts it from 2.1 GB to about 60 MB.

## Credit

Tags and calibration: **Jennifer B. Tennessen, Marla M. Holt, Brianna M. Wright, M. Bradley Hanson, Candice K. Emmons, Deborah A. Giles, Jeffrey T. Hogan, Sheila J. Thornton and Volker B. Deecke** (2024), Males miss and females forgo, *Global Change Biology*, data of NOAA Fisheries and Fisheries and Oceans Canada, [Zenodo](https://doi.org/10.5281/zenodo.13308835), CC BY 4.0. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
