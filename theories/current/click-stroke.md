# T-NNNN · Hunting whales click in time with the nodding of the head

**The gaps between hunting clicks rise and fall with the stroke of the tail.** On 21 tags off Dominica the gap swings by 1.3% to each side once a stroke (p = .0005), and in one whale off Norway by 7%, or 24 ms. **It does not look like the tie of wing and voice in bats.** The whales do not agree on the moment, and the gap follows slow turns of the body as well. The likely cause is where the nose points.

2026-12-23 · first plan passed, second passed by its letter and not in its sense · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/click-stroke/plan.md) in [6817523](https://github.com/boris-timofeenko/whales2human/commit/68175230cb6211b5f633fbb16adc063b09f4214a), [second plan](../../experiments/click-stroke/plan-2.md) in [a633568](https://github.com/boris-timofeenko/whales2human/commit/a633568216ca723ad93b21c29254accbcf56d679), each before its score · [Output](../../experiments/click-stroke/results/)

## Why ask

Flying bats call in step with their wings, because one set of muscles serves both ([Speakman and Racey 1991](https://doi.org/10.1038/350421a0)). A sperm whale clicks through the whole dive while its tail beats every 5 to 10 s. Two short searches found no test of this in any toothed whale.

## The first score

The stroke is read from the pitch of the body between 0.08 and 0.3 Hz. 67,281 gaps, 21 tags, about 14 whales. Chance: the clicks moved by 30 to 300 s against the strokes.

| Wave of the gap | Size | Chance, 97.5% | Longest gaps | p |
| --- | ---: | ---: | --- | ---: |
| Once a stroke | 1.31% (0.76 to 1.88) | 0.26% | nose falling, 98° | .0005 |
| Twice a stroke | 0.79% (0.54 to 1.13) | 0.18% | 106° and 286° | .0005 |

Alone, 16 of 21 tags pass at .05. A second program with turning points in place of a filter agrees (p = .001). The tie is there at the bottom of the dive (1.8%), on the way down (1.0%), and just above chance on the way up (0.80% against 0.74%).

## New records

| Frozen prediction: longest at 98° | Along it | p | The wave itself |
| --- | ---: | ---: | --- |
| Norway, one whale, 17,747 gaps | 0.83% | .004 | **6.98%, longest at 15°** |
| Four more tags off Dominica, 3,959 gaps | −0.76% | .92 | 0.76%, inside chance |

By the letter of the plan the prediction held in Norway. **We do not count it so.** The wave there is five times larger and sits 83 degrees away from the predicted moment, and the wave twice a stroke points the wrong way. What held is that a tie exists. That it has one moment for all whales did not. Four tags were too few to tell, as noted before the score.

## Tail or aim?

After both scores we asked if the gap follows only strokes. It does not.

| Speed of the turn | Norway, change for 10° | Longest at | Dominica, change for 10° | Longest at |
| --- | ---: | ---: | ---: | ---: |
| 67 to 200 s | 3.5% | 339° | 1.2% | 166° |
| 20 to 33 s | 2.8% | 355° | 0.8% | 127° |
| 6 to 8 s, strokes | 7.6% | 17° | 2.8% | 102° |

**In Norway the whale waits longer whenever its nose is up, at any speed.** This whale hunted near the floor. A nose that rises sends the beam farther, and the echo comes back later. So the simplest reading is that the whale fits each gap to what its beam meets, within a single stroke. Muscle or breath tied to the tail would not act in turns of a minute. Off Dominica slow and fast turns point to different moments and no simple picture fits.

This is exploration on records already scored, and the reading by echo is not tested. The table of distances to the floor hardly changes from click to click, so the test we had planned with it has no force.

## What was ruled out

- **A program that marks another pulse of the click.** A delay of 8 ms would shift the Norwegian gaps by 2.6 ms. They shift by 24.
- **Clocks.** The Norwegian clicks and pitch come from one recorder. Off Dominica the clocks agree to about a second, which can blur the moment and not make a tie.

**Next decisive test.** A whale with echoes of the floor in the sound. If the gap follows the echo, it is longer in strokes in which the floor lies farther along the nose, and the tie disappears in midwater far from any target. If it stays there, the tail is back in play.

## What to preserve

- A running median of 21 gaps wipes out slow change. Our first look at slow turns ([bands](../../experiments/click-stroke/results/bands.txt)) found almost nothing for that reason. Use `slow.py`.
- Give a prediction about a moment its own limit for the angle. Ours could pass with the wave pointing elsewhere.
- Hunting clicks are not an even clock. Analyses of small changes of the gap, ours of [the late click](https://github.com/DenisSergeevitch/whales2human/pull/1767) too, should keep the pitch in view.

## Limits

- One whale off Norway, tagged on the nose, so its pitch is that of the head.
- Pitch swings of the right speed are taken as strokes. Some may be nods.
- No calls between whales are involved. This is about hunting, not about talk.

## Credit

Clicks: Marques and colleagues, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). Movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Norway: Pernille Tønnesen, Cláudia Oliveira, Mark Johnson and Peter Teglberg Madsen (2020), [paper](https://doi.org/10.1098/rsbl.2020.0134), [data](https://doi.org/10.5061/dryad.tqjq2bvwg), CC0. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
