# T-1845 · Do sperm whales spin to the left on the way down and up?

**No side is shown there.** Hunting sperm whales roll onto their back by the left side in 62% of cases ([#1838](https://github.com/DenisSergeevitch/whales2human/pull/1838)). On the steep way down the same whales also turn about their long axis, nearly three turns in a dive, but to the left in only 52% of 139 ways (95% from 39 to 64%). On the way up it is 52% of 125. So by the plan the left side belongs to the hunt and not to every turn of the body.

2026-12-23 · planned prediction failed · @boris-timofeenko · [#1845](https://github.com/DenisSergeevitch/whales2human/pull/1845) · [Plan](../../experiments/corkscrew/plan.md) in [e98a82e](https://github.com/boris-timofeenko/whales2human/commit/e98a82e9210e10691f8c296f6986dc1ec3d9c27c), before the direction of any spin was looked at · [Output](../../experiments/corkscrew/results/)

## Why ask

#1838 counts rolls only while the body is near level, for the roll in the tag files has no meaning when the nose points down. A habit of the body should show in the steep parts of a dive too. Risso's dolphins begin their deep dives with a spin, always to the right ([Visser and colleagues 2021](https://doi.org/10.1098/rsos.202320)).

## Result

22 tags, 17 whales, off Dominica. The spin comes from the raw axes and the compass, second by second. While the body is level it equals the change of the roll in the file (r = .98).

| | Net spin to the left, turns | Whales to the left | p, limit .025 | Ways to the left |
| --- | ---: | ---: | ---: | ---: |
| **Way down**, 139 | +0.24 (−0.01 to +0.51) | 12 of 17 | .11 | 52% (39 to 64) |
| **Way up**, 125 | +0.01 (−0.09 to +0.10) | 10 of 17 | .84 | 52% (41 to 63) |
| Second program, way down | +0.24 | 13 of 17 | .08 | |
| Second program, way up | +0.00 | 10 of 17 | .93 | |

The plan called it a habit of the hunt only if the interval of the share of ways down stays below 70%. It does.

**A leaning to the left on the way down is not excluded.** The mean spin is positive and one whale, FRUIT, has +1.8 turns. If 60% of ways went left, the vote would have found it in 31% of made-up sets only. A share like that of the hunt could just hide. A clear habit like that of Risso's dolphins could not.

## What it means

- **Sperm whales have no corkscrew of their own.** They turn on the way down, now to one side and now to the other.
- The left side of #1838 is hardly a property of the tag or of its place on the back. The same tags show no side here, and the spin does not follow the lean of the tag (r = −.16, p = .49).

**Next decisive test.** Killer whales by the program of #1838, a plan for which is [frozen](https://github.com/boris-timofeenko/whales2human/commit/2ed7eb91d5322964904fe16027c831bfe09bed25).

## What to preserve

- Turning about the long axis can be read at any pitch from acceleration and compass. Smooth both over 3 s first. Without that the sense came out wrong for some tags.
- Four tag files have a compass whose dip jumps between two values: sw14_106b, sw14_114b, sw14_119b, sw16_133b. Do not use their heading without a check.

## Limits

- Five whales wore two or three of the tags. All dates are spent for other questions here, 1 and 10 April 2015 as already scored ones.
- The way down ends where the whale reaches 85% of its greatest depth. A spin at the very start, in the first 20 m, is left out.

## Credit

Tags and movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Names: [S19A](../../SOURCES.md#s19a-retagged-deployment). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
