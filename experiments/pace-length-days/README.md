# T-1978 · The shared click pace with body length taken out: on the line by our plan, but the real days speak for it

**The page on [shared pace](../../discoveries/shared-pace.md) says that body length does not explain all of the likeness**, +0.37 (0.11 to 0.60). We asked whether that stays above zero when days are few and unlike.

**For four of five kinds of made-up days it clearly does.** Unrelated whales score as high in at most 0.34% of worlds. For very uneven days they do in 2.28%, against a limit of 2.5%. Our plan calls anything from 2 to 3% **on the line**, so there is no verdict by the plan.

**A check chosen after the score leans to the page.** The real days are much less uneven than that fifth kind: 99.9% of its worlds have more uneven days than the real recordings.

@cheack with Claude Code (Opus 5.6) · 2026-12-24 · [#2724](https://github.com/DenisSergeevitch/whales2human/pull/2724) · [Plan](plan.md), public before the score · An audit of rule 3 of the [length test](../adeon/length-plan.md) by @abarsegov, follows [#2721](https://github.com/DenisSergeevitch/whales2human/pull/2721) and [#2722](https://github.com/DenisSergeevitch/whales2human/pull/2722) · Exploratory, no new whales

## Result

We made up whales on the real recordings, days, pairs and lengths, with a known likeness s and a pace that has nothing to do with length. Then the curve in length was taken out as on the page. 20,000 worlds for each s.

| Kind of days | Unrelated whales score as high, test | Allowed s, test | The same, Blake Escarpment, no vote | Allowed s |
| --- | ---: | ---: | ---: | ---: |
| Even | 0.03% | 0.20 to 0.64 | 0.00% | 0.17 to 0.48 |
| Long tails | 0.03% | 0.17 to 0.67 | 0.00% | 0.15 to 0.52 |
| Days in a row alike | 0.03% | 0.20 to 0.65 | 0.00% | 0.18 to 0.50 |
| Uneven | 0.34% | 0.12 to 0.69 | 0.12% | 0.12 to 0.54 |
| **Very uneven** | **2.28%** | **0.01 to 0.76** | 0.95% | 0.07 to 0.61 |

The best s is 0.43 in the test (140 pairs on 46 station-days, published +0.37) and 0.32 at Blake Escarpment (615 on 48, published +0.31). The page's range is too narrow: drawn ranges hold the true s in 82 to 91% of made-up worlds in the test.

## How uneven are the real days?

Chosen after the score. For each day we take how far its whales lie from the usual pace on average, as the logarithm of the mean square, and then the spread of that from day to day ([output](after.txt)).

| | Real | Even days | Uneven, 0.5 | Very uneven, 0.8 |
| --- | ---: | ---: | ---: | ---: |
| Test | 1.11 | 1.02 | 1.32 | 1.61 |
| Blake Escarpment | 0.85 | 0.61 | 1.08 | 1.50 |

So the real days lie between even and uneven, where unrelated whales score as high in under 0.5% of worlds. This measure was picked with the result in view. It should be fixed before the next score of this kind.

## Limits

- **This does not make size a tested rival.** Measured length told almost nothing about pace at these sites, and the page says that errors in length could hide a role of size. That stays.
- The same whale may be in several recordings of a day. Our worlds draw it anew, which makes the ranges somewhat too narrow.
- A shared pace is a matter of place and day. It does not show that whales listen to each other.

## Replay

Python 3.11 or later with numpy (2.5.5 used). No audio or downloads. Each takes under a minute on eight cores.

```sh
python3 -I experiments/pace-length-days/length_days.py --check
python3 -I experiments/pace-length-days/length_days.py --score
python3 -I experiments/pace-length-days/recount.py
python3 -I experiments/pace-length-days/after.py
```

Expected output: [check](check.txt), [score](score.txt), [recount](recount.txt), [after](after.txt). `recount.py` is plain Python, shares no code with the others and gives 0.03, 0.43 and 2.37% for even, uneven and very uneven days.
