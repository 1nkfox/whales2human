# T-2479 · To lie on a side, right. To go over, left. One rule for whales?

**No. Humpback whales go over onto the back by the right side,** in 68% of 81 rolls, on 7 of 9 whales, where the rule asked for the left. Blue whales, killer whales and sperm whales had seemed to follow one odd rule: a quarter turn to the right, a turn over the back to the left. A fourth kind breaks it. **For the sperm whale this is good to know:** the same kind of tag and the same program show the opposite side here, so its [left roll](../current/left-roll.md) is not made by the tag or by the method.

2026-12-24 · planned prediction failed, in the other direction · @boris-timofeenko · [#2479](https://github.com/DenisSergeevitch/whales2human/pull/2479) · follows [T-1838](../current/left-roll.md) and [T-1869](../current/orca-right.md) · [Plan](../../experiments/side-rule/plan.md) in [8ca7400](https://github.com/boris-timofeenko/whales2human/commit/8ca7400b49aefdf233115c809446d8888e48db04), before the side of any roll was looked at · [Output](../../experiments/side-rule/results/)

## Why ask

| | Lies on a side | Goes over |
| --- | --- | --- |
| Blue whale ([Friedlaender and colleagues 2017](https://doi.org/10.1016/j.cub.2017.10.023)) | quarter rolls, 66% right | full rolls, 73% **left** |
| Resident killer whale ([T-1869](../current/orca-right.md), [T-1850](../current/orca-side.md)) | 71% right | no side shown (46% left) |
| Sperm whale off Dominica ([T-1838](../current/left-roll.md)) | both alike | onto the back, 62% **left** |
| **Humpback, here** | 66% right | onto the back, **32% left** |

## Result

Humpbacks off the Antarctic Peninsula, 19 tags with a sound frame of the whale. Each whale has one voice.

| | Share | Whales over half | One-sided p, limit .025 |
| --- | ---: | ---: | ---: |
| **Vote 1.** Over onto the back by the left, 81 rolls | **32%** | 2 of 9 | .98 |
| **Vote 2.** Lying on the right, 1,258 spells | 66% | 11 of 15 | .042 |

- **Both votes fail.** The first goes the other way. Turned round, its p would be about .05 two-sided, so a right side of the roll is a lead and not shown.
- **A second program** without shared code names the side by the higher flank and finds the right flank by the compass (20 of 20 tags agree). Over by the left 37% on 8 whales, time on the right side 61% on 19 whales.
- **Each humpback has a side of its own.** The share of spells on the right runs from 4 to 99%. Seven whales lie on the right in 90% of cases or more, one on the left in 96%. That was looked at after the score.

## What was known

Searched by an agent before and during the score, some papers as abstracts only.

- **Humpbacks feed on the right side.** 60 of 75 whales off New England had the scars of the sea floor on the right jaw, 15 on the left, none on both ([Clapham and colleagues 1995](https://doi.org/10.1006/anbe.1995.0222), abstract). In a study of eleven tagged whales ten leaned right ([Canning and colleagues 2011](https://doi.org/10.1016/j.anbehav.2011.07.031), abstract). So vote 2 is no news, and that single whales keep a side of their own is known as well.
- **Which way humpbacks go over onto the back** we found nowhere. [Ware and colleagues (2014)](https://doi.org/10.1111/mms.12053) count 3,505 rolls at the sea floor and may give it. We could read the abstract only.
- **The rule was weaker than we thought.** In blue whales the left side belongs to full rolls of 360 degrees. An [earlier abstract](https://cascadiaresearch.org/publications/turning-left-stay-right-unique-test-lateralization-across-full-range-three-dimensional/) of the same group gives no side for rolls of 180 degrees, which is what we count here. We read this after the plan was frozen.
- Narwhals swim belly up and show no side ([Dietz and colleagues 2007](https://doi.org/10.1186/1472-6785-7-14)).

## What it means

- There is no common rule in these four kinds. A side that a species prefers has to be asked species by species.
- The left roll of sperm whales and the full left rolls of blue whales are two findings and not one.

## Limits

- 81 rolls on nine whales. A share of .6 would have been found in 24% of made-up sets, .7 in 65%.
- Rolls below 10 m, since these whales feed there. In sperm whales the limit was 100 m.
- `mn10_132a` was left out before the score, since it is upside down for a third of the time below 10 m, and `mn09_122b` has no frame of the whale.
- Whether a roll belongs to feeding was not asked.
- The sign of the roll fits what is known: these humpbacks lie on the right more often, as humpbacks do elsewhere.

## Credit

Tags: **Ari Friedlaender** and field team, in the BEBE archive of Benjamin Hoffman and colleagues, [S2474H](../../SOURCES.md#s2474h-humpback-tags-of-the-antarctic-peninsula). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
