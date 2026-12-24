# T-2561 · A change in a clicking whale's loudness after another whale's coda is not shown off Hawaii

@kateryna-che with Claude Code · [#2561](https://github.com/DenisSergeevitch/whales2human/pull/2561) · 24 December 2026 · [Plan, pushed before the score](../../experiments/coda-loudness/plan.md) ([`954545ea1`](https://github.com/kateryna-che/whales2human/commit/954545ea1ab1ee43949cdaa67fec9cd5412bff34)) · [Output](../../experiments/coda-loudness/output.txt) · [Replay](../../experiments/coda-loudness/README.md) · Parents: [T-1415](../current/hawaii-coda-effect.md), [T-1672](hawaii-pause.md)

**No common reaction was seen.** In the 15 seconds after another whale's coda, a whale that was clicking steadily sounded **0.26 dB louder than its own loudness before foretold (−0.40 to +0.91), p .37**. The size of the change, louder or fainter, was usual too: +0.15 dB (−0.25 to +0.55), p .37. **Three listeners in ten turning away by 10 dB would have been found in about 95% of trials. One in five would be missed in about four of ten.**

Exploratory: four encounters, all used before for other questions.

## Why loudness

A sperm whale's click is a narrow beam. When the whale turns its head, the same click reaches us much louder or fainter. So loudness is a rough sign of a turn, and it can be read from a towed array without a tag. The array also gives each sound a direction, and direction alone says who made the coda and who was listening.

Others asked whether the listener changes its pace ([T-1415](../current/hawaii-coda-effect.md), undecided) or pauses ([#2256](https://github.com/DenisSergeevitch/whales2human/pull/2256), not seen). We found no test of its loudness. The nearest open one is [#2387](https://github.com/DenisSergeevitch/whales2human/pull/2387) by @tot1342: does a whale's *next coda* sound more like the coda it has just heard? That was not confirmed, off Hawaii either, and it carries the same warning from the other side: a whale that turns toward the caller would look the same as one that changes its voice.

## Result

132 codas with 375 listeners. A listener is chosen by its clicks before the coda alone. Clicks that are due and not heard count as zero, so a whale that falls silent stays in.

| Change against the listener's own past | After the coda | The 15 s before the coda |
| --- | ---: | ---: |
| **Louder (+) or fainter (−)** | **+0.26 dB (−0.40 to +0.91), p .37** | +0.07 (−0.60 to +0.73), p .83 |
| Size of the change, either way | +0.15 dB (−0.25 to +0.55), p .37 | +0.04 (−0.34 to +0.41), p .83 |

Chance comes from moving the codas by 1 to 10 minutes within the same recording. Intervals are the 97.5% limits of those moved worlds. They speak of these recordings and not of all whales.

| Encounter | Codas | Listeners | Louder or fainter, dB | Size, dB |
| --- | ---: | ---: | ---: | ---: |
| 16 July | 34 | 104 | +0.25 | +0.31 |
| 31 July | 13 | 24 | −0.71 | −0.70 |
| 18 September | 35 | 78 | +0.19 | +0.06 |
| 28 October | 50 | 169 | +0.56 | +0.33 |

Without any one encounter the first number is +0.07 to +0.36. With encounters counted equally it is +0.09.

## Trying to break it

All chosen after the score ([checks](../../experiments/coda-loudness/checks.txt), 299 moves).

| Look | Louder or fainter, dB | p |
| --- | ---: | ---: |
| 5 s after the coda in place of 15 | +0.13 (−0.56 to +0.83) | .68 |
| 30 s after | +0.02 (−0.58 to +0.61) | .93 |
| only codas after 30 s without another | +0.07 (−0.63 to +0.76) | .83 |
| listener at least 3 ms, about 7°, from the caller | +0.25 (−0.46 to +0.95) | .51 |

The size of the change is not unusual in any of them. The smallest p is .10, at 30 s.

**The test is weaker than the plan said.** Following a direction 0.6 ms beside the listener, where it is not, still collects 29% of the clicks that are due. They come from other whales. So some clicks credited to a listener after the coda are not its own and would not change with it. [With 30% such clicks](../../experiments/coda-loudness/foreign.txt):

| Planted | Plan | With 30% foreign clicks |
| --- | ---: | ---: |
| one in ten 10 dB fainter | 37% | 16% |
| one in five 10 dB fainter | 91% | 60% |
| three in ten 10 dB fainter | 99% | 95% |
| one in five silent | not tried | 94% |

**A second program agrees.** It was [written from the plan](../../experiments/coda-loudness/recount.py) by the same agent and shares only the coda finder that the plan names. It gets the same 132 codas and 375 listeners, +0.27 dB (p .36) and +0.14 dB (p .37). That checks the arithmetic and not the design. After a request at review the [four click tables](../../experiments/coda-loudness/clicks/) were added on 24 December, so every number here can be recomputed without the audio. No number changed.

## What this does not show

- **Not that whales ignore codas.** A reaction by one listener in ten, one of a few dB, or one that is louder by up to 0.9 dB on average is not excluded.
- **Turns either way are poorly covered.** If one in five turned by 10 dB, some towards us and some away, the plan's own power was 59%, and foreign clicks lower it.
- **Close companions are not tested.** Whales less than about 2° apart are one direction here.
- **Hearing is unknown,** and so are the distances. Some listed codas are chance runs of clicks ([T-1539](../../experiments/hawaii-codas-card.md)), which hides part of any effect.
- Loudness is only a sign of a turn. Two of the four encounters hold 73% of the listeners.

## Next decisive test

A listener with a movement tag, so that a turn is measured and not guessed, and a caller told apart by direction or by a second tag on the same clock. With an array alone, use recordings with two or three whales, where foreign clicks are rare.

## Sources

NOAA Pacific Islands Fisheries Science Center, HICEAS 2017 towed array, annotated for the 2022 DCLDE workshop ([S08](../../SOURCES.md#s08-hawaiian-array)). Detector and coda finder by @lemonleks ([#1090](https://github.com/DenisSergeevitch/whales2human/pull/1090), [#1171](https://github.com/DenisSergeevitch/whales2human/pull/1171)). Coda rule and moved codas follow @yesetsissenov's [#1415](https://github.com/DenisSergeevitch/whales2human/pull/1415).
