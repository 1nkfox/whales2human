# T-1609 · Do whales call differently when the sea is loud?

**Not shown.** Wind makes most of the noise in the open sea. If a call is a message, a loud sea should make it longer, slower or more often repeated. On 206 Pacific dates none of the three changed with wind: +2% clicks, +3% length and −2 points of repeats from a light breeze to a fresh one. The Mediterranean and Dominica show no common change either. The crews worked mostly in calm weather, so a small change stays possible.

2026-12-22 · exploratory · @boris-timofeenko · [#1609](https://github.com/DenisSergeevitch/whales2human/pull/1609) · [Plan](../../experiments/wind/plan.md) frozen in [9842584](https://github.com/boris-timofeenko/whales2human/commit/98425840427cfa858dd034f253890807d22c3611), amended before scoring in [f8f47b0](https://github.com/boris-timofeenko/whales2human/commit/f8f47b04f6db1049f0c94e0b20a7e7bf5d55d082) · [Output](../../experiments/wind/results/)

## Why the weather

People speak up and repeat themselves in noise, and so do many animals. The weather also makes a clean experiment: whales cannot change the wind, so a link could run only one way. And it closes a gap in our other tests. Two whales of one group share the same weather. If calls followed it, they would sound alike without listening to each other.

## Result

Daily wind from the ERA5 reanalysis at the place of each expedition, centered inside the expedition. The change is given from 3 to 10 m/s, which is about 10 decibels more noise. The comparison gives every expedition the wind of the same calendar days in another year.

| | Pacific, planned test, 206 dates | Mediterranean, 83 dates | Dominica, 90 dates |
| --- | --- | --- | --- |
| Clicks in a call | +2.2% (−6.3 to +11.5), p = .67 | −7.1% (−13.0 to −0.9), p = .063 | +3.8% (−5.1 to +13.4), p = .22 |
| Length, same type and clicks | +3.1% (−4.1 to +10.9), p = .49 | −2.2% (−16.3 to +14.2), p = .82 | −17.1% (−46.7 to +29.0), p = .20 |
| Repeats of a type beyond chance | −2.1 points (−6.0 to +1.8), p = .41, 178 dates | −2.5 points (−10.0 to +5.0), p = .59, 56 dates | order of calls unknown |

The limit was p < .0167 in the Pacific. No measure came near it, so the second step of the plan did not apply. A second program turns the wind among the working days of each expedition, which keeps the crew's choice of days. It finds nothing (p from .30 to .80).

The only figure that leans is fewer clicks in the Mediterranean wind. That is the direction of **loss**: faint clicks at the end of a call drown and the call is noted as shorter. It does not pass and we make no claim.

## What this excludes

Before looking we planted changes at the wind of other years. In the Pacific a change of 20% from 3 to 10 m/s was found in 93% of tries for clicks and 98% for length, one of 10% in 40% and 47%. Ten points more repeats were found in 97%, five in 37%. **So a change of a fifth is unlikely and one of a tenth stays possible.**

## What to preserve

- Shared weather is not a ready explanation for whales that sound alike on one day.
- `wind.csv.gz` holds the wind for all 47 expeditions and eleven other years. It can serve other tests on these dates.

**Next decisive test.** Loudness against noise on the same recording. Calling louder is the first thing animals do in noise, and no catalogue holds it. A calibrated recorder on the bottom hears the wind and the whales together.

## Limits

- Nine of ten Pacific dates had less than 6.3 m/s. The step to 10 m/s is mostly an extension from weaker winds.
- One figure for the wind of a day and a quarter of a degree. The lee of Dominica is calmer than the cell.
- Whales can call below part of the noise.
- Boats near the whales are another source of noise, not measured here.
- S02 names calls of 3 to 10 clicks only. The others have their number of clicks as type. The first output counted them all as one type and gave −2.7 points (p = .28).
- The table of the Pacific has 3,077 calls on 33 days whose numbers start with letters. They are used here.
- All three catalogues have served other questions here.
