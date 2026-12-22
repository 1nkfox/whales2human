# Marking errors do not explain most rare coda types

**Exploratory: every row of this table was already read by many pages.** The checks are planted worlds and shuffles, not new dates.

Our idea was that many rare sperm whale coda types are common types with one click missed or added when the recording was marked. **At the error rate measured off Dominica it fails.** If 5% of all codas had a wrong click count, that would make at most 325 of the 3,674 rare rows, or 9%. No rare type would be made in full. The other 91% need another explanation.

The error rate of this Pacific table is unknown. Even with errors in 30% of codas, as many as an automatic detector leaves incomplete, about half of the rows would remain.

T-NEWPR · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · @yesetsissenov, prepared with Claude Code (Claude Opus 5.6) · 2026-12-22 · parent [#1554](https://github.com/DenisSergeevitch/whales2human/pull/1554) ·
[plan, committed before the score but not public](../../experiments/rare-types-plan.md) · [program](../../experiments/rare_types.py) · [output](../../experiments/rare-types-results.txt) · [error counts](../../experiments/rare-types-supply.txt) · [second program](../../experiments/rare_types_check.py) · [how to repeat](../../experiments/README.md#rare-types)

## How many rare rows can errors make?

[S02](../../SOURCES.md#s02-pacific-codas) has 29 types of 4 to 9 clicks that each hold under 5% of the codas of their click count. We gave every coda in the table one error, any click alike, and looked which type the result was nearest to. A type never gets more rows than it has.

| Codas with a wrong count | All missed clicks | All added clicks | The worse of the two for each type |
| --- | ---: | ---: | ---: |
| 2.7%, measured on two Dominica tags | 3.5% | 3.6% | 4.8% |
| **5%, upper limit there** | **6.4%** | **6.7%** | **8.8%** |
| 10% | 12.7% | 13.4% | 17.5% |
| 20% | 24.3% | 26.7% | 34.0% |
| 30%, automatic detector | 35.5% | 38.9% | 49.3% |

Assigning each result to the type with the nearest median, not the nearest coda, gives 10.4% at 5% and 51.0% at 30%. This count was added after the plan, which had fixed a cruder version (8% at 5%).

## Then why do some look like trimmed common types?

Because coda rhythms resemble each other. A rare coda matches if a common type on the same date, with one click left out, equals it within 10% on every gap.

- **Better than chance.** 15.3% of rare rows match with a missed click, against 1.8% (0.6 to 3.9%) if rare types had rhythms of their own. With an added click it is 32.3% against 10.9% (7.8 to 14.6%).
- **But common types match even more.** Put through the same search, 34 of 44 common types beat chance, and 14 of 29 rare ones. The best parent matches 20% of a common type and 8% of a rare one. So a match is no sign of an error.
- **The clearest case cannot be an error.** Type 512, five slow even clicks, looks like type 62, six slow even clicks, without the last. That would need the last click missed in 36% of all codas of type 62.

**Which click?** The best one is the first or last in 12 of 19 rare types with any match for missed clicks (5.9 expected if all clicks were alike). That fits faint end clicks. But common types show it more strongly, 35 of 40 (10.9 expected), so it more likely reflects shorter and longer forms of one rhythm.

**Same recordings?** Slightly. With the parent chosen on other dates, it ranks at .62 (missed, p .052) and .70 (added, p .001) among common types of its count for sharing dates with the rare type, where .50 is chance. Within five places in a date's list it is .68 (p .012) and .63 (p .034). How much more often the parent is there is small: median ratios .97 to 1.21.

## Type by type

"62, last: 67% (20%)" means that 67% of the rare codas equal a coda of type 62 without its last click, and that independent rhythms reach 20% in one world of 20. **Bold** passes after correction for all types and both directions, followed by the share of parent codas that would need the error. The last column is the share of the type that errors in 5% of codas could make, whichever kind makes more.

| Type | Codas | Median gaps, ms | Click missed in | Click added to | At most, at 5% errors |
| --- | ---: | --- | --- | --- | ---: |
| 41 | 22 | 288 758 551 | none | none | 17% |
| 410 | 37 | 450 200 200 | none | 312, first: 5% (32%) | 58% |
| 44 | 92 | 174 95 109 | 51, 2nd: 2% (8%) | 33, 2nd: 42% (83%) | 8% |
| 46 | 168 | 235 146 484 | none | 33, last: 71% (58%) | 2% |
| 47 | 111 | 39 40 228 | none | 312, 2nd: 23% (23%) | 15% |
| 48 | 117 | 358 454 202 | none | 39, last: 13% (19%) | 2% |
| 49 | 156 | 165 257 665 | none | 35, last: 23% (19%) | 13% |
| 511 | 176 | 50 141 234 416 | 614, last: 2% (3%) | 43, 2nd: 7% (5%) | 7% |
| 512 | 233 | 289 287 287 284 | **62, last: 67% (20%)**, 35.9% | 42, first: 18% (14%) | 3% |
| 513 | 292 | 236 213 190 216 | 66, last: 5% (2%) | 414, first: 11% (7%) | 12% |
| 514 | 244 | 109 88 179 207 | 610, 4th: 1% (3%) | 411, first: 14% (28%) | 7% |
| 52 | 324 | 199 207 249 301 | 613, first: 8% (5%) | 411, first: 8% (10%) | 12% |
| 53 | 270 | 74 86 112 176 | **64, first: 9% (4%)**, 8.7% | 45, first: 8% (7%) | 6% |
| 54 | 149 | 138 193 421 580 | 611, first: 25% (11%) | **43, last: 16% (5%)**, 6.6% | 9% |
| 55 | 116 | 328 212 261 632 | 610, 2nd: 3% (10%) | 43, 3rd: 8% (4%) | 13% |
| 56 | 76 | 28 30 38 196 | 64, 5th: 7% (4%) | 45, 3rd: 5% (9%) | 4% |
| 57 | 237 | 155 126 190 618 | 611, first: 3% (5%) | 42, last: 22% (7%) | 4% |
| 58 | 152 | 75 85 81 80 | 66, first: 29% (18%) | 42, last: 9% (24%) | 2% |
| 612 | 92 | 392 326 307 296 307 | 74, first: 7% (0%) | 51, first: 1% (1%) | 8% |
| 65 | 43 | 51 157 201 754 643 | none | none | 0% |
| 67 | 92 | 196 219 243 223 239 | 79, first: 7% (1%) | 51, 5th: 3% (5%) | 18% |
| 69 | 96 | 52 204 248 332 340 | 77, first: 6% (3%) | 51, 2nd: 1% (1%) | 2% |
| 710 | 104 | 131 127 150 165 319 582 | 83, last: 1% (0%) | **611, first: 18% (1%)**, 4.8% | 14% |
| 713 | 40 | 30 36 122 195 186 176 | none | 61, 3rd: 15% (28%) | 2% |
| 714 | 55 | 172 151 152 391 550 565 | none | **611, last: 33% (0%)**, 4.6% | 7% |
| 75 | 2 | 1480 1498 1484 1487 1489 1542 | none | none | 0% |
| 76 | 82 | 244 237 210 232 251 258 | 89, 3rd: 2% (1%) | 61, first: 1% (2%) | 24% |
| 78 | 57 | 268 157 149 150 156 172 | 84, 2nd: 49% (14%) | **62, first: 60% (14%)**, 7.8% | 10% |
| 87 | 39 | 143 125 115 129 193 241 575 | **93, 8th: 3% (0%)**, 1.1% | none | 11% |

**By the frozen rule three types "can be errors":** 87, 710 and 714 (198 rows). None is convincing. In type 87 a single coda matches. Types 710 and 714 both need the same parent, 611, with an extra click at the start in 4.8% and at the end in 4.6% of its codas. Together that is over 5%. Types 512, 53, 54 and 78 match better than chance but need too many errors.

## Where it is weak

- **The 5% is borrowed.** It comes from 402 Dominica calls ([#1554](https://github.com/DenisSergeevitch/whales2human/pull/1554)). The Pacific recordings go back to 1978 and were marked by several teams. The [authors](https://doi.org/10.1073/pnas.2201692119) left out two-click codas because datasets marked them inconsistently.
- **Errors are assumed alike in all types and dates.** A single badly marked date could hold more.
- **The search cannot clear a single type.** When all rare codas that had a possible parent on their date were planted as errors, it noticed 59% of types. So a type without bold is undecided by the match alone. The last column does not depend on the search.
- **Our estimate of the share explained is not usable.** Read against planted worlds, the matches would mean errors in 40% of rows (missed) or 53% (added). That reading assumes rare rhythms are otherwise unrelated to common ones, and the common types show that this is false.
- **Faint or distant callers were not tested.** The table has no loudness, no caller and no time of day.
- **Two or more errors in one coda** were not tried.

## What this does not say

That the rare types are real calls of whales. Several, such as 52 and 513, are spread thinly over 100 dates and may be leftovers of the sorting method. Two more labels (3 rows) belong to another click count and were left out as slips. Nothing here concerns meaning or listeners.

A second program with other code, standard library only, finds the same parents and the same 562 and 1,185 matching rows. It does not repeat the error counts.

**What would settle it:** mark a few hundred Pacific codas again from sound, types 512, 710 and 714 first, without seeing the first marks.
