# T-PENDING · Does an unfamiliar call come back the same day?

**More often than slips would, but by the planned rule undecided.** Of 2,437 Pacific calls unlike anything heard on other days, 19.2% have a twin on their own day. If they were slips of the usual calls of that day, about 10.0% would. The excess is **9.2 points and the plan asked for 10**. Under other ways of splitting the dates it is above 10 in 10 of 20.

So roughly one unfamiliar call in ten is repeated beyond what slips give. Most have no twin, and nothing here tells whether those are slips, marking errors or rare calls.

2026-12-23 · exploratory, reused tables · @makifag with Claude Opus 5.6 · [#PENDING](https://github.com/DenisSergeevitch/whales2human/pull/PENDING) · [Plan before scoring](../../experiments/odd-calls-plan.md) · [Replay](../../experiments/README.md#odd-calls) · [S02](../../SOURCES.md#s02-pacific-codas), [S01](../../SOURCES.md#s01-dominica-dialogues)

## Why ask

Calls that fit no type are usually put aside. A slip or a marking error should not come back. A real call should. [T-1794](../failed/slips.md) looked for whales that break a call off and start again. [T-1682](https://github.com/DenisSergeevitch/whales2human/pull/1682) asked whether rare types are common ones with a missed click. [T-2020](https://github.com/DenisSergeevitch/whales2human/pull/2020) found that near-identical calls share dates more than chance over all calls. We ask it of the unfamiliar ones only.

## What we did

- **Alike:** same number of clicks, no gap differs by more than 15% of the mean gap.
- **Unfamiliar:** nothing alike, in any clan, on the other half of the dates. Dates are dealt in turn, so neighbouring days part and a form used for days is familiar.
- **Twin:** another unfamiliar call alike, of the same clan, place and day. Copies within 2 ms do not count.
- **Slips:** each unfamiliar call is replaced by a randomly distorted usual call of its own day, just far enough to be unfamiliar.
- Calls that differ from a usual call of the day by **one missed or added click** are taken out first. That leaves 2,437 of 3,445.

## Result

| | Calls | With a twin | Slips, mean (most of 200) | Dates shuffled, mean (most of 1,000) | Shuffled inside a year |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Pacific, planned** | 2,437 | **19.2%** | 10.0% (12.9%) | 13.6% (14.9%) | 15.0% (16.3%) |
| Pacific, one-click cases kept | 3,445 | 24.9% | 12.2% (15.1%) | 18.2% (19.3%) | 19.9% (20.9%) |
| Dominica, second table | 652 | 11.5% | 5.9% (8.9%) | 6.7% (9.4%) | 9.0% (10.6%) |

All seven Pacific clans lie above their slips: FP 45% against 21%, PALI 20 / 11, REG 19 / 5, PO 13 / 5, RI 11 / 10, SH 11 / 7, SI 11 / 1. The test would have seen a clear case: with 30% of the calls made copies it gives the first reading in 50 of 50 worlds.

**Planned reading: a small excess, undecided.** Every condition holds but the 10 points.

**After the score:**

- **The split matters.** Over 20 other splits the Pacific excess is 9.9 points on average (7.5 to 12.1), and Dominica 4.1 (−0.6 to 9.8). So the Dominica result does not stand alone.
- **A few days matter.** Without the five days with most twins, in the real calls and in the slips, the Pacific excess is 7.9 points (5.7 to 9.9).
- **Other limits.** At 10% likeness 16.8% against 7.8%, at 20% likeness 19.6% against 12.5%. In each of these one clan falls below its slips (RI, then SH).

## Whose calls are they?

Off Dominica 78 pairs of twins have two named callers, and **in all 78 it is one whale**. This sounds stronger than it is: 71 of the pairs are seven-click calls of one whale, 5722, on 12 February 2010. The planned comparison with shuffled names (55%, at most 86%) therefore rests on one whale and one day.

## What it means

- Do not treat all unclassified calls as noise. Some are forms that a whale or a group used several times that day and that the rest of the catalogue lacks.
- It is no evidence of new words. A whale with its own steady way of making a usual call, or a day measured in its own way, gives twins too.

## Limits

- The slips are independent of each other. Slips that always go the same way are not excluded.
- Part of the clustering is by place and season: with dates shuffled inside a year the excess is only 4.2 points.
- The Pacific table has no callers and no times. A twin may come from the same bout or an answer.
- Both tables have served many tests here. How many calls are unfamiliar was seen before the plan, twins were not.
- 36 Pacific calls that carry only the year 1992 are left out.

## Independent check

[odd_calls_check.py](../../experiments/odd_calls_check.py) uses the standard library, shares no code and checks the SHA-256 itself. It gives the same numbers of calls and the same shares in both tables, with close shuffles. Its first version kept the 36 calls dated only 1992. This changed the split and gave 20.8%, which led us to try other splits. It does not repeat the slip worlds. The same agent wrote both.

## What would settle it

New recordings with caller names and times. Frozen now: calls unfamiliar to this table by the rule above, one-click cases removed, twins only from bouts at least 10 minutes apart. Real if the share is 10 points above slips and no single whale gives more than a third of the twins.

## Credit

Hersh, Gero, Rendell, Cantor, Weilgart and colleagues for the Pacific calls. Sharma, Gero and colleagues, Project CETI and the Dominica Sperm Whale Project for the Dominica calls.
