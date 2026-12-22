# T-1493 · Does a silent listener swim harder after a call breaks the silence?

**Undecided.** When another whale called after 10 s of silence and the listener did not call itself, its effort rose by 6 rank points against quiet moments (−3 to +16, p = .19), above zero on 5 of 10 dates. When the listener did reply, its effort nearly doubled, on 8 of 8 dates. That second rise includes the listener's own calling, so it is not evidence of a reaction.

2026-12-22 · exploratory · @boris-timofeenko · [#1493](https://github.com/DenisSergeevitch/whales2human/pull/1493) · [Plan](../../experiments/woken/plan.md) frozen in [403eb2c](https://github.com/boris-timofeenko/whales2human/commit/403eb2cba20d0e1876a50ba99b71a1dae86ae2dc) before the calls with a silent listener were scored · [Output](../../experiments/woken/results/)

## Why this question

A call after a silence is the clearest cue a listener can get: nothing else was said just before. In [#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487) the effort of the tagged whale stood above quiet moments for about 45 s after such calls, and not in the 9 s before. We had seen that before this plan. The listener often replied, so we asked for the cases in which it kept silent.

*Effort* is the change of body acceleration over 0.2 s. The score compares 1 to 33 s after the call with the 16 s before it, and ranks this change among quiet moments of the same tag within 5 minutes, at a like depth and after a like silence. The tag had to be at 2 m or deeper all the time, since [a tag at the surface misses calls](https://github.com/DenisSergeevitch/whales2human/pull/1487).

## Result

| Starts by another whale | Starts | Rank against quiet moments | Effort | Dates above zero |
| --- | ---: | --- | ---: | ---: |
| **Listener silent, planned test** | 36 | +6.3 (−3.1 to +15.6), p = .19 | × 1.24 | 5 of 10 |
| Listener silent, without sw061b | 25 | +9.0, one-sided p = .057 | | |
| Listener replies | 32 | +27.0 (+17.0 to +36.9), p = .0001 | × 1.93 | 8 of 8 |

The plan called for p < .05 and two thirds of the dates. Neither was reached. To rule a rise out, the interval had to exclude half of the second row's 27 points. It reaches 15.6, so that was not reached either.

A second program with plain ratios and dates as units gives × 1.27 on 10 dates, 6 above one, p = .39.

**Sensitivity.** A rise of 10% written into every quiet moment is found in 90% of tries, one of 20% in all. So a steady rise of a tenth after *every* such call is unlikely. A strong rise after some calls and none after others would look like what we see.

## A lead: movement before the whale's own call

Looked at after the score. Effort by second, against the time 60 to 20 s before the call, mean of dates:

| Second | −12 | −9 | −6 | −5 | −4 | −3 | −2 | −1 | 0 | +2 | +5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| The wearer breaks a silence, 105 calls, 11 dates | .60 | .62 | .70 | .67 | .75 | .71 | .80 | .90 | 1.25 | .93 | 1.04 |
| The wearer joins another whale, 74 calls, 7 dates | .65 | .66 | .66 | .78 | .78 | .80 | .87 | .87 | 1.42 | .88 | 1.20 |
| Another whale breaks a silence, 137 calls, 8 dates | .69 | .63 | .65 | .71 | .67 | .70 | .67 | .86 | 1.05 | .79 | .89 |

Effort climbs over the last five or six seconds before a whale's own call. If this is real, movement tells that a whale is about to speak. **There are plain reasons to doubt it.** The peak at second 0 looks like the sound of the clicks shaking the sensor, and clicks that are not in the table could shake it earlier. [T-1341](../failed/own-start.md) tried to forecast a wearer's call from its last second of movement and failed.

## The lead tested with slow movement

We froze [a second plan](../../experiments/before-speaking/plan.md) in [2b768f3](https://github.com/boris-timofeenko/whales2human/commit/2b768f306300dd3b8bb06a49d88cdb454c376053) before looking. Acceleration was averaged over 1 s, which damps anything as fast as clicks. The score compares 6 to 1 s before a call with 30 to 10 s before it, for 57 calls of the wearer with none of its own in the 32 s before.

| Before the wearer's own call | Rank against quiet moments | Dates above zero | Second program |
| --- | --- | ---: | --- |
| Tilt of the body | +2.5 (−4.9 to +10.0), p = .50 | 7 of 13 | × 1.38, p = .19 |
| Slow push | +4.9 (−2.5 to +12.4), p = .20 | 8 of 13 | × 1.86, p = .038 |

**The climb is not seen in slow movement.** The limit was p < .025 and two thirds of the dates. The second program leans the same way for the slow push but misses that limit too. Before 586 calls of other whales there is nothing either (p = .49 and .23). Fast shaking by clicks or short jerks stay the simplest reading of the table above. The test finds a roll of 20 degrees before every call in 60% of tries and one of 40 degrees in all, by tilt. Slow push does not see rolls at all. So small slow movements are not excluded.

## What to test next

1. The sound of one tag in the seconds before a call, to see whether unlisted clicks fill them.
2. A tag on the caller too, to see whether both whales start to move together.

## Limits

These dates have served many tests. sw061b holds 11 of the 36 starts. Tags on one date can hear one call twice. Silence of the listener is known only from the table. Which whale called, and how far away, is unknown.
