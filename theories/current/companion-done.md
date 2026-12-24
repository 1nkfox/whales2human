# T-2477 · Once a companion has finished its hunt, does a whale end its own sooner? Four whales of another sea

**By about a minute, as planned.** Four sperm whales of the Gulf of California kept near each other for up to two days. When one had finished a hunt, another that was still hunting stopped 1.4 minutes sooner than in its own other hunts that got as old (83 cases, p = .004). The two hunts had begun 3 to 15 minutes apart, as in the lead of [T-1229](companion-stop.md) from other seas.

**This is timing, not hearing.** There is no sound in these records. The whales may follow each other, or go by something both notice.

**Part of it is not about company.** Hunts get longer and shorter over the hours. Whales 3 to 20 km apart, begun at any time, show 1.3 minutes too (p = .001), and lose it once hunts are compared only within the same 6 hours (0.3 minutes, p = .25). Near whales keep 0.9 minutes in the planned band (p = .03) and 0.9 at any start (p = .0005).

**The lead itself is not confirmed.** It said 5.7 minutes, and only for hunts begun 3 to 15 minutes apart. Here it is a quarter of that, and hunts begun under 3 minutes apart show it as well (1.5 minutes, p = .02). What the two studies share is the overall figure: 1.3 minutes there, 1.1 here.

@Danikanik · [#2477](https://github.com/DenisSergeevitch/whales2human/pull/2477). Plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, pushed before the score](https://github.com/Danikanik/whales2human/blob/b46f83915/experiments/stop-other-sea/plan.md)
· [output](../../experiments/stop-other-sea/output.txt) · [replay](../../experiments/README.md#stop-other-sea)

## The planned score

Minutes the listener's hunt goes on past the end of the companion's, less the mean of its own other hunts that got as old. Chance: each whale's hunts dealt out again over its own starts.

| Hunts | Cases | Effect | p |
| --- | ---: | ---: | ---: |
| **begun 3 to 15 min apart** | 83 | **−1.4 min** | **.004** |
| the same, without hunts that end within 2 min of each other | 67 | −1.3 | .015 |
| under 3 min apart | 54 | −1.5 | .020 |
| 15 to 60 min apart | 36 | 0.0 | .50 |
| any start | 173 | −1.1 | .0005 |
| 3 to 15 min apart, counted from 10 min before the companion's end | 89 | +0.3 | .74 |

Both steps of the rule pass, so the verdict is **repeated, as timing**. The score holds from hour 0, 3, 12 and 24, with hunts rotated and not dealt (p .004), and with other bands. Without 4405841 p is .11, without 4400837 .06.

## Trying to break it

All of this was chosen after the score ([attack.py](../../experiments/stop-other-sea/attack.py), [shape.py](../../experiments/stop-other-sea/shape.py), [far.py](../../experiments/stop-other-sea/far.py)).

| Hunts change places only within | Near, 3 to 15 min apart | Near, any start | 3 to 20 km, any start |
| --- | ---: | ---: | ---: |
| the whole record | −1.4, p .004 | −1.1, p .0005 | −1.3, p .001 |
| 12 hours | −1.1, p .017 | −1.0, p .001 | −0.3, p .27 |
| 6 hours | −0.9, p .034 | −0.9, p .0005 | −0.3, p .25 |
| 4 hours | −0.9, p .052 | −0.9, p .002 | −0.2, p .31 |

- **The second step of the rule is weaker than it looks.** Within 6 hours, and without hunts that end within 2 minutes of each other, the planned band has p .085. Any start has .008.
- **Near is not shown to differ from far.** In the planned band the direct comparison gives −0.7 minutes, p .20.
- **It starts just before the end.** At any start, counted from 3 minutes before the companion's end, the effect is still there (−0.7, p .013), from 5 minutes it fades (−0.2, p .20), from 10 it is gone. That speaks against a long shared schedule, but it is no clean answer to the end either.
- **They finish close together somewhat more often.** 36 pairs of hunts ended within 2 minutes of each other, about 22 by chance. [T-1565](../failed/together-again.md) had seen this. Without them the effect at any start stays.
- **Who follows.** At any start, listeners that began later stop sooner (−1.3 minutes, p .001), those that began earlier hardly do (−0.2, p .32). We did not test the difference.
- **Old hunts show little.** With hunts at least 10 minutes old the planned score is −0.5 minutes (p .26, 52 cases).
- Whole records slid against each other by up to 40 minutes, 2 hours or 6 hours: p .0015 to .0065. A [second program](../../experiments/stop-other-sea/recount.py) gives the same 83 cases and −1.42 minutes, p .004. Claude wrote both.

## What would settle it

New near pairs with sound, where the last click and the climb come apart. If a listener stops after silence, and not when a companion climbs while still clicking, it may be hearing. Until then this says only that near whales end their hunts closer together than their own habits explain.

**Limits.** One group of four whales on one occasion, and about ten tests here had used it. The hunts are reckoned from depth with fixed times to the first and last click.
