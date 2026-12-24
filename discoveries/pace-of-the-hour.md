# T-2560 · In the Gulf of Mexico another whale's clicks foretell a whale's pace as well as its own do

Hunting sperm whales click about twice a second. **In the Gulf of Mexico one whale's pace says as much about another whale ten minutes later as that whale's own pace does:** +0.48 (0.18 to 0.68) against +0.44 (0.13 to 0.67), where 1 is the same pace and 0 is that of strangers. Up to some eight minutes ahead its own pace is still somewhat better, for example +0.53 against +0.42 after five. **It is no sign that they listen.** Whales that had already fallen silent foretell the pace just as well, so the pace seems to belong to the hour.

Owner @abarsegov, with a Claude Code agent. Two vertical arrays of the Woods Hole Oceanographic Institution recorded there without a pause, so whales can be followed for a good part of a hunt. @ponikarovskii [pointed us to them](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7960844985). **The comparison above was found after the planned score.** What was planned is in the table.

![Left: a whale's pace 5 to 20 minutes ahead is about as close to a companion's present pace as to its own. Right: whales that hunt one after the other are as alike as whales heard at once, for about an hour, and the likeness is gone after some four hours.](../experiments/gulf-pace/gulf-pace.png)

## The planned test

The question was shaped with 321 files of 2018, drawn at random. Two plans were frozen before any pace of the other files was compared: [the first](../experiments/gulf-pace/plan.md) (92ca10918c) for the season of 2019 to 2020, [the second](../experiments/gulf-pace/plan-more.md) (5580e92d64) for the other 636 files of 2018 as well, when we saw that 2019 had few whales.

| | First files | **New hours, planned** | Verdict |
| --- | --- | --- | --- |
| A. Whales heard at once click at a similar pace | +0.40 (0.12 to 0.62) | **+0.52 (0.30 to 0.69)**, 1,598 pairs on 30 days | held |
| B. They do not take up each other's changes within five minutes | +0.04 (-0.03 to 0.13) | +0.09 (-0.02 to 0.19), had to stay below 0.15 | **not confirmed** |
| C. The others' pace foretells a whale's pace 15 minutes ahead, beside its own past | +0.20 (0.04 to 0.28) | **+0.30 (0.06 to 0.44)**, 149 whales on 19 days | held |

With the others known, the forecast in C has 7.5% less squared error, each day foretold without itself.

**New hours are not new encounters.** The files of 2018 lie between the first ones, and the same groups stayed for days. Only 2019 and the days without a first pair would be independent. **They gave no verdict:** two whales at once on 5 days in 2019, on 12 with the free days of 2018, and both plans ask for 15. A stood there at +0.62 (0.37 to 0.87). For C there were 8 whales.

## What it means

**The hour is enough, nobody has to listen.** Asked after the score:

- **Whales that are gone foretell as well.** Take only whales that fell silent before this one was heard. We leave out the one with the most similar pace, because it could be the same whale on its last dive. The others give +0.59 (0.18 to 0.78). With both in one forecast, those heard now give +0.18 (-0.03 to 0.37) and those gone +0.34 (0.12 to 0.57).
- **The likeness does not care who overlaps.** Whales that begin up to an hour after another one stopped are as alike (+0.53 to +0.57) as whales heard at once. Within ten minutes and from another angle, so hardly the same whale, it is +0.42 (0.11 to 0.65). After 90 to 150 minutes +0.33, after 150 to 240 minutes +0.12 (-0.01 to 0.28).
- **A change of one whale does not foretell a change of the other:** -0.05 (-0.15 to 0.03) in steps of two minutes, -0.01 (-0.08 to 0.13) in steps of five.
- **Drawn paces do the same.** Give every hour a pace and let each whale wander around it for some ten minutes, with no lasting pace of its own and none minding another. The forecast C then gives +0.29 (0.11 to 0.44), as seen. If every whale has a lasting pace of its own, it gives +0.06 (-0.03 to 0.13). This is a sketch with shares we set by hand, not a fit.

**It is not the time of day.** In two other regions whales [leave less time between clicks by day](https://github.com/DenisSergeevitch/whales2human/pull/2273), 9% and 4%. We asked the same here with a [plan of its own](../experiments/gulf-pace/plan-day.md) (0824d23ac9). **Not confirmed:** -2% (-5 to 0), 305 whales by day and 558 in the evening. So 9% is out, 4% is not. With a curve of the day taken out, whales heard at once are as alike as before, +0.27 against +0.26 ([output](../experiments/gulf-pace/day.txt)). Those two numbers are lower than A, since here every whale is compared with others of the same two weeks.

**It is not ships or air guns either.** All whales near the array hear the same low sound. A [plan of its own](../experiments/gulf-pace/plan-sound.md) (f623619f1d), frozen before the sound of the test hours was read, asked how much of the likeness goes when that sound, 20 to 1,800 Hz, is taken out. **None that we can see:** -0.03 (-0.07 to 0.01) of +0.52, 1,010 whales. In planted data the test hardly ever cleared a sound that sets half of the spread (1 in 100), but a quarter it cleared in 21 of 100. While the pulses of seismic surveys return regularly the interval between clicks is the same, 0% (-6 to 10), 191 whales on 15 days. The first files had hinted at 10% shorter. **Not confirmed** ([output](../experiments/gulf-pace/sound.txt)). We hear the sound at the array and not at the whale.

**So what sets the hour is open.** Food, depth and the company they keep remain.

**Large males elsewhere are different.** At the entrance of the Gulf of Maine a male's own earlier pace foretells it [far better than another whale's](https://github.com/DenisSergeevitch/whales2human/pull/2310), +0.67 against +0.25. That was measured from recording to recording, 12 to 90 minutes apart. **Off Blake Escarpment it may be so too.** One recorder there has files of 19 minutes. Ten minutes ahead a whale is like itself, +0.62 (0.18 to 0.74), and hardly like a companion, +0.16 (-0.35 to 0.38). Measured the same way, the Gulf of Mexico has +0.46 and +0.44. The gap differs by 0.43 (0.03 to 0.90) between the two seas, but only 45 whales on 7 days carry it, and two to eight minutes ahead no difference between the seas is sure ([output](../experiments/gulf-pace/atlantic.txt)). In the Gulf of Mexico live mostly females with young. Whether company, sex, food or depth makes the difference, we cannot tell.

## Tried to break it

- **One whale taken for the other?** Where two angles cross, a program can swap the whales, and then the neighbour's past would be the own one. With whales whose angles never come nearer than 0.08 the comparison is +0.52 (itself) and +0.53 (companion), 80 whales. C is +0.31 (-0.03 to 0.54) there.
- **A whale and its echo?** Pairs in which more than a quarter of the clicks repeat the other at one lag were left out beforehand. With a limit of 0.18, A is +0.48 (0.25 to 0.69).
- **Lost clicks?** In a noisy hour clicks are missed, and every whale seems slower. With lost clicks, level and noise taken off, A is +0.49 and C +0.29 (0.04 to 0.41).
- **One day?** Without the heaviest day A is +0.55 and C +0.30 (0.02 to 0.46). Any other day left out moves A between +0.43 and +0.56. The comparison is +0.30 (itself) and +0.33 (companion) without the day with most whales.
- **Odd paces?** Ranks in place of paces give +0.41 (0.21 to 0.63) for A.
- **Shared changes?** B is not zero for sure. Among the largest shared changes, one group stands out: three whales on 7 July 2018 that began their hunt within minutes. A hunt starts with slow clicks and gets faster on the way down, so they changed together.
- **Recount.** A second program that shares no code gives the same three numbers ([`recount.py`](../experiments/gulf-pace/recount.py)). It is by the same agent. No second person has checked this.

## Weak points

- **No independent confirmation.** The comparison of a whale with itself was found on these data. In the first files it is the same, +0.34 (itself) and +0.25 (companion), with wide bounds.
- **Ten minutes is our choice of words, not a sharp limit.** With windows of three minutes in place of four the whale's own pace is better by 0.13 (0.03 to 0.25) after eight minutes and by 0.02 (-0.07 to 0.16) after ten.
- 25 of the 30 days are from one season at one place, the Canyon array in 2018.
- The arrays give an angle up or down, no direction and no distance. We do not know how far apart the whales were.
- Whales that hunt one after the other can be one whale on two dives. For whales heard at once that is excluded.
- We do not know the sex or size of these whales. "Mostly females" is what is known of the region.

**What would refute it:** a season with 15 days or more in which a whale's own pace ten minutes before is closer to its next one than a companion's by 0.2 or more, bounds above 0.

[Commands](../experiments/README.md#the-pace-of-the-hour) · Outputs: [first plan](../experiments/gulf-pace/test.txt), [second plan](../experiments/gulf-pace/test-more.txt), [itself and companion](../experiments/gulf-pace/selves.txt), [the hour](../experiments/gulf-pace/hours.txt), [crossing angles and gone whales](../experiments/gulf-pace/breaks.txt), [lost clicks](../experiments/gulf-pace/heard.txt), [time of day](../experiments/gulf-pace/day.txt), [ships and air guns](../experiments/gulf-pace/sound.txt), [other checks](../experiments/gulf-pace/after.txt) · [Source](../SOURCES.md#s1812g-gulf-receivers)
