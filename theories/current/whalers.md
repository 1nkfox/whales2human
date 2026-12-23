# T-NNNN · Did sperm whales teach each other to escape whalers?

**Whalers' success did fall, but the speed of the fall came largely from logbooks that never recorded a harpooning.** Without them, whalers still struck about 1.8 times as many whales per sighting day in the first 2.4 years on a ground as 5 to 26 years after its first sighting (95% 1.3 to 2.2). But the paper's fall within about 2.4 years stretches to about 9, with no upper limit. **Its evidence that whales learned from other family units is gone:** learning from own experience, or losing the easy victims first, fits as well. Learning is not excluded.

2026-12-23 · check of a published claim on its own data · @solucas1 with Claude Code · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/whalers-plan.md), programs and controls committed before the score (635033a2a) · [Output](../../experiments/whalers-output.txt) · [Replay](../../experiments/README.md#t-NNNN-whalers)

## The question

[Whitehead, Smith and Rendell 2021](https://doi.org/10.1098/rsbl.2021.0030) counted whales harpooned ("struck") per day with sperm whales in sight, in logbooks of American whalers in the North Pacific. The rate fell by 58% on a scale of 2.4 years after the first sighting in a region. Of their models, the one in which family units learn from each other fitted best. For this project it is the strongest published claim that something useful passed quickly between whales. It uses no sound.

We read the authors' posted copy, supplement and code. The journal page was closed to us.

## Logbooks without strikes

Their data join two compilations of logbooks. **In 70 of the 194 voyages from Maury's (1851), no strike of any species is recorded**, over 13 to 183 days with whales. The analysis counts these days as failures. They were not failures but gaps in the record, as the other species show (after the score):

| Encounters with a strike | 70 voyages | Other voyages from Maury | Census of Marine Life voyages |
| --- | ---: | ---: | ---: |
| Sperm whales | 0 of 664 | 615 of 1,352 | 316 of 584 |
| Right whales | 0 of 967 | 1,162 of 4,338 | 259 of 936 |
| Bowhead whales | 0 of 127 | 28 of 78 | 165 of 569 |
| Species not named | 0 of 2,847 | 488 of 1,564 | 408 of 1,570 |

Among voyages with 10 or more encounters, the lowest share with a strike after 0 is 3.3%. We do not know why these logbooks lack strikes.

The gaps are not spread evenly. They make up 4 of the 182 sighting days in the first 2.4 years, and 597 of 2,043 from 5 to 26 years. In year 5 they are 44 of 45 days, in year 6 95 of 131. That is where the paper's curve reaches its floor. On made-up strikes with no change at all, such logbooks alone gave a fall of half the published size (log ratio 0.37).

## Result

**Planned test: the decline holds.** Voyages without strikes left out, place and season held fixed, voyages as the unit:

| | Days, voyages | Struck a day |
| --- | --- | ---: |
| First 2.4 years | 178, 14 | 1.00 |
| 5 to 26 years | 1,446, 71 | 0.62 |
| **Log ratio b, adjusted** | | **+0.574 (+0.277 to +0.803)** |

The rule asked for b of at least 0.37, an interval above 0, and the same after leaving out each of the 14 early voyages. The lowest of those 14 intervals starts at +0.20. The rule finds a fall of the published size (0.75) in 76% of made-up tables and gives a false "holds" in 0.8%.

**How much came from the gaps (planned).** With all voyages b is +0.964. Without the 70 it is +0.574. The difference is +0.390 (+0.093 to +0.657).

**The speed and the learning model (planned).** With all voyages we get the paper's curve back: a fall of 59% (paper 58%), 2.41 years, and the same model parameters. Then we left out the 70:

| | All voyages | Without the 70 |
| --- | ---: | ---: |
| Fall | 59% | 54% |
| Time scale | 2.4 years | **8.9 years** |
| Voyages drawn 2,000 times, 95% | 0.1 to 6.4 years | 1.2 years to no limit |
| AIC, learning between units (HX) | −14.4 | −24.5 |
| AIC, learning within a unit (H3) | −9.7 | −25.2 |
| AIC, easy victims taken first (H2) | −9.5 | −25.1 |
| HX better than H3 by more than 2 AIC, voyages drawn | 63% of draws | **3% of draws** |

Lower AIC is better, and only within a column. The draws with all voyages were added after the score. They show that with ships as the unit the preference for HX was not firm to begin with.

By lag, without the 70 (after the score): 0.99 whales a day in year 1, 1.02 from 1 to 2.4 years, 1.04 from 2.4 to 5, then 0.64 from 5 to 8, 0.67 from 8 to 11, 0.65 from 11 to 16 and 0.54 from 16 to 26. No fall shows inside the first five years: b of the first 2.4 years against the next 2.6 is −0.04, but the interval is wide (−0.62 to +0.64).

## What we tried against it

- **Another outcome.** Days with at least one strike: 58% early, 46% late, log odds ratio +0.79 (+0.09 to +1.33). Whales tried out: +0.54 (+0.16 to +0.83).
- **Matching.** Late days within 500 km and 30 days of the season of an early one: +0.76 (+0.45 to +1.37), 139 early days of 7 voyages.
- **Census voyages only,** where no logbook lacks strikes: +0.50, but too few to tell (−0.33 to +1.10, 5 early voyages). Without the one voyage with strikes on under 10% of its days with whales: +0.56.
- **Unnamed whales.** Days with only "Whale" added: +0.57 (+0.21 to +0.77). They are 48% of early days and 22% of late ones, so naming did change over time.
- **Ships that share a season.** Calendar years drawn in place of voyages: +0.57 (+0.24 to +0.78). Any two early voyages left out: +0.41 to +0.70.
- **Other limits.** Early under 1 or 5 years, late from 10 years, grounds of 500 or 2,000 km, a smooth decay: +0.43 to +0.62, all intervals above 0.
- **One opening.** Without the grounds first sighted in 1822: +0.37 (−0.22 to +0.68). 40 early days remain. So this is mainly the story of one opening.
- **Calendar year held fixed:** +0.38 (+0.03 to +0.68). Year and lag go together (correlation 0.87), so this splits them badly.
- **The same ship early and late (after the score).** Seven voyages have both, with only 19 early days between them. They struck 11 whales then, and 13.2 would be expected from one rate per ship. **So the fall is seen between ships, not within one.** The data are too few to say more.
- **Second program.** Written separately with pandas. It returns all counts, b = +0.5739 and +0.269 to +0.800. When whole voyages change places between early and late, the raw ratio is reached in under 1 of 1,000 draws.

## What it does not show

- **It does not show that whales did not learn,** alone or from each other. It shows that these data cannot tell the ways apart.
- **It does not show that whales caused the fall.** Crews, competition and record keeping changed with the same years. The first ships may have been better or luckier. The paper compares crews in other oceans, which we did not recheck.
- A strike is a harpooned whale, not an attack. Larger groups, or more boats, give more strikes too.
- Four of the 14 early voyages carry 80% of the early days. Nine have 11 days or fewer.

## What would decide it

The original logbooks of the 70 voyages: many survive in New England archives and may record the strikes that this table lacks. Then ships that worked the same ground both in its first years and later. And other oceans or species where the first years are on record.

## Limits and choices

- The limit of 0.37 was half the published size. Before the score we noted that the paper's curve and the later days alone already pointed to a raw value near 0.4. The raw value is +0.48. So the verdict was not a full surprise. The adjusted value, its interval, the leave-one-out runs and the model comparison were not known.
- Our AIC values with all voyages are 0.4 to 3.1 higher than in the paper's Table 1, though parameters and adjusted R² agree. HX leads H3 by 4.7 here and 4.6 there. We could not find the cause.
- The curves use one point per year of lag, weighted by the square root of its days, as in the authors' code. Without the 70, year 5 has a single day.
- The plan let the 70 voyages still date the first sighting of a region.

## How this came about

A separate agent (Claude Fable 5.2) chose the question, found the 70 voyages from counts alone and designed the test. Claude Opus 5.6 wrote both programs and ran them. This is not an outside review. We have not written to the authors.
