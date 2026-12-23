# T-2358 · Do phrases of three different codas come back on other days?

**Not supported in the Pacific.** If sperm whales had set phrases, the same three different codas would return in the same order weeks later. They return 4,934 times, against 4,899 when the third codas are shuffled and every pair is kept (p = .35). No single phrase stands out. Phrases planted in about one run of 200 would have shown.

@crimeacs with Claude (Opus 5.6) · 23 December 2026 · [#2358](https://github.com/DenisSergeevitch/whales2human/pull/2358) · **Exploratory**, both tables were used here before · [Plan, public before the score](../../experiments/phrase-return/plan.md) · [Output](../../experiments/phrase-return/real.txt) · [Second program](../../experiments/phrase-return/check.txt) · [Replay](../../experiments/README.md#phrase-return)

## The test
Take every run of three different coda types, A B C, equal neighbours counted once. Count how often the same A B C is found in the same clan on two dates more than 30 days apart. Then let codas in the third place trade places within the clan, date, middle coda and a stretch of 20 calls. Pairs of codas and returns of the kind A B A stay as they are.

| [S02](../../SOURCES.md#s02-pacific-codas), seven clans, 193 clan dates | Runs | Returns | Shuffled, 95% range | p |
| --- | ---: | ---: | ---: | ---: |
| **All** | 10,617 | 4,934 | 4,899 (4,707 to 5,085) | .35 |
| Types two clicks or more apart, against missed clicks | 826 | 81 | 76 (71 to 81) | .12 |
| Without the largest clan date | | 3,175 | 3,165 | .40 |

The planned rule: p above .05 in the first row means not supported. The second program reads the table and shuffles in its own way: 4,934 against 4,893, p = .29.

**One caller at a time, Dominica** ([S19A](../../SOURCES.md#s19a-retagged-deployment)): 19 returns against 16.9 (p = .15) from 184 runs. Too few to decide, as the plan said.

## After the score
88% of the returns come from the Regular clan, so we looked at it alone and at the six others. Planted phrases, 10 runs each:

| | Real order | p | Planted: moved calls, found |
| --- | ---: | ---: | --- |
| Regular clan | 4,356 v 4,308 | .29 | 19: 4 of 10 · 32: 9 of 10 · 51: 10 of 10 |
| Six other clans | 578 v 592 | .84 | 11: 2 of 10 · 20: 8 of 10 · 29: 10 of 10 |

## What this does not show
- **Rare phrases** can be missed, and so can phrases where the third coda had no other to trade with (4,780 of 10,617 runs).
- **Longer phrases**, or phrases with a repeat inside, were not tested.
- **Who called is unknown** in S02. A phrase that one whale makes while others call would be broken up.
- **Order inside a day is another question.** [#1805](https://github.com/DenisSergeevitch/whales2human/pull/1805) and [#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852) found some. This says only that it is not the same three codas from one month to another.

**Worth trying next:** several weeks of the same whales with the caller known.

## Credit
Codas: Hersh, Gero, Rendell, Cantor, Weilgart and colleagues (S02); Assayag, Gero, Paradise, Diamant and the Dominica Sperm Whale Project (S19A). The order of the Pacific calls follows @boris-timofeenko in #1805. The rule for one tag a day follows [T-1111](coda-context.md).
