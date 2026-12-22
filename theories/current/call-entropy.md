# T-1805 · The order of calls holds information beyond repeats, and it reads the same backward

**In all seven Pacific clans the next call is easier to guess than repeats alone allow.** Order takes 0.28 to 0.69 bits off the 1.9 to 3.2 bits of a call. With every repeat cut out, the true order is still 0.10 bits a call below shuffled ones (z = 11, second program z = 10.5). **But nothing in it points forward as a grammar would.** Read backward, the records look the same.

**Corrected the same day:** a missed click turns a six into a five among sixes and makes such order too. With calls one click apart cut out, 0.029 bits remain (z = 4.0), clear in three clans of seven (SH, SI, FP) and near zero in PO, REG and RI. So "all seven" holds for the tables and not surely for the whales.

2026-12-23 · exploratory, on spent tables · test 1 passed, test 2 did not · @boris-timofeenko · [#1805](https://github.com/DenisSergeevitch/whales2human/pull/1805) · [Plan](../../experiments/call-entropy/plan.md) in [6bdcd1e](https://github.com/boris-timofeenko/whales2human/commit/6bdcd1e377f68fc234fbee69ff69a8f54db96731), before any order was scored · [Output](../../experiments/call-entropy/results/)

## Why ask

Shuffle the words of a book and the next one is harder to guess. In every language family tested the loss is about 3.5 bits a word ([Montemurro and Zanette 2011](https://doi.org/10.1371/journal.pone.0019875)). For sperm whales it is known off Dominica that a caller's last call predicts its next, mostly because it repeats ([T-1111](../failed/coda-context.md), [T-540](coda-order.md)). We asked the same of seven other clans, and what is left once repeats are out.

## Entropy with and without order

Each call gets a letter by its click count and its rhythm. Entropy comes from the lengths of the shortest strings not seen before.

| Clan | Bits a call, day shuffled | True order | Order takes | Repeats out: order still takes |
| --- | ---: | ---: | ---: | ---: |
| FP | 2.80 | 2.11 | 0.69 | 0.152 |
| PALI | 2.98 | 2.47 | 0.52 | 0.075 |
| PO | 2.87 | 2.54 | 0.33 | 0.063 |
| REG | 1.92 | 1.50 | 0.43 | 0.056 |
| RI | 3.15 | 2.86 | 0.28 | 0.110 |
| SH | 2.79 | 2.35 | 0.44 | 0.097 |
| SI | 2.60 | 2.05 | 0.55 | 0.115 |
| Dominica, one caller at a time | 2.09 | 1.26 | 0.83 | 0.167 |

190 day sequences and 23,348 calls in the Pacific, 41 sequences and 3,267 calls off Dominica. The last column compares with swaps inside blocks of ten calls that never put two like calls side by side, so neither repeats nor drift over the day count. Each clan passes alone (p ≤ .01).

**It is not the human constant.** Among languages entropy varies and the information in order hardly does. Among these clans it is the reverse: a spread of 13% for entropy and 27% for order. No vote was planned on this.

## No direction

| Forward against backward | Statistic | By chance | p |
| --- | ---: | ---: | ---: |
| Seven Pacific clans | 1,053 | 1,055 | .52 |
| Second program, other letters | 2,102 | 2,151 | .89 |
| Dominica, one caller at a time | 171 | 156 | .035 |

A rule "after A comes B" makes a record that differs from itself read backward. Planted in 12% of calls it gives p = .001 here, in 6% only p = .06. That was measured after the score. So a common rule is excluded and a rare one is not. The value for Dominica would not pass the limit of .025.

## What the order is made of

Looked at after the score.

- **Return.** After one other call the first one comes back in 20 to 29% of cases, against 15 to 26% in shuffles, in every clan. In the Pacific two whales that each keep to their own call and take turns would do that. Single callers off Dominica do it too, 28% against 20%.
- **More than return.** With every A B A cut, and forbidden in the shuffles as well, 0.043 bits remain (z = 6.1).
- **Not only drift within minutes.** Shuffles in blocks of four leave 0.053 bits (z = 7.4).
- **Not made by our letters.** With click counts alone 0.053 bits (z = 9.7).

- **Partly near-equal calls.** Neighbours one click apart were cut to one call, and forbidden in the shuffles. With click counts as letters the order then takes 0.029 bits in place of 0.053. By clan: SH 0.059, SI 0.071, FP 0.048, PALI 0.022, PO 0.004, REG 0.000, RI −0.004. The cause may be missed clicks or whales that vary a call by a click. This check came from [#1813](https://github.com/DenisSergeevitch/whales2human/pull/1813).

**The simplest reading:** a whale moves back and forth among a few calls that go together for a while. That is a set of the moment and not a sentence. Slow change shorter than four calls, or groups of whales heard by turns, would look the same.

**Next decisive test.** Single callers of another clan. Frozen: with repeats and neighbours one click apart cut out, A B A is more common than in shuffles inside blocks of ten, and the record does not differ from itself read backward at p < .025.

## What to preserve

- Test a record against itself read backward before calling order a grammar.
- When a pattern is cut from the record, forbid it in the shuffles too. Our first run did not, and gave 0.063 in place of 0.043 bits.

## Limits

- Nobody knows who called in the Pacific table. Its call numbers follow time in 89 to 98% of steps, and pauses are unknown.
- These bits say how hard a call is to guess and not what it means. Estimates by strings run high in short records, so compare rows and not with other studies.
- Dominica was part of earlier tests by others with the same trend. It is no new evidence there.

## Credit

Pacific calls: Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). Dominica: Assayag, Gero and colleagues, [S19A](../../SOURCES.md#s19a-retagged-deployment). The question owes to @crimeacs and @kolascoco, whose pages are linked above. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
