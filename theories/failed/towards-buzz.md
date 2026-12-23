# T-2061 · Does a hunting whale swim toward the depth where its companion has just buzzed?

**Not supported.** A sperm whale closing in on prey makes a **buzz**, a burst of very fast clicks. We asked if another tagged whale,
hunting at a different depth, heads for that depth in the minute after the buzz.

- After **823 buzzes** the listener moved **1.26 m** further toward the buzzer's depth than after falsely placed ones (95%: −0.87 to +3.38 m), **p = .12**.
- In the minute before the buzz the figure was −0.63 m. After beats before with p = .099, short of the planned .05.
- The test would have found a pull of 4 m in 78% of made-up worlds and one of 6 m in 98%. **A pull of one to three metres stays possible.** The numbers lean that way.

@kateryna-che · [#2061](https://github.com/DenisSergeevitch/whales2human/pull/2061). Claude through Claude Code chose the question, wrote both programs and tried to break the result.
[Plan, pushed before the score](../../experiments/towards-buzz/plan.md) (`e4edf59d7`) · [full output](../../experiments/towards-buzz/output.txt) · [replay](../../experiments/README.md#towards-a-buzz).
Exploratory: every date was used in this project before. Parent: [T01](../current/dive-intention.md).

## Why ask again

[T-1088](buzz-depth-pull.md), [#347](buzz-turnback.md) and [#1038](buzz-time-direction.md) found no such pull off Norway. Their records come by the minute, so the
forecast began at least 30 s after the buzz, mostly 66 to 114 s. A quick answer could have been missed. Click times ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales))
let us start 5 s after the buzz and add the Mediterranean, Dominica and the Azores.

## The score

Each listener's own forecast from its last minute, its depth and the age of its hunt is taken off first. Chance comes from moving each sender's buzzes along the shared hunting time.

| Dates | Buzzes | Toward the buzz, m | 95% | p | Minute before, m |
| --- | ---: | ---: | ---: | ---: | ---: |
| **All four, which decide** | 823 | **+1.26** | −0.87 to +3.38 | **.12** | −0.63 |
| 2003-09-10 Mediterranean, three whales | 254 | +1.90 | −1.21 to +5.12 | .12 | −2.09 |
| 2018-05-20 Dominica | 186 | +3.00 | −0.57 to +6.46 | .06 | +0.71 |
| 2019-08-29 Norway | 366 | +0.20 | −3.54 to +3.80 | .46 | −0.72 |
| 2021-08-03 Azores | 17 | −2.83 | −17.37 to +10.91 | .65 | +8.21 |
| Far pair, 40 to 54 km apart, cannot hear | 79 | +1.98 | −2.37 to +6.43 | .19 | +2.87 |

Two of the three planned conditions failed: p, and beating the minute before. The third held: the score stays above chance without any one date (+0.75 to +2.15 m).

Planned variants: next 30 s +0.62 m (p .11), next 120 s +3.18 m (p .07), a start 15 s after the buzz +0.79 m (p .24), depths 150 m or more apart +2.84 m (p .07),
30 to 150 m apart +0.53 m (p .33), a listener not buzzing itself +0.62 m (p .29).

## What leans the other way

- **Without the Norwegian date** the score is +2.15 m, p .040, and beats the minute before with p .044. One of four such rows, not corrected.
- **Three of twelve directions** have p under .05: sw18_140b buzzes and 140a moves +7.58 m (p .010), sw03_253c and 253a +7.24 m (p .016), sw03_253b and 253a +5.97 m (p .047).
  Turned round, none does: −1.75, +3.66 and +0.53 m.
- **It hangs on one or two listeners.** Without 18_140a the whole score falls to +0.46 m (p .35), without 03_253a to +0.63 m (p .29).
- **The far pair scores +1.98 m**, more than the near ones together, and those whales could not hear each other's buzzes. A lean of this size needs no hearing.

## Trying to break the "no"

Chosen after the score, in [after.py](../../experiments/towards-buzz/after.py).

- **Forecast learned from the listener's other hunts only.** The planned one had seen the tested minutes. This gives +1.58 m, p .070.
- **Other limits for a buzz.** Gaps under 0.05 s: +1.85 m, p .069. Under 0.2 s: +1.63 m, p .052, and .050 against the minute before. The closest any variant with all dates comes.
- **Clocks.** Moving each later tag by −20 s changes little (+1.24 m). By +20 s leaves +0.16 m. The clocks rest on earlier work here, not on this test.
- **Recount.** [recount.py](../../experiments/towards-buzz/recount.py), written from the plan before the score was seen, shares no code with the scorer. Same 823 buzzes, +1.26 m, p .124. The same agent wrote both.

## What this does not say

- **Nobody measured that a buzz reached the listener.** Buzzes are fainter than usual clicks. Whales may ignore the news or may not hear it.
- Depth is one direction of three. A whale could swim toward a buzz without changing depth.
- The buzzes are not independent trials: nine listeners, four dates, and three whales of 2003 share the same hours. The random steps keep the rhythm of each pair, but do not turn four dates into more.
- A buzz is an attempt, not a catch.

## What would settle it

The sound of a companion's buzz marked **as received** on the listener's tag. Then the same score for heard and unheard buzzes of one companion.
On new dates, the pair of rules to test is this score with the 5 s start, against the minute before. To see a pull of 2 m with these spreads takes several times as many buzzes.
