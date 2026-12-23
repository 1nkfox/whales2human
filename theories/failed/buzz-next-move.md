# T-1655 · Do one whale's feeding clicks tell another's next move?

**Not shown.** A sperm whale closing in on prey makes a **buzz**, a burst of very fast clicks. Nine tagged whales, in pairs on four dates off Norway, let us ask what the buzzes of one say about *any* next move of the other: leaving the surface, ending the way down, ending the search at depth, ending the way up.

- **All four moves together: p = .22.** Links of 1.2 times the odds for each minute with a buzz, in all four moves, would have been found in all 300 tries.
- **One lead, found after the score.** In the only pair known to have stayed close, a whale at the surface left it sooner after its companion's buzzes. That is one pair on one day, and it needs a new one.

@kateryna-che · [#1655](https://github.com/DenisSergeevitch/whales2human/pull/1655) · 22 December 2026 · exploratory, all dates reused. Question, plan, programs and checks by Claude through Claude Code.
[Plan, pushed before the score](../../experiments/buzz-next-move/plan.md) (`35218dc00`) · [output](../../experiments/buzz-next-move/output.txt) · [replay](../../experiments/README.md#buzz-next-move). Second part of [day talk](day-talk.md), where neither caller nor listener was known. Parent: [T01](../current/dive-intention.md).

## The score

Minute records of [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags). Both whales wear a tag, and the field team marked the buzzes of each wearer. The cue is the number of the last five minutes in which the sender buzzed. It must tell more than the listener's own state, its time in it, its own buzzes, and whether the sender is searching at depth. For chance, one whale's record is slid against the other's 4,999 times.

| Next move of the listener | Minutes | Moves | Odds for each buzz minute | 95% | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| Leaves the surface | 991 | 104 | ×1.18 | 0.99 to 1.40 | .055 |
| Ends the way down | 1,302 | 124 | ×1.00 | 0.89 to 1.12 | .98 |
| Ends the search at depth | 1,446 | 146 | ×0.90 | 0.75 to 1.06 | .23 |
| Ends the way up | 1,199 | 138 | ×1.07 | 0.95 to 1.19 | .23 |
| **All four** | | | | | **.22** |

**The verdict leans on one date.** Leaving out one date at a time gives p .20 (29 August), .36 (1–2 September), **.04 (12 September)** and .29 (16 September). Without 12 September the planned bar would be passed, driven by leaving the surface (×1.59). That date holds a pair at least 5 km apart at one point, measured during a later sonar trial and not in the minutes scored here. This is one of seven planned variants, and the rule was set for all four dates, so the verdict stays. The other three give p .16 to .31.

**On a date left out the sender's buzzes make the forecast worse,** .536 bits lost a minute against .529 without them. The listener's own past does not help there either (.530 against .497 from its state alone), so this forecast is a weak judge.

## The lead: leaving the surface

[An earlier check](norway-pair-separation.md) found that only 241a and 241b, on 29 August, have positive evidence of staying close, and [their clicks](range-and-step.md) put them 0.2 to 2.4 km apart. Two other pairs were at least 5 and 23 km apart at some point. For 259a and 259b it is uncertain.

| Pair | Leaves the surface | Odds for each buzz minute | p |
| --- | ---: | ---: | ---: |
| **241a/b, close** | 46 | **×1.74** | **.003** |
| 244a/245a, far | 14 | ×1.74 | .23 |
| 255b/c/d, b and c far | 34 | ×0.90 | .26 |
| 259a/b, unknown | 10 | ×1.54 | .40 |

In the close pair the listener left in 27 of 359 minutes (8%) after no buzz, 10 of 98 (10%) after one or two buzz minutes and 9 of 46 (20%) after three to five.

**Tried against it:**

- **The sender's dive phase.** With its state and its time in that state held, ×1.54, p = .006. The lead stays.
- **Buzzes not yet heard,** of the next five minutes, held the same way: ×1.24, p = .13. Weaker, as listening would have it, but not clearly different.
- **Each whale as the listener:** ×1.40 (p .11) and ×2.35 (p .002).
- **Halves of the record:** ×0.90 and ×1.63. The first half shows nothing.
- **Luck in choosing.** This is the best of 16 cells, four moves on four dates. Sixteen times .003 is about .05.
- **Against it:** the field team logged these two as diving in step, and a shared rhythm finer than the phase we held could do the same. The far pair 244a/245a has the same odds, on 14 moves. [T-1445](stay-for-food.md) asked about the other end, the length of a hunt, and also found nothing.

## Limits

- **Nobody measured that a buzz reached the listener.** Buzzes are fainter than usual clicks, and at least two of the pairs were kilometres apart. Part of this sample may be whales that could not hear each other.
- Usual clicks, which carry farther, are not in the table. They enter only through the sender's state.
- The state of a minute comes from the authors' model, which also sees the minutes after it.
- With .055 for leaving the surface, odds up to 1.4 stay possible there. "Not shown" is not "absent".
- [Second program](../../experiments/buzz-next-move/recount.py), no shared code: same minutes and moves, p = .195. The same agent wrote both.

## What would settle it

**A new pair known to stay within a kilometre or so,** with buzzes marked on both tags. Fix one test now: at the surface, three to five buzz minutes of the companion against none, its dive phase held, and the past buzzes must beat the ones not yet heard. The close pairs in the click lists of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) are a first place to look. This session could not reach that file.
