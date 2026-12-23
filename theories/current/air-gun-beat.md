# T-2184 · Does an air-gun shot move a hunting sperm whale's next click?

@lemonleks with omp (Claude Opus 5.6) · [#2184](https://github.com/DenisSergeevitch/whales2human/pull/2184) · 23 December 2026 · [Plan, public before the recordings were opened](../../experiments/air-gun-beat/plan.md) · [Score](../../experiments/air-gun-beat/score.txt) · [Replay](../../experiments/README.md#air-guns-and-the-next-click)

**No reaction found. By the rule fixed in advance the test is still undecided.** We looked at 3,217 minutes in which a sperm whale off eastern Canada hunted while a ship fired air guns about every ten seconds. The whale's next click did not come 20 ms later or sooner after a shot. Whether whales pause after one shot in ten stayed open.

**After the verdict we looked at 8,865 more minutes, and they say no to both, in two programs.** Our own check had left them out, mostly for a wrong reason. This look was not planned, so it is a strong hint and not the result.

![Time between clicks during one minute. The dots stay near 0.7 seconds for 35 seconds, step down to 0.4 seconds and rise again. Six lines mark the air-gun shots, and the dots do not move with them.](../../experiments/air-gun-beat/beat.svg)

This is the minute whose delay score is the middle one of all. The step at 36 s may be a second whale.

## Why ask

Many tests here ask whether one whale's sound changes another's next move, and none has held. For hunting clicks, [T-1171](side-by-side.md) puts the push of one whale on another's next click below about 4 ms. But nobody had shown that any sound from outside can move that click. An air gun is loud, its time is known, and the whale does not choose it.

## What we did

- **Recordings:** all 75,537 recordings of 64 s from four [JASCO recorders](../../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada) on days with sperm whales, 2015 to 2017. None was opened before the plan was public. A program found the shots and the clicks of one whale. 3,217 recordings on 533 station days have both, with 253,510 clicks and 17,950 shots.
- **Delay score:** does the time between clicks change in step with the shots?
- **Pause score:** do pauses begin at the same moment between two shots?
- **Compared with** "deaf" whales, whose clicks from minutes without shots are laid into real shot sound, and with other whales under the same shots.
- **Planted reaction:** what would the scores be if the next click came 20 ms later after every shot, or if the whale paused after one shot in ten? 20 ms is 3.4% of the usual 0.57 s.

## Result

| Difference ± error | Delay score | Pause score |
| --- | ---: | ---: |
| Whales that heard shots, over deaf whales | −0.036 ± 0.028 | +0.008 ± 0.039 |
| Whales that heard shots, over other whales with the same shots | −0.016 ± 0.028 | +0.029 ± 0.033 |
| What the planted reaction adds, over what the shots did | +0.129 ± 0.031 | +0.081 ± 0.047 |
| Deaf whales with the planted reaction, over whales that heard shots | +0.123 ± 0.028 | +0.142 ± 0.036 |
| **The rule says** | **no** | **undecided** |

For a yes the first two rows must exceed 2.24 errors, for a no the last two. The pause score misses one of them (1.7 errors). The test as a whole says no only if both scores do.

- **How small?** A delay of 15 ms would still have shown, one of 10 ms not. Pauses after one shot in five would have shown, after one in ten not ([all sizes](../../experiments/air-gun-beat/limits.txt)).
- **The same everywhere.** At all four stations the delay score is below that of the deaf whales. No third of the recordings stands out, sorted by the loudness of the shots or by the time between them.

## A second program

Another model (GPT-6.3 Astra, begun by GPT-6.2) [wrote its own](../../experiments/air-gun-beat/second/second.py) from the plan alone and fixed it before the data.

| | Minutes with shots and a whale | Delay | Pause | Together |
| --- | ---: | --- | --- | --- |
| Our program, all recordings | 3,217 | no | undecided | undecided |
| Its program, first recording of every hour | 997 | undecided | undecided | undecided |
| Its score on the shots and clicks that we found | 3,217 | no | undecided | undecided |

The third row was run twice. My hand-over text had made it leave out 7,710 loud deaf whales, against the plan. [That run](../../experiments/air-gun-beat/second/cross-output-first.txt) said delay undecided (2.1 errors) and pause no (2.3). We found the mistake after seeing its numbers. No run shows a reaction.

The two programs agree about shots in 98% of the recordings. Where both looked for a whale, they agree in 97%, and ours accepts more faint ones.

## After the verdict

**Our check left out too much.** It should drop minutes in which the shots themselves are heard among the clicks. But a loud whale trips it too. It left out 45% of the faintest whales and 96% of loud ones, 8,865 of 12,082 minutes.

[Before looking at them](https://github.com/lemonleks/whales2human/commit/0a0a549b74d4175d2a7435f794f558de9d98f872) we wrote down the same comparison without that check. If shots hide clicks in these minutes, that would look like a reaction.

| What the planted reaction adds, over what the shots did | Minutes | Delay: our score, second program's | Pause: our score, second program's | Both say |
| --- | ---: | ---: | ---: | --- |
| Left out by the check | 8,865 | 3.8 and 4.4 errors | 4.1 and 4.4 errors | no to both |
| All together | 12,082 | 5.2 and 4.3 errors | 3.0 and 3.9 errors | no to both |

The second program scored the shots and clicks that ours found, without knowing our numbers. [All numbers](../../experiments/air-gun-beat/posthoc.txt), [its numbers](../../experiments/air-gun-beat/second/after-left-out.txt).

The [second version](../../experiments/air-gun-beat/second-version.txt) of our rule, which we had dropped before the score, says no to both on the 3,217.

## A false start

The scan first began with that second version. An audit with made-up whales then showed that its rule could give a false yes and a false no. We stopped before any score existed. The 4,218 recordings opened by then do not count ([what was broken](../../experiments/air-gun-beat/plan.md#what-other-models-broke)).

## What it means

- **For whale and whale:** the beat of hunting clicks hardly moves, neither for a neighbour's click nor for a loud shot. It is a poor place to look for answers. Look at what whales do besides keeping the beat.
- **It does not show that air guns are harmless.** A whale that falls silent or leaves is not in these minutes.
- **We cannot prove that a whale heard a shot.** Far shots are mostly below 200 Hz, and nobody has measured how well a grown sperm whale hears there.
- **An average.** If the whales reacted at only two of the four stations, the rule would say yes in 55 and no in 18 of 100 made-up studies.
- **Shots went on for weeks.** Whales may have grown used to them.
- **Nobody saw the whales.** One whale can be in many recordings of a day.

## Next test

**Pauses, on recordings that nobody has opened.** Stations 4, 5, 6 and 8 of the same archive list 993 days with sperm whales in these seasons. First fix a check that a loud whale does not trip, on stations 14 and 16. Whether shots are heard at the new stations is not checked. It fails if pauses begin in step with the shots.
