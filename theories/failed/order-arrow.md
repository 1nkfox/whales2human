# T-1751 · Does the order of codas have a direction?

**Not shown. An order kept by every clan at once in 56 of 100 cases would usually have been seen.** If codas were combined by rules of order, some pairs should come mostly one way round: A then B, seldom B then A. In the Pacific, the direction seen on a clan's other days guessed which of two neighboring codas came first **49.5%** of the time. A coin gives up to 51.3% (p .73).

**Played backwards, a day of Pacific codas looks the same to this test.** Runs and favorite types remain. They have no direction.

2026-12-22 · exploratory, on tables used many times · @makifag with Claude Opus 5.6 · [#1751](https://github.com/DenisSergeevitch/whales2human/pull/1751) · [Plan before scoring](../../experiments/order-arrow-plan.md) · [Replay](../../experiments/README.md#order-arrow) · [S02](../../SOURCES.md#s02-pacific-codas), [S01](../../SOURCES.md#s01-dominica-dialogues)

## Result

We took two codas in a row of different types from one clan on one day. Each guess is weighed by how far the clan's other days lean. For chance, each day is played backwards or not by a coin. That keeps every pair, run and count and removes only direction.

| Set | Neighbors | Right | Chance, upper 5% | p |
| --- | ---: | ---: | ---: | ---: |
| **Pacific**, 185 clan days | 11,593 | **49.5%** | 51.3% | .73 |
| Dominica, one voice at a time, 205 episodes | 654 | 54.2% | 54.5% | .066 |

The plan gave Dominica no verdict, because even strong rules were seldom found there. Its value is no support and no refutation.

By clan (after the result): FP 48, PALI 46, PO 49, REG 49, RI 48, SH 51, SI 56. Codas 2 and 5 places apart: 50.2% and 49.0%.

## How sure is this?

Before scoring we turned every day by a coin and put some neighbors in one fixed order per clan.

| Neighbors in the fixed order | 50% | 51% | 52% | 52.6% | 53.7% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Found in the Pacific, of 40 | 1 | 3 | 5 | 28 | 40 |

These worlds were made by **swapping neighbors into order, in every clan at once**. That gives 40 of 40 at 53.7%, and the number holds for this procedure only.

After [review](https://github.com/DenisSergeevitch/whales2human/pull/1751) we also planted an order that every neighbor obeys alike. 100 worlds each, same limit of .025.

| Neighbors in the fixed order | 50% | 53.7% | 55% | 56% | 57% | 60% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Every clan at once | 1 | 17 | 58 | 94 | 99 | |
| REG alone | | 3 | | | | 97 |
| SH alone | | 3 | | | | 62 |
| PO alone | | 1 | | | | 15 |

So **an even order of about 56 in 100, kept by every clan at once**, would usually have been found. An order of one clan could be missed even at 60 in 100. An earlier version of this page, and the plan, claimed more.

A second script without shared code gives 49.5% and p .74. It left out 4 sorted days and not 5, because a random shuffle decides about one day on the edge (11,610 neighbors).

## What this does not exclude

- **Order in one speaker.** Pacific neighbors often come from different whales. If only the order within one whale matters, mixing voices hides much of it. The Dominica set has the voices, but too few pairs.
- **A loose order in one clan.** See the table above.
- **Rules of one group or one day**, and rules that depend on the situation. We tested what a clan repeats between days.
- **Meaning without order.** A coda may say something alone.
- Order in the catalogue is taken as order in time, and five days that look sorted by click count are left out.

## What to preserve

**Playing whole blocks backwards** is an exact test for direction. It needs no model of runs, moods or favorite types, and works for any sequence.

**Next test.** Dominica with callers tracked across a day. About 650 neighbors gave no power here. The Pacific test needed thousands.

Related: #1698 found too few cases to test if the order of two forms predicts which returns. [T-1479](greeting.md) compared the ends of a day with its middle.
