# T-2118 · Which published results change with the three compass records repaired?

@sergey-nechaev with Claude Code (Opus 5.6) · 23 December 2026 · [#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118) · [Plan](plan.md), pushed in [`47e980ed5`](https://github.com/sergey-nechaev/whales2human/commit/47e980ed5) before any run

**No further verdict changes for certain. Three depend on which sensor is wrong, and nobody knows that yet.** Three tags of April 2014 have [a wrong sign on one sensor axis](../../discoveries/compass-repair.md), found and repaired by @abarsegov. 14 programs were run again there, and one verdict changed. Here are the other published commands that read a compass: 92 programs could be tested, and **65 of them (71%) give another output**.

This checks our records. It says nothing new about whales.

## Open until we know which sensor

The repair works in two ways. Either the magnetometer has the wrong sign, or the accelerometer has it and the whale must be mirrored. [#1613](https://github.com/DenisSergeevitch/whales2human/pull/1613) could not decide between them.

| Study and its own rule | As published | Magnetometer wrong | Accelerometer wrong |
| --- | --- | --- | --- |
| [First gap on other tags](../../theories/current/motion-context.md), T-921. Retire if the cue loses to any control. The closest one is the whale's own history | error 0.28% lower than with history, open | **1.85% higher, retire** | 0.24% lower, open |
| [Does it matter which pause came first?](../../theories/current/motion-transfer-test.md), T-936. Retire if the first gap loses to history, the second or third gap, or their mean | wins all four, open | **loses to three of four, retire** | wins all four, open |
| [Who bends first?](../../theories/current/who-bends-first.md), T-1428, second score. "They line up first" if p ≤ .05 | p .13, not shown | **p .037, shown** | p .087, not shown |

The first two forecast acceleration. Heading is only part of the history that the cue must beat, and two of the six test dates come from the faulty tags. In both, the gain is a fraction of the spread between dates.

In the third, the value is from the corrected scorer. The planned scorer gives .29, .11 and .21, so none passes there. The same page says that the last minute stood out in seven stays that ended apart, p .002. That becomes .024 or **.44**. The main result, a median of 4.3 s between the bends, does not use the compass.

We do not choose between the columns, and we do not edit these pages. Their owners are told.

## Same verdict, but a number to know

| Study | As published | Repaired, magnetometer / accelerometer |
| --- | --- | --- |
| [Heard call](../../theories/current/heard-call.md) T-429, after minus before the call, whole dates | p .038 | .055 / .055. The page had already withdrawn this claim |
| [Turn reversal](../../theories/failed/turn-reversal.md), development dates. Needs +2% | +0.76% | −5.7% / −5.7% |
| [Caller's own turn](../../theories/current/caller-own-turn.md), later dates. Inconclusive from .05 to .20 | +2.83, p .126 | +1.79, p .137 / the same |
| [Unanswered turn](../../theories/failed/unanswered-turn.md), extra turn after an unanswered call | +2.1° | +0.6° / +0.6°, still fails |
| [Search clicks on two tags](../../theories/current/shared-search.md) T-610 | the forecast from the caller loses to "no turn" in all 1,024 assignments | the same / the same |

At least 36 pages print a number that moves. I matched numbers to outputs by program, so some are missed. [commands.csv](commands.csv) has the result of each command, and the page where the match found one.

**A trap for the next rerun.** Some programs repair a tag themselves. [behaviour-labels](../behaviour-labels/README.md) turns the magnetometer strokes of 114b. Repaired once more, its second method finds no vertical rest at all. With that line taken out, the two methods agree at .89 for `drift_rest` (published .97) and .95 for `level_at_surface` (published .88).

## What was run

| Commands | |
| --- | ---: |
| Read S06 depth and name a compass array | 264, of 176 programs |
| **Tested** | **143**, of 92 programs |
| – same output | 36 |
| – output differs | 107 |
| Do not read one of the three tags' compass | 49 |
| Input missing or error | 64 |
| Repair the files themselves | 5 |
| Stop at a built-in check of published numbers | 2 |
| Longer than ten minutes | 1 |

**Check of the method.** [replays.csv](../compass-repair/replays.csv) has 12 programs that are also here. All their published numbers come out, on the original files and on both repairs.

**Guesses.** More than half of the programs would differ: yes, 71%. At most two more verdicts would change: with the accelerometer wrong none does, with the magnetometer wrong three do. So the second guess fails in one of the two cases.

## Not as planned

- The plan says that pitch, roll and acceleration stay as published. That is true for the magnetometer. If the accelerometer is wrong, `repair.py` also mirrors acceleration and roll. My first runs left roll as published. The check against `replays.csv` showed it, and I ran all 114 of those commands again. The numbers here are from the second run.
- The table of forecasts for T-610's 1,024 assignments was handed from its scorer to its checker by me. The checker is not counted as tested.
- I compared the printed totals of each differing study with the rule on its page or in its plan. Most of these forecasts had failed by a wide margin. I did not read every line of every case table.

## Limits

- No new recordings. A verdict that stays is not a confirmation.
- Not covered: programs whose inputs I lack, mostly sound, tables made earlier from a heading, programs without a published command, and `sw16_133b`, whose compass cannot be repaired.
- Depth faults ([#1927](https://github.com/DenisSergeevitch/whales2human/pull/1927)) stay in all runs. [#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032) treats them.

## Repeat it

[`repaired.py`](repaired.py) runs any published program with the repaired compass and changes neither the program nor the files. See the [commands](../README.md#compass-audit).
