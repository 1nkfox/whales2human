# T-2113 · Does an unfamiliar call come back the same day?

**Mixed. In two oceans yes, in the Mediterranean no.** Two later tables were scored by a rule fixed before: the Eastern Caribbean repeats the lead (excess over slips 26 points), the Mediterranean does not (−0.2). Part of the Caribbean excess comes from groups met on one day only, whose whole dialect is unfamiliar. See [below](#two-other-tables).

**The first table, Pacific: more often than slips would, but by the planned rule undecided.** Of 2,437 Pacific calls unlike anything heard on other days, 19.2% have a twin on their own day. If they were slips of the usual calls of that day, about 10.0% would. The excess is **9.2 points and the plan asked for 10**. Under other ways of splitting the dates it is above 10 in 10 of 20.

So roughly one unfamiliar call in ten is repeated beyond what slips give. Most have no twin, and nothing here tells whether those are slips, marking errors or rare calls.

2026-12-23 · exploratory, reused tables · @makifag with Claude Opus 5.6 · [#2113](https://github.com/DenisSergeevitch/whales2human/pull/2113) · [Plan before scoring](../../experiments/odd-calls-plan.md) · [Replay](../../experiments/README.md#odd-calls) · [S02](../../SOURCES.md#s02-pacific-codas), [S01](../../SOURCES.md#s01-dominica-dialogues)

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

## Two other tables

[Second plan](../../experiments/odd-calls-plan.md#second-plan-two-other-tables-23-december-2026), committed in b3988a01a before any twin in them was counted. Each number is a mean over 20 splits of the dates. A table repeats the lead if the excess is 5 points or more and if it holds in 18 of 20 splits, also without the five richest days. With 10% planted copies the share rises by about 12 points in both.

| | With a twin | Slips | Excess (20 splits) | Without the five richest days | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| [Eastern Caribbean](../../SOURCES.md#s28v-caribbean-repertoires), 1981–1995 and 2018–2020 | 41.7% | 15.7% | **+26.0** (22.6 to 30.3) | +14.2 (11.2 to 21.8) | Repeats |
| [Mediterranean](../../SOURCES.md#s782m-mediterranean-dialects), 2003–2021 | 5.8% | 6.0% | **−0.2** (−1.7 to 1.4) | −1.0 (−2.1 to 0.6) | Does not |

**By the rule: mixed.**

**Why so many in the Caribbean?** Looked at after the score. In one split two days hold over half of the twins: Atlantic Panama on 10 May 1993 and the Gulf of Mexico on 7 June 1992. Each place has one day in the table. There a twin only shows that we never met this dialect again. So we divided the days by how many of their calls are unfamiliar:

| Excess over slips, points | Under 10% of the day unfamiliar | 10 to 30% | 30% or more |
| --- | ---: | ---: | ---: |
| Pacific | +13.4 | +14.3 | +7.0 |
| Eastern Caribbean | +9.7 | +17.4 | +37.8 |
| Dominica | +3.5 | +4.0 | +6.0 |
| Mediterranean | −1.4 | −2.4 | +3.5 |

Groups met once inflate the Caribbean number. They do not explain all of it, and they do not explain the Pacific: an excess is left on days when nearly all calls are familiar. In the Pacific that cell has about 195 calls, in the Caribbean 139.

## Usual calls at another speed

@sergey-nechaev recounted the Pacific table with a separate program, slip worlds included, and found that 448 of the 2,437 calls (18%) are a usual call of the day at another speed. We get the same: 41% of them have a twin, against 14% of the others. They should not count as forms that the catalogue lacks. Without them, in the real calls and in the slips, 13.6% have a twin against 4.6%, and in the Caribbean table (one split) 31.9% against 6.5%.

The same review tried slips that change the speed of the whole call. With the share of common speed seen in familiar calls (24%) the Pacific excess is 8.7 points. Slips would explain all of it only if about 80% of their variation were common speed.

## Whose calls are they?

Off Dominica 78 pairs of twins have two named callers, and **in all 78 it is one whale**. This sounds stronger than it is: 71 of the pairs are seven-click calls of one whale, 5722, on 12 February 2010. The planned comparison with shuffled names (55%, at most 86%) therefore rests on one whale and one day.

## What it means

- Repeats of unfamiliar calls are not a rule for all sperm whales. In the Mediterranean, slips are enough. Why is open: a smaller or better covered repertoire, or other marking.
- Do not treat all unclassified calls as noise. Some are forms that a whale or a group used several times that day and that the rest of the catalogue lacks.
- It is no evidence of new words. A whale with its own steady way of making a usual call, or a day measured in its own way, gives twins too.

## Limits

- The slips are independent of each other. Slips that always go the same way are not excluded.
- Part of the clustering is by place and season: with dates shuffled inside a year the excess is only 4.2 points.
- The Pacific table has no callers and no times. A twin may come from the same bout or an answer.
- All tables have served many tests here. How many calls are unfamiliar was seen before the plan, twins were not.
- 36 Pacific calls that carry only the year 1992 are left out.

## Independent check

[odd_calls_check.py](../../experiments/odd_calls_check.py) uses the standard library, shares no code and checks the SHA-256 itself. It gives the same numbers of calls and the same shares in both tables, with close shuffles. Its first version kept the 36 calls dated only 1992. This changed the split and gave 20.8%, which led us to try other splits. It covers all four tables and does not repeat the slip worlds. The same agent wrote both. The recount by @sergey-nechaev is by another program and repeats the slip worlds for the Pacific (9.9% there, 10.0% here).

## What would settle it

New recordings with caller names and times. Frozen now: calls unfamiliar to this table by the rule above, one-click cases and usual calls at another speed removed, only groups met on at least three days, twins only from bouts at least 10 minutes apart. Real if the share is 10 points above slips and no single whale gives more than a third of the twins.

## Credit

Hersh, Gero, Rendell, Cantor, Weilgart and colleagues for the Pacific calls. Sharma, Gero and colleagues, Project CETI and the Dominica Sperm Whale Project for the Dominica calls. Vachon, Hersh, Rendell, Gero and Whitehead for the Caribbean and Hersh, Alexiadou, Brotons, Cerdà, Pirotta, Frantzis and Rendell for the Mediterranean calls. @sergey-nechaev for the recount.
