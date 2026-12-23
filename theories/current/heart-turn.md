# T-NNNN · The beat of a sleeping sperm whale jumps when it turns head up

**Two sperm whales fell asleep head down and turned head up in the middle of every rest. At that turn their beat rises by 9% within half a minute, and it stays up for the rest of the sleep.** It does so in 11 of 12 turns. In whales that never turn it sinks by 2% in the same minutes (p < .0001). This was planned before any rate next to a turn was read, and a second program finds it too (+13%, p = .0003). We found no earlier look at the heart and the pose of any whale.

![Change of the beat around the turn](../../experiments/heart-turn/results/turn.png)

2026-12-23 · planned, on tags used before · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · follows [#1773](https://github.com/DenisSergeevitch/whales2human/pull/1773) and [#1817](https://github.com/DenisSergeevitch/whales2human/pull/1817) · [Plan](../../experiments/heart-turn/plan.md) in [ddbcfd5](https://github.com/boris-timofeenko/whales2human/commit/ddbcfd51098ff857ea3e3e7bebd420d21dc13b4c) · [Output](../../experiments/heart-turn/results/)

**That the beat is the heart is itself not proved.** [#1773](https://github.com/DenisSergeevitch/whales2human/pull/1773) gives the case for it, from the accelerometer alone. Read "beat" where a physiologist would want an electrode.

## Why ask

When a person stands up, blood sinks to the legs and the heart speeds up within seconds. In water the sea carries the weight of the blood from outside, so one would think a whale has no need of this. A whale that turns over in its sleep does a tilt test by itself.

## The planned test

12 turns on three tags with a clear beat: FORK on 19 and 26 March 2015, PINCHY on 31 March. The beat from 30 to 150 s after the turn against that from 150 to 30 s before it. Chance comes from ten rests of three other whales that never turn, at the same minutes of the rest.

| | Change of the beat | p |
| --- | ---: | ---: |
| **At the turn** | **+8.7%** | |
| Whales without a turn, same minutes | −2.4% | |
| Difference | +11.4% (chance stays within ±2.7) | < .0001 |
| Against later places in the same rests, 10 rests | +7.9% | .006 |
| Second program, no filter, no autocorrelation | +12.7% (median) | .0003 |

| Tag | Whale | Change at each turn |
| --- | --- | --- |
| 078a | FORK | −1, +4, +9% |
| 085a | FORK | +6, +8, +18, +21% |
| 090a | PINCHY | +11, +3, +6, +8, +11% |
| 090b, beat too weak | FORK | read in 1 of 5, −6% |

## The course, minute by minute

Seen after the score, in windows of 60 s, 0 is the mean from 150 to 60 s before the turn:

| Seconds from the turn | −120 | −60 | 0 | +30 | +60 | +120 | +240 | +360 | +480 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 turns, % | +1.0 | −1.8 | +1.0 | **+8.6** | **+10.3** | +9.0 | +6.1 | +4.0 | +7.8 |
| No turn, % | +0.5 | −0.5 | +0.1 | −1.0 | −1.4 | −4.8 | −4.7 | −9.3 | −5.5 |

- **It is a step.** Nothing rises before the turn. The turn takes 23 to 39 s, the beat is up at its end.
- **It lasts.** A heart that speeds up from the effort of turning should calm down within minutes. PINCHY's stays 9 to 12% up for seven minutes. In FORK on 19 March it fades after two.

## Trying to break it

- **A body that hangs and swings** would be the plainest other cause, since a swing depends on the pose. Then the slow motion of the body should hold a line at the beat. It does not: acceleration, depth and compass have no more power there than around it (−0.8 to +1.0 dB head down, −2.0 to −0.1 dB head up), and changes of the slow motion do not go with those of the beat (r = .13).
- **Drift over the rest.** That is what the rests without a turn are for. Our first version compared with no change, and on made-up data it cried out in 46% of cases. We dropped it before the score.
- **Depth.** The whales change depth by 0.1 to 2.1 m at the turn, up in some and down in others.
REFEREE

## What it may mean

- **An effect of pose on the heart,** as in people. Water does not carry all of the blood's weight if the chest with its air gives way more than the tissue around it. Head up, blood would then leave the chest.
- **Or a change of the state of sleep** that brings both the turn and the faster beat. The whales jolt less after the turn ([#1817](https://github.com/DenisSergeevitch/whales2human/pull/1817)), which speaks for a real change of state too. Our data cannot part the two, for no whale turned back.
- **For the beat itself:** it goes on through a turn of 160 degrees at much the same rate, and answers within half a minute. Waves and the electronics of the tag have no reason to do that.

**Next decisive test.** Other whales that turn in their sleep, by the program as it stands. Frozen: the beat is higher after the turn in at least 8 of 10. And one record of a turn back to head down: there it should fall if it is the pose.

## What to preserve

- Compare with the drift at the same minute of rest, and not with zero.
- Whales that sleep in two poses are their own control.

## Limits

- **Two whales turn, three do not.** Whale and turn are entangled. Only the comparison with later places in the same rests is free of that.
- Three tags, one place, one spring. The tags were used in #1773, though never for this.
- p-values count turns, and turns of one whale are not independent. With two whales no test over whales is possible.
- FORK on 19 March shows little.

## Credit

Tags and movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Names: [S19A](../../SOURCES.md#s19a-retagged-deployment). The upright sleep and its two poses were described by Miller, Aoki, Rendell and Amano ([2008](https://doi.org/10.1016/j.cub.2007.11.003)). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
