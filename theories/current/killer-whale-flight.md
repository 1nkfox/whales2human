# T-2592 · Killer whales got away faster during a playback, but the pilot whale sound is not shown to be the reason

**Yes to a playback, kind open.** While pilot whale sounds were played, eight tagged killer whales covered on average about 400 m more in 15 minutes, in a straight line, than expected from their own ordinary swimming (+0.45 m/s, range +0.16 to +0.71, p = 0.002). Noise from the same loudspeaker also seemed to move them. The difference between the two sounds is not settled (+0.41 m/s, −0.05 to +0.88, five whales).

The gain was carried by four of the eight whales. Three swam as usual and one slowed down strongly. So how other whales would react remains open too: judged by the spread between whales, the range is −0.26 to +1.16 m/s.

Owner: @NikitaZhidkov, with Claude Code. [Pull request #2592](https://github.com/DenisSergeevitch/whales2human/pull/2592). [Plan and program](../../experiments/killer-whale-flight/plan.md), pushed as commit 315025c before the score.

## The claim we tested

[Selbmann et al. 2026](https://doi.org/10.1038/s41598-026-35574-7) put sound and movement tags on eight killer whales off Iceland and played them 15 minutes of pilot whale sounds. Five of the whales also heard noise at the same level. The paper reports that the whales fled from the pilot whales: 2.7 m/s while travelling, instead of 1.5 m/s without a sound and about 1.6 m/s with noise.

Whales also speed up by themselves, and a whale that is slow now tends to be faster later. The paper's movement model did not separate the whales, so a few animals were counted as 24 data points. We compared each whale with itself: how far does it usually get in 15 minutes, given how it swam in the 15 minutes before?

## Result by whale

Speeds are straight-line distance over 15 minutes, in m/s. "Excess" is what is left after the forecast from the whale's own ordinary swimming. The last column is the same for noise.

| Whale | Before | During pilot whale sound | Excess | Excess with noise |
| --- | ---: | ---: | ---: | ---: |
| oo21_184a | 0.67 | 1.54 | +0.91 | +0.95 |
| oo21_189a | 0.96 | 0.84 | +0.06 | +0.30 |
| oo21_199a | 0.52 | 0.77 | +0.03 | – |
| oo21_202b | 0.52 | 1.48 | +0.82 | – |
| oo22_228a | 1.66 | 3.09 | +1.63 | +0.05 |
| oo23_181a | 0.99 | 2.28 | +1.17 | +0.47 |
| oo23_181b | 1.95 | 0.39 | −1.06 | – |
| oo23_188a | 0.26 | 0.63 | +0.04 | −0.04 |

| Planned check | Excess, m/s | p |
| --- | ---: | ---: |
| All eight whales | +0.45 | 0.002 |
| One whale left out, weakest case (without oo22_228a) | +0.28 | 0.058 |
| Without the two weak records | +0.51 | 0.002 |
| Start taken 5 minutes later | +0.58 | < 0.001 |
| Start taken 5 minutes earlier | +0.01 | 0.96 |
| The 15 minutes before the sound | +0.06 | 0.64 |
| Pilot whale sound minus noise, five whales | +0.41 | 0.080 (t = 1.26, 2.13 needed) |

All conditions for "the whales moved" were met, one of them by a hair: the earlier start only had to stay above zero. The conditions for "it was the pilot whale sound" were not.

The rule was measured beforehand on made-up experiments at ordinary moments of the same records. With no reaction it says "moved" in 0.7%. With a reaction of the published size it says so in 91% to 97%. It finds "pilot more than noise" in 60% to 88%, so a miss there is quite possible. A plain test on 24 steps would have said yes in 13% with no reaction, and in 65% if the sounds started after slow spells.

## How soon?

| Minutes after the start | Pilot whale sound, excess m/s | p | Noise, excess m/s | p |
| --- | ---: | ---: | ---: | ---: |
| 0–5 | +0.20 | 0.169 | +0.39 | 0.028 |
| 5–10 | +0.35 | 0.027 | +0.38 | 0.049 |
| 10–15 | +0.75 | < 0.001 | +0.15 | 0.42 |
| 15–20 (sound off) | +0.54 | 0.002 | +0.23 | 0.23 |
| 20–25 | +0.25 | 0.12 | −0.16 | 0.47 |
| 25–30 | +0.26 | 0.12 | −0.22 | 0.30 |

By the planned rule the reaction shows at 5–10 minutes. Only the third and fourth blocks survive a correction for looking at six. The gain was largest at 10–15 minutes and faded within about 10 minutes after the sound. The delay is **not** measured: positions come every 5 minutes, the marked start can be off by a few minutes, and whale oo22_228a was fast from the first block.

## Attempts to break it, chosen after the score

- **A second count.** A program written afresh from the plan by the same agent gives the same eight numbers.
- **The whales had slowed just before.** In the last 5 minutes before the sound they were 0.29 m/s slower than expected (p = 0.045). A rebound could then look like a reaction. A forecast that uses each of the last three steps still leaves +0.55 m/s (p < 0.001). The dip also explains part of the zero with an earlier start.
- **Other hours, other habits.** With only ordinary windows within 2 hours of a sound: +0.52 m/s.
- **One extreme whale.** The median whale: +0.44 m/s (p = 0.002).
- **Noise alone**, same method, five whales: +0.35 m/s (p = 0.044), and +0.21 (p = 0.19) with the start taken 5 minutes later. The same five whales had +0.76 with pilot whale sound. This leans towards the paper's reading without showing it.
- **Plain mean speed**, without the paper's sorting into states: 1.46 m/s with pilot whale sound, 1.38 with noise, 0.95 at other times.

## The published evidence for swimming away

The table has no place of the loudspeaker, so we could only recount the paper's own direction score (below zero means further from the loudspeaker than foreseen). Its numbers come out as printed: means −82.2 and −25.5, difference −82.1 ± 35.5 with order in the model, published p = 0.02.

| Whale | First sound, score | Second sound, score |
| --- | ---: | ---: |
| oo21_184a | pilot −118 | noise −180 |
| oo21_189a | noise +37 | pilot −1 |
| oo22_228a | pilot +5 | noise −7 |
| oo23_181a | noise +28 | pilot −249 |
| oo23_188a | pilot +25 | noise −6 |

- That kind of test says yes in 18% of tables of pure noise with these eight whales. An exact test that swaps the sounds within each whale gives p = 0.81, though it does not allow for order.
- In all five whales the **second** sound had the lower score, whichever it was. In three of the five that was the noise.
- Without oo23_181a the difference is −59.7 ± 48.2.

So "away from pilot whales more than from noise" rests largely on one whale. The two last points were noticed after the score.

## What it means here, and what it does not

- **A yardstick.** A whole toothed whale answered a 15-minute broadcast with a few hundred metres of extra way, over minutes. The 0.15 s that the project borrows from trained dolphins is the reaction time of one animal in a learned task and says nothing about this. A listener test that looks only at the first seconds would miss a reaction like this one; one that looks at 15 minutes needs to know the whale's ordinary swimming well (its spread is about 0.4 m/s).
- **May carry over to sperm whales:** the method, and the warning that one's own habits and any sound from a boat can pass for an answer.
- **Does not carry over:** the size, the delay and the reason. This is another species hearing a rival species for 15 minutes, not a sperm whale hearing a coda of a second or two.
- **Not shown:** that the whales knew the sound for pilot whales, were afraid, or that the sound and not the boat ahead of them was the cause. We did not run the paper's movement model again.

## What would settle it

More whales with both sounds, in both orders. With noise moving the whales as here, five are too few. The place of the loudspeaker and the second-by-second track, which the authors reconstructed but which their tables lack, would give the direction and a real delay.

## Replay

```sh
python3 -I experiments/killer-whale-flight/flight.py score DIR
python3 -I experiments/killer-whale-flight/after.py DIR
```

`DIR` holds supplement files 3 and 6 of the paper (CC BY-NC-ND 4.0, linked, not copied; checksums in the plan). Python with numpy, under a minute.
