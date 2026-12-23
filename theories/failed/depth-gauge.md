# T-1963 · Can a listener hear from the tempo of a call how deep the caller is?

**No, not within a dive.** Off Dominica sperm whales make the call 5R1 on the way down, some eight in a dive. If each came a little faster or slower as the whale sinks, the call would be a depth gauge for others. It does not: for each 100 m deeper its length changes by +0.8% (95% from −2.0 to +3.5, p = .59). From one call to the next in a dive it scatters by 3.6%. **So the beat of the call holds while the pressure on the air in the nose more than doubles.**

2026-12-23 · planned prediction failed, spent tags · @boris-timofeenko · [#1963](https://github.com/DenisSergeevitch/whales2human/pull/1963) · [Plan and power](../../experiments/depth-gauge/plan.md) in [9a28c25](https://github.com/boris-timofeenko/whales2human/commit/9a28c25c94333966df34ccefeb283187991f125a), before any length was set against depth within a dive · [Output](../../experiments/depth-gauge/results/)

## Why ask

The *type* of a call tells that the caller is going down ([#1947](https://github.com/DenisSergeevitch/whales2human/pull/1947)). A finer sign inside the type could tell how far down. And the air that makes the clicks shrinks with depth, so the tempo might change by itself.

## Result

A run is all calls of one type in one dive while the whale goes one way, at least 4 calls over at least 30 m. The length of a call is the sum of its first four gaps.

| Type and way | Runs, calls | Dates | Length for each 100 m deeper | p |
| --- | ---: | ---: | ---: | ---: |
| **5R1 going down, the vote** | 19, 190 | 9 | **+0.8% (−2.0 to +3.5)** | **.59** |
| 1+1+3 going up | 8, 106 | 5 | −1.5% (−3.3 to +2.0) | .44 |
| 1+1+3 going down | 4, 96 | 2 | +7.6%, one date up and one down | |

The median run of 5R1 goes from 81 to 199 m. Single runs go both ways, 11 up and 8 down.

**The second program** takes two calls in a row. The deeper one is the longer one in 51% of 149 pairs of 5R1 (p = .95), and in 52% of 86 pairs of 1+1+3 going up.

**The small number hangs on the weights, the answer does not.** @YevgeniyMovsesov wrote a program from the plan alone. All 31 runs come out the same, in slope and number of calls. With dates weighing alike the vote is +0.1% (−3.3 to +3.5), with other weights +0.4 and +0.5%, none with p below .7.

## What it means

- **The tempo of one type is no depth gauge.** Use the type, or the sound of the clicks ([T-1572](../current/caller-depth.md)).
- **Pressure does not set the beat.** From 81 to 199 m it rises 2.3 times. A beat that hung on the volume of the air would change by far more than the 3.5% that the interval leaves open. This fits a rhythm timed by the whale. It does not prove one.
- **For models:** calls of 5R1 from different depths of a dive may be pooled for their tempo.

## Limits

- A change of 5% for each 100 m would have been found in 82% of made-up sets, 3% in 46%. A finer gauge is not excluded.
- Depth and time go together on the way down. Two effects of opposite sign could cancel.
- One clan, 11 tags, all used before. Types are those of the table, and a call that came out much slower would have been given another type.
- The second program stopped with an error at its first run and was mended after the score, in the line that compares names of tags.

## What to preserve

- Within a dive every call has its neighbours as a yardstick. That takes the whale and the day out of the question.

## Credit

Calls: [S19A](../../SOURCES.md#s19a-retagged-deployment). Depth: [S06](../../SOURCES.md#s06-depth-and-posture). Both rest on the field work of the Dominica Sperm Whale Project. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
