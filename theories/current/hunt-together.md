# T-1351 · Tagged whales that share clicks hunt at the same time

**On nine dates, whales tagged near each other clicked for prey in the same minutes far more than their own rhythms give by chance** (correlation +.39, chance .00, p = .0002).
Whales 5 to 54 km apart on two dates did not (-.06).
**Being tagged on the same day is not enough.** The two pairs that share almost no clicks hunted at opposite times, and the 12 that share 20 or more all hunted together (after @tutaf, [below](#which-pairs)).

This is coordination of when they hunt and rest, not of single dives, and not yet a signal. It says there is something for a listener test to explain. Several tests here took it for granted:
[T-373](dive-phase.md), [T-1229](companion-stop.md), [T-1284](../failed/sonar-on.md) and [T-1328](silence-or-schedule.md).

@Danikanik · [#1351](https://github.com/DenisSergeevitch/whales2human/pull/1351). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, committed before the score](../../experiments/hunt-together/plan.md)
· [output](../../experiments/hunt-together/output.txt) · [replay](../../experiments/README.md#hunt-together). Exploratory: every date has been used here before.

## The score

A minute counts as hunting if the tag lists at least 10 clicks. Clicks on both lists were dropped first. Chance turns each whale's record round by its own random amount.

| Whales | All minutes | More than 20 min from any shared click |
| --- | ---: | ---: |
| **Side by side, nine dates, 14 pairs** | **+.39** (p .0002) | **+.29** (p .0002) |
| 5 to 54 km apart, two dates | -.06 (p .85) | -.09 (p .91) |

The second column rests on 13 of the 14 pairs. One pair of 19 March 2015 keeps only 38 such minutes, below the 60 that the program asks for.

**Why the second column.** For seven dates the clock is known only because both tags once heard the same clicks. Those whales were under water together at least once, which favours a yes. The rule asked both columns to pass, and both did.

## Trying to break it

All in the stricter form, chosen after the score.

| Attack | Result |
| --- | --- |
| Without any one date | +.24 to +.35, p at most .004 |
| Only the two dates whose clocks do not rest on shared clicks | +.53, p .0005 |
| Only the other seven | +.22, p .014 |
| 3 or 30 clicks a minute instead of 10 | +.30, +.28 |
| 45 minutes around shared clicks left out | +.35 |
| Chance moves of only 15 to 90 min, which keep long spells of hunting and rest | chance rises to +.13, p .004 |
| A second program sharing no code | +.386 and +.302, far pairs the same to three decimals |

Moving one record by 10 minutes still gives +.25, by 30 minutes +.12. They overlap in time and need not leave together.

**Corrected 2026-12-22: this is not dive-by-dive coordination.** The first version of this page read the last chance level as "most of it is shared dives". A stricter follow-up, [T-1357](../failed/stay-in-step.md), keeps every start after a rest
and puts each whale's own hunts and pauses between rests in another order. That gives +.31, as much as the real +.29. **Starting to hunt together after a rest is enough to explain the score.**

## Which pairs

@tutaf [compared](https://github.com/DenisSergeevitch/whales2human/pull/1351) each pair's score with the number of clicks that both tags list. We get the same numbers. The comparison was made after the score.

| Pairs | Clicks on both lists | All minutes | More than 20 min from them |
| --- | ---: | ---: | ---: |
| 19 March 2015, a and b | 0 | **-.37** | -.37 |
| 19 March 2015, b and c | 6 | **-.36** | -.37 |
| The other 12 | 20 to 3,036 | +.14 to +.79 | -.01 to +.73, one with too few minutes |

- **So the result is about pairs that share clicks**, not about every pair tagged on one day. Both exceptions include the same whale, 078b.
- **More shared clicks do not mean more in step.** The pair with 519 scores +.14, the one with 20 scores +.45.
- **It is partly circular.** Tags list the same clicks only if the whales were near each other while at least one was clicking.
- **A check with pressure sensors agrees.** In [#1363](https://github.com/DenisSergeevitch/whales2human/pull/1363) @tutaf finds +.41 on five of these dates, and -.05 (p = .64) for three pairs of other dates that share almost no sounds.

**It is uneven.** By date the correlation runs from .00 on 19 March 2015, where two of four pairs hunt at opposite times (-.37 and -.36), to +.79 on 31 March 2015.

## What it does not say

- **Not who leads, or how.** Sight, touch, habit, prey and sound would all do this. T-373 found no pull of one whale's dive cycle on the next dive of another, on some of the same days.
- **The far pairs are a thin control.** Two dates, both in Norway, where males hunt alone. They argue against a shared time of day there, not in the Caribbean.
- "Side by side" is known from tagging and shared clicks, not from positions. For 078b, tagging on the same day did not mean it.

## What would settle it

Pairs with GPS or measured ranges, where the same two whales are near for hours and then apart. In [T-1349](https://github.com/DenisSergeevitch/whales2human/pull/1349) one such pair showed no link between distance and being in step, up to 2.4 km.
To reach a signal, find moments when only one whale could have known that the other was leaving.
