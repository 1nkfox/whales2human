# T-1793 · The gaps between hunting clicks vary by about 1% with the phase of the stroke

**Off Dominica the gap between two hunting clicks swings by 1.3% to each side once in every stroke of the tail** (21 tags, p ≤ .0005), longest while the nose falls. Four more tags show the same moment once their clocks are set right by depth (+1.3%, p = .003), which was done after a first score had missed. In one whale off the Azores the swing is 7%, or 24 ms, at a moment that drifts with the clock of its record. **What makes the tie is open.** Bats call in step with their wings because muscles are shared. For whales the aim of the nose is another idea, and neither is tested.

2026-12-23 · first plan passed, second plan undecided as scored · corrected after review · @boris-timofeenko · [#1793](https://github.com/DenisSergeevitch/whales2human/pull/1793) · [Plan](../../experiments/click-stroke/plan.md) in [6817523](https://github.com/boris-timofeenko/whales2human/commit/68175230cb6211b5f633fbb16adc063b09f4214a), [second plan](../../experiments/click-stroke/plan-2.md) in [a633568](https://github.com/boris-timofeenko/whales2human/commit/a633568216ca723ad93b21c29254accbcf56d679), each before its score · [Output](../../experiments/click-stroke/results/)

## Why ask

Flying bats call in step with their wings, because one set of muscles serves both ([Speakman and Racey 1991](https://doi.org/10.1038/350421a0)). A sperm whale clicks through the whole dive while its tail beats every 5 to 10 s. Two short searches found no test of this in any toothed whale.

## The first score

The stroke is read from the pitch of the body between 0.08 and 0.3 Hz. 67,281 gaps, 21 tags, about 14 whales. Chance: the clicks moved by 30 to 300 s against the strokes.

| Wave of the gap | Size | Chance, 97.5% | Longest gaps | p |
| --- | ---: | ---: | --- | ---: |
| Once a stroke | 1.31% (0.76 to 1.88) | 0.26% | nose falling, 98° | ≤ .0005 |
| Twice a stroke | 0.79% (0.54 to 1.13) | 0.18% | 106° and 286° | ≤ .0005 |

Alone, 16 of 21 tags pass at .05. A second program with turning points in place of a filter agrees (p = .001). The tie is there at the bottom of the dive (1.8%), on the way down (1.0%), and just above chance on the way up (0.80% against 0.74%).

## New records

| Frozen prediction: longest at 98° | Along it | p | The wave itself |
| --- | ---: | ---: | --- |
| Azores, one whale, 17,747 gaps | 0.83% | .004 | **6.98%, longest at 15°** |
| Four more tags off Dominica, as scored, 3,959 gaps | −0.76% | .92 | 0.76%, inside chance |
| *The four tags with clocks set by depth, after review, 4,372 gaps* | *+1.28%* | *.003* | *1.50%, longest at 67°* |

**The first version of this page named the wrong place and read two of these rows wrongly.** `sw17_196a` was recorded off the Azores, not off Norway, as @DenisSergeevitch pointed out. And @siriusfreak checked the clocks, which we had not:

- **Two of the four Dominica tags could not test a moment.** The depth listed with each click fits the pressure of `sw16_115b` only when moved by 3.75 s. The clicks listed as `sw16_134a` fit their file at no lag. The list holds other clicks, `sw16_134ad`, that do fit it, 4.75 s off. A stroke takes about 6.5 s, so such a clock turns the moment by more than half a circle.
- **With every clock set by depth alone the prediction holds,** +1.28% against a chance limit of 0.88%. By tag: 061c +1.60% (p = .003), 115b +3.69% (p = .01), 061a +0.15%, 134ad −0.31%. The lags know nothing of the gaps. But we did this after the planned score had failed, so it supports the prediction and does not replace the test. The wave twice a stroke is not repeated (−0.41%).
- **In the Azores whale the moment wanders:** 357° in dives of the first six hours, 26° from hour 7 to 18, 85° from hour 20 on. A click list that drifts by up to two seconds against the sensors would do that. So its angle says little, and by the letter of the plan the prediction held there by a margin we do not count. The size of the wave does not need the clock.

## Tail or aim?

After both scores we asked if the gap follows only strokes. It does not.

| Speed of the turn | Azores, change for 10° | Longest at | Dominica, change for 10° | Longest at |
| --- | ---: | ---: | ---: | ---: |
| 67 to 200 s | 3.5% | 339° | 1.2% | 166° |
| 20 to 33 s | 2.8% | 355° | 0.8% | 127° |
| 6 to 8 s, strokes | 7.6% | 17° | 2.8% | 102° |

**The Azores whale waits longer whenever its nose is up, at any speed.** In turns of a minute a drift of two seconds does not matter. A nose that rises sends the beam farther, and the echo comes back later. So the whale may fit each gap to what its beam meets. **That is an idea found after the scores and not tested,** and off Dominica it does not fit: there slow turns have their longest gaps with the nose down (166°).

This is exploration on records already scored, and the reading by echo is not tested. The planned test with the distance to the floor left the wave as it was, 7.03% without and 7.01% with it. It has no force, because the listed distance hardly changes from click to click.

## What was ruled out

- **A program that marks another pulse of the click.** A delay of 8 ms would shift the Azores gaps by 2.6 ms. They shift by 24.
- **A tie made by the clocks.** A clock that is off can turn or blur the moment. It cannot make a tie. The 21 tags of the first score fit their depth within a second (recount by @siriusfreak, 1.26% with the lags taken out).

**Next decisive test.** A whale with echoes of the floor in the sound. If the gap follows the echo, it is longer in strokes in which the floor lies farther along the nose, and the tie disappears in midwater far from any target. If it stays there, the tail is back in play.

## What to preserve

- A running median of 21 gaps wipes out slow change. Our first look at slow turns ([bands](../../experiments/click-stroke/results/bands.txt)) found almost nothing for that reason. Use `slow.py`.
- Give a prediction about a moment its own limit for the angle. Ours could pass with the wave pointing elsewhere.
- Before testing a moment within seconds, fit the depth listed with the clicks to the pressure of the tag (`review.py`).
- Hunting clicks are not an even clock. Analyses of small changes of the gap, ours of [the late click](https://github.com/DenisSergeevitch/whales2human/pull/1767) too, should keep the pitch in view.

## Limits

- One whale off the Azores, tagged on the nose, so its pitch is that of the head. Off Dominica the pitch is that of the body.
- Gaps more than about 1.65 times longer or shorter than their neighbors were left out (|ln ratio| < 0.5). The plan does not say so. Without that cut the first score is 1.35% (recount by @siriusfreak).
- Pitch swings of the right speed are taken as strokes. Some may be nods.
- No calls between whales are involved. This is about hunting, not about talk.

## Credit

Clicks: Marques and colleagues, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). Movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Azores: [S744A](../../SOURCES.md#s744a-azores-click-trains), Pernille Tønnesen, Cláudia Oliveira, Mark Johnson and Peter Teglberg Madsen (2020), [paper](https://doi.org/10.1098/rsbl.2020.0134), [data](https://doi.org/10.5061/dryad.tqjq2bvwg), CC0. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
