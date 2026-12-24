# T-2609 · Did right whales get harder to harpoon too?

**Our planned test is undecided: whalers' success with right whales fell too, but just under the size our rule asked for (+0.35, limit 0.37).** That test holds the calendar year fixed. Measured in the published way, without the year, right whales fell about as much as sperm whales (+0.51 against +0.57), on all four grounds. Right whales do not live in lasting families. So a fall like this does not by itself show that families of sperm whales learned from each other. It does not show that they did not. In right whales the fall seems to go more with the passing years than with the age of a ground. In sperm whales the two could not be told apart.

2026-12-24 · natural control for a published claim · @NikitaZhidkov with Claude Code · [#2609](https://github.com/DenisSergeevitch/whales2human/pull/2609) · [Plan](../../experiments/right-whale-control/plan.md) and program committed before the score (e7678a04e) · [Output](../../experiments/right-whale-control/output.txt) · [Checks after the score](../../experiments/right-whale-control/after.txt)

## The question

In the 19th century whalers chased whales in rowing boats. A whale hit by a harpoon was "struck". [Whitehead, Smith and Rendell 2021](https://doi.org/10.1098/rsbl.2021.0030) found that whalers struck fewer of the sperm whales they saw once a ground had been hunted for a few years. They think sperm whales learned to escape, one family from another. For this project it is among the strongest published claims that one whale's experience changes another's behaviour. It uses no sound.

The paper tested other causes: better first crews, easy victims taken first, each whale or family learning by itself. It did not look at another species. The same logbooks hold thousands of days with right whales. If their numbers fell too, a fall of this kind needs no families.

[T-1834](whalers.md) had already rechecked the sperm whales: a real but smaller fall, which rests on one opening, the grounds of 1822. There, new grounds and early years were almost the same thing. Right whale grounds opened at different times, so here the two can be pulled apart.

## Result

"Early" is the first 2.4 years after the first right whale day within 1,000 km. "Late" is 5 to 26 years after it. b is the log of early over late: 0 is no change, 0.75 is the published fall, 0.37 is half of it.

| Right whales | Days | Voyages | Struck a day |
| --- | ---: | ---: | ---: |
| Early | 1,165 | 44 | 0.334 |
| Late | 2,096 | 80 | 0.256 |

| Planned | b (95%) |
| --- | --- |
| **The test: ground, season, source and calendar years held fixed** | **+0.35 (+0.06 to +0.69): undecided** |
| Check 1: the same, calendar years free | +0.58 (+0.28 to +0.87) |
| Check 2: the same voyage on new and on old grounds (29 voyages) | +0.25 (−0.14 to +0.71) |
| Check 9: right whales in the model T-1834 used for sperm whales | +0.51 (+0.19 to +0.80) |
| Check 9: sperm whales in that model, as in T-1834 | +0.57 (+0.28 to +0.81) |
| Check 9: sperm minus right whales | +0.07 (−0.35 to +0.46) |

**Why undecided.** The rule asked for b of at least 0.37. We got 0.347. The interval is above 0 and below 0.75, so some fall is there and one of the full published size is not, by this measure. On made-up strikes the rule found the published fall in 96% of tables and gave a false one in at most 5%.

**The fall shows on every ground** when years are free: East +0.54, Kamchatka +0.73, Okhotsk and Kurils +0.60, Japan Sea +0.60. The interval for Okhotsk and Kurils includes 0, and the one for the East only just does not.

**What the comparison does and does not say.** Measured alike, right whales fell about as much as sperm whales. The interval for the difference is wide. Sperm whales could have fallen clearly more or clearly less.

## New ground, or later year?

This is the weak point, and we looked harder after the score.

| How the calendar year is held | b (95%) | |
| --- | --- | --- |
| Not at all | +0.58 (+0.28 to +0.87) | planned |
| Five groups of years | +0.35 (+0.06 to +0.69) | planned test |
| One straight line | +0.26 (−0.06 to +0.58) | after the score |
| Every year by itself | +0.05 (−0.25 to +0.43) | after the score |

The more finely the years are held, the less is left for the age of the ground. The last row is not just a weak test: on made-up strikes it still notices the published fall in 97% of tables. So in right whales success fell mostly everywhere at about the same time, on new and old grounds alike. Several things could do that: whales wary over the whole ocean, fewer whales, more ships, other crews, other ways of keeping a log.

For sperm whales nobody can run this check well. There, the age of the ground and the calendar year go together much more closely (correlation 0.87; for right whales 0.56).

## What we tried against it

Planned:

- **Leaving out a ground:** b from +0.17 (without the Japan Sea) to +0.46.
- **Other grounds sizes, years held:** +0.04 at 500 km and −0.14 at 2,000 km. The planned value does not survive this. With years free it is +0.47 and +0.34, the second with an interval from −0.20.
- **"Whale" counted as right whale** (in part of the logs the word means that), north of 40° N: +0.12 (−0.17 to +0.45), with years free +0.33 (+0.05 to +0.61).
- **Days with any strike:** +0.25 (−0.01 to +0.55).
- **10° to 50° N, as in the paper:** +0.28 (−0.15 to +0.67). **Logbooks that never record a strike kept in:** +0.38 (+0.04 to +0.73).
- **A false opening** at 5 years: −0.09 (−0.42 to +0.24), with years free +0.19 (−0.09 to +0.44). No clear second fall.
- **First year only:** +0.74 (+0.23 to +1.51), 250 days of 17 voyages. Raw, 0.54 struck a day in year 1, then 0.28, 0.33, 0.27, 0.23 and 0.20 (years 1 to 2.4, to 5, to 8, to 11, to 26).

After the score:

- **Each early voyage left out:** +0.29 to +0.43, all 44 intervals above 0. The limit of 0.37 is reached in 5 of 44.
- **Ships on one ground in one year share weather and whales.** With ground-years drawn in place of voyages the planned interval includes 0 (−0.12 to +0.73). With years free it does not (+0.18 to +0.89).
- **Fewer whales in sight?** Maury's file says "one" or "more than one" for 2,062 of our days. More than one: 86% early, 84% late. Holding it fixed changes nothing. This is a coarse measure. It cannot rule out that right whales had become scarcer, and they had.
- **The paper's curve** does not fit right whales well. Its time scale runs from a fraction of a year to no limit.
- **Second program,** written apart, from the full logbook table of whalinghistory.org: +0.27 (+0.02 to +0.57) with years held, +0.57 (+0.29 to +0.83) without. It has 136 days more, mostly days the workbook marks as "Oil handling", which that table does not mark. [Output](../../experiments/right-whale-control/second.txt).

## What it does not show

- It does not show that sperm whales did not learn, alone or from each other. A cause that works in right whales need not be the one in sperm whales.
- It does not show why right whales got harder to strike. Learning by each whale itself would do it, and so would fewer whales.
- The hunts differ. Right whales were hunted about twenty years later, are slower and swim in smaller groups.
- The first right whale day in these logbooks is not the first hunt. The east was opened in 1835, our first day there is in 1839.
- No sound was recorded. Nothing follows about codas.

## What would decide it

Sperm whale grounds that opened in different years, with enough days in the first years of each. T-1834 found only 23 early days on grounds opened after 1823. We know of no open table that has them. For right whales, a count of whales seen per day would separate fewer whales from warier ones.

## Two traps in the data

- **Longitude in the workbook is positive east.** T-1834's plan says west. Its results do not change, because distances and its place terms are the same in the mirror. Any map of grounds would be wrong.
- **`NStruck` means two things.** In the authors' workbook it is all whales struck. In the consolidated table of whalinghistory.org (16 September 2025) it leaves out whales that were also processed, though the site defines it as whales struck. Struck plus tried gives the workbook's number: 159 + 144 = 303 right whales in the Census logbooks. Our second program first used the wrong one and showed 0.12 strikes a day. We corrected it.

## Replay

Data: workbook of [S1834W](../../SOURCES.md#s1834w-whaling-logbooks) (Whitehead, Smith and Rendell, CC BY 4.0; logbooks compiled by Maury and by the Census of Marine Life). Second program and one check: logbook tables of [whalinghistory.org](https://whalinghistory.org/participate/download/), New Bedford Whaling Museum, Nantucket Historical Association and Mystic Seaport Museum, CC BY 4.0. [Checksums](../../experiments/right-whale-control/inputs.sha256). Put the workbook in `D` as `W21/si_002.xlsx`. Python with NumPy, for the second program also pandas and SciPy.

```sh
cd experiments/right-whale-control
python right_whales.py "$D" counts          # days and voyages, no strikes
python right_whales.py "$D" control none    # made-up trials, other worlds in the plan, about 3 min each
python right_whales.py "$D" score           # the planned test, 1 min
python after.py "$D" maury_download_20180104.txt   # checks after the score, 4 min
python second.py aowl_20250916.txt          # second program, 1 min
```

Expect b = +0.347 (+0.057 to +0.687) and `undecided`.
