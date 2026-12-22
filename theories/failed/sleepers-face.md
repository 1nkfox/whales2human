# T-NNNN · Do sleeping sperm whales face each other, or north?

**Neither is shown.** Sperm whales rest upright, and we asked where their backs point. They turn slowly like logs, and may go once around or more in a rest. Two that rest side by side at the same time do not keep one position to each other: the angle between their backs is no more alike over their nine common rests than over mismatched ones (.46 against .62, p = .94). Over eight tags the backs lean to magnetic north (350 degrees, p = .045), but the limit was .025, and the eight tags are five whales.

2026-12-23 · exploratory · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · follows [T-1621](https://github.com/DenisSergeevitch/whales2human/pull/1621) · [Plan](../../experiments/sleepers-face/plan.md) in [c28da10](https://github.com/boris-timofeenko/whales2human/commit/c28da1015f038897c1c53f92a08b819c092e95aa) before any direction in a rest was computed · [Output](../../experiments/sleepers-face/results/)

## Why ask

Photographs show sleeping sperm whales standing in loose groups. If each kept its face or its back to the others, that would be a sign that they attend to one another in their sleep. And lying cattle and deer line up with the magnetic field ([Begall and colleagues 2008](https://doi.org/10.1073/pnas.0803650105)). We found no earlier look at either in whales.

## Result

31 rests of 9 to 24 minutes on eight tags. The direction of the back comes from acceleration and magnetometer and agrees within 2 degrees between two ways to compute it, tested on the same whales while they swim.

| Test, limit .025 | Found | By chance | p |
| --- | ---: | ---: | ---: |
| Same angle to the companion in all common rests | .46 | .62 | .94 |
| Backs of eight tags one way | .67, toward 350° | | .045 |
| The same, one direction for each of five whales | .84, toward 347° | | .038 |
| Backs against the sun, no vote | 0.11, at 89° to it, 31 rests by day | | 0.627 |

A likeness of 1 means always the same angle, 0 none.

**They turn.** The net turn is 126 degrees in 10 minutes in the median rest (quartiles 58 and 217). PINCHY and FORK had their backs at 34, 324, 133, 272 and 11 degrees to each other in five rests, LAIUS and SOPH at 322, 55, 206 and 328.

## What this excludes

A habit that keeps rests or whales within 20 degrees would have been found in 99% of made-up sets, within 40 degrees in 85%. **So a firm position to the companion is excluded for these two pairs.** A loose one, and any habit of whales in general, is not.

## The lean to the north

It is the kind of result that comes and goes with few whales. PINCHY and FORK rested side by side on one day and FORK is there three times, so there are fewer than eight independent directions. A current that turns floating bodies, or the light of the sun, could do the same as a magnetic sense. We do not pursue it on these data.

**Next decisive test.** Tags on resting whales of another place. Frozen: the mean directions of the backs of new whales, one for each, lie closer to magnetic north than to south in at least 8 of 10.

## What to preserve

- An upright whale has no heading. The `head` of the tag files jumps when the nose points up. Use the direction of the back.
- The formula for it is easy to get wrong. Ours was, until we checked it on swimming whales. `check.py --awake` does that.

## Limits

- Two pairs, five whales, one place, spring of 2014 and 2015.
- The tag gives direction and not position. Two whales can keep their faces to each other while they circle, and we would not see it.
- The clock of LAIUS and SOPH comes from written times. For slow turns that does not matter.

## Credit

Tags and movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Names and tag times: [S19A](../../SOURCES.md#s19a-retagged-deployment). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
