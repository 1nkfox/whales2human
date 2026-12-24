# T-NNNN · Two whales told apart at 99.4%: it holds on new days, for an unusual pair

**The published result holds, and we expected it not to.** In 2019 a network told two Dominica sperm whales apart by the timing of their
codas with 99.4% accuracy. The authors say openly that it was scored on the same 516 codas it had learned from. We left out whole days
instead. A simple rule still named the right whale for 95% of the codas and the authors' network, rebuilt, for 97%. Counting every day
equally, both score about .98 and .97. None of the other 41,183 ways to deal the names to the days did as well (p = .00002).

**But this pair is the easiest of the ten we could check.** One of the two whales, 5722, known as Fingers, mostly makes four-click and
seven-click codas. The other mostly makes five-click codas. The number of clicks alone gets 89%. For the seven pairs of
family members without Fingers the middle score is .78, where .50 is guessing. So "99.4%" should not be read as how well sperm whales
can be told apart.

[#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · @solucas1 with Claude Code · design by Claude Fable 5.2, work by Claude Opus 5.6 ·
24 December 2026 · exploratory, reused recordings · [plan, public before the score](../../experiments/two-whales/plan.md) ·
[how to repeat](../../experiments/README.md#two-whales)

The claim is from Bermant, Bronstein, Wood, Gero and Gruber 2019,
[Deep Machine Learning Techniques for the Detection and Classification of Sperm Whale Bioacoustics](https://doi.org/10.1038/s41598-019-48909-4).
This page checks only its whale identification.

## Why we doubted it

A network can score high on codas it has already seen for reasons that have nothing to do with the whale. It can memorise them. It can
recognise the day, since 196 of the 516 codas come from 12 February 2010. Or it can recognise the year.

| Doubt | Test | What we found |
| --- | --- | --- |
| It memorised the codas | Same network, names dealt to the days at random, scored on its own codas | 68% to 90%, mean 78%, in ten runs. The real names gave 99.6% in each of three runs. So this way of scoring starts far above 50%, but memory alone did not reach 99% |
| It recognised the day | Whole days left out | Score .980, against a mean of .485 for shuffled names |
| It recognised the year | Names traded only between days of one year | None of the other 4,031 ways did as well (p = .0002) |
| It counts clicks | Prediction from the number of clicks alone, days left out | .930, so most of the score is *which* coda, not how it is made |

The score is the share of codas named right, averaged over days and then over the two whales.

## Day by day

23 whale-days on 18 dates. A coda's five nearest neighbours were taken from other dates only.

- **5722:** 285 of 300 codas right. All 13 days at 89% or better.
- **5727:** 205 of 216 codas right. Its 8 scored days are at 87% or better. The lowest is 4 March 2010, 65 of 75.
- **No single day carries it.** Without any one date the score stays between .972 and .984.
- **The rebuilt network** scored .970 on left-out days. Its lowest day is one of four codas, three right.

## Other pairs

This was added after the score, so it is a lead and not a test. We took every named whale with at least five usable days and compared
all pairs inside one family.

| Pair | Unit | Codas | Score | p |
| --- | --- | ---: | ---: | ---: |
| **5722 and 5727, the published pair** | F | 516 | **.980** | .00002 |
| 5560 and 5722 | F | 585 | .971 | .00005 |
| 5151 and 5562 | U | 418 | .934 | .004 |
| 5561 and 5722 | F | 436 | .898 | .0002 |
| 5978 and 5987 | J | 259 | .820 | .017 |
| 5560 and 5561 | F | 421 | .812 | .0006 |
| 5981 and 5987 | J | 243 | .784 | .006 |
| 5561 and 5727 | F | 352 | .721 | .007 |
| 5560 and 5727 | F | 501 | .715 | .003 |
| 5978 and 5981 | J | 256 | .565 | .094 |

The pairs share whales, so these are not ten separate results, and the p values are not corrected for ten looks. Still, nine of ten are
below .05: **choosing between two family members from one coda works better than guessing on days not used to learn.**

[Gero et al. 2016](https://doi.org/10.1098/rsos.150372) had already described Fingers as the female who made the coda `4D` "more
frequently and consistently" than two others of her unit, in every year. The machine-learning paper does not say why it kept these two
whales. Its program removes three others with more than 200 codas each by name, 5560 among them. We do not know the reason.

## What we could not test

- **Whether the two whales make the same coda in different ways.** They share almost no coda types: 5722 has two `1+1+3` codas, 5727
  has 126. The planned check inside one type had 3 codas to work with and abstained, as the plan required. So the result supports a
  personal choice of codas. It says nothing about a personal way of making one.
- **How the names got there.** In the 2016 study a coda was given to the whale whose pulse spacing matched. That does not use the
  rhythm, which is good for this test. We assume the names in this table were made in the same way.

## Limits

- Three families off Dominica, recordings from 2005 to 2010, used by many pages here. Repeating this needs other whales.
- The task is to choose between two known names. It gets harder with more names. [T-1275](caller-by-type.md) reached 28% for one
  `5R1` coda among eight names, against 12.5% by guessing. The two results do not conflict.
- The network was rebuilt in current software from the authors' published program. It gave 99.6% where the paper prints 99.4%.
- The paper says 258 codas for each whale. The table and the program give 300 and 216, which has the same sum. We cannot tell which
  version produced the printed numbers.
- That a coda gives away its caller to a program does not show that whales use it.
- Our first run rounded too coarsely and printed one impossible p of 0. It was fixed and everything run again. No conclusion changed.

## Closest results

[T-1275](caller-by-type.md), [T-1201](../failed/id-verification.md) and [T-1195](individual-repeat.md) ask who called inside one coda
type, on the same dates. The open [#2510](https://github.com/DenisSergeevitch/whales2human/pull/2510) compares names pair by pair inside a
type. None of them scores this paper's claim or uses all codas of a whale together.

## Next

Two family members who share their coda types, on days not in this table. If the score falls to guessing inside one type, what marks a
whale is its choice of codas. If it stays, there is also a personal way of making them.
