# T-737 · The 95% range on wearer joining was too narrow

@vikzh with Claude Code (Opus 5.6) · [#1688](https://github.com/DenisSergeevitch/whales2human/pull/1688) · 22 December 2026 · audit of [T-737](wearer-join.md), reused recordings · [Plan, public before scoring](../../experiments/wearer-join-interval-plan.md) · [Replay](../../experiments/README.md#range-of-wearer-joining)

**The finding stands and its precision does not.** A tagged whale starts a coda 2.54 times as often in the second after another voice's coda begins. The published 95% range was 2.24–2.87. By the rule fixed in the plan it becomes **2.06–3.13**. On the full data no range we tried ends below 2.06, so the direction stands.

A **coda** is a short pattern of clicks. The **wearer** is the whale that carries the tag. A **standard error** says how far an estimate would typically move if the study were repeated.

## What was wrong

The published standard error is 0.063. Treating all 959 starts as fully independent already gives 0.080. Starts from one date share whales and circumstances, so grouping them by date should not make the estimate more certain than that.

| Range for the same estimate | Standard error | 95% range |
| --- | ---: | ---: |
| Published: leave out one date, ±1.96 | 0.063 | 2.24–2.87 |
| Every start independent | 0.080 | 2.17–2.97 |
| Likelihood profile, as T-737 used for May 2018 | 0.080 | 2.17–2.96 |
| Date sandwich, Student t | 0.059 | 2.24–2.88 |
| Leave out one date, Student t | 0.063 | 2.22–2.91 |
| **Leave out one whale, Student t** | **0.098** | **2.06–3.13** |
| Redraw the 14 dates | 0.082 | 2.23–3.14 |

The plan named the widest of four of these as the replacement before any was computed.

## Is it the method or bad luck?

We planted a known answer in the same 14 dates, redrew which silence ended each time, and counted how often the published method caught it. It should be 95%.

| Planted world | Caught, planned run | Reading by the plan |
| --- | ---: | --- |
| All dates alike | 91.85% (90.57–92.97) of 2,000 | fails |
| Dates differ (spread 0.3) | 85.75% (84.15–87.21) of 2,000 | fails |

**The method runs narrow on this design.** The first reading ended just under the planned line of 93%, so we drew 5,000 new studies after seeing it: 90.1% (89.2–90.9). A ratio of published to independent error as low as the real one (0.79) turned up in 31% of studies in the first world. So this was an ordinary result of the method, not a rare draw.

The likely reason is the uneven dates. One of them, 2 March 2015, holds 378 of the 959 starts.

## Trying to break this

- **A second program** with its own parser, silences, fit and draws agrees on 1,002 silences, 959 starts, 262 with the cue, and every range above except the redrawn dates, which it does not compute. On 300 studies per world it finds 88.0% (±3.7) and 82.7% (±4.3). The same agent wrote both programs, so this checks the arithmetic, not the reasoning.
- **Without the penalty** or **without the date with two starts** the ratio stays at 0.77 and 0.78.
- **Without 2 March 2015 the suspicion does not hold.** There the published method gives a wider error than independent starts, 0.151 against 0.113. The estimate stays at 2.52, but leaving out one whale at a time gives 1.44–4.44 (post hoc). Most of the precision comes from that date.

## What this changes

- **T-737 stays *supported*.** Its frozen verdict uses this range only to refute.
- **The comparison with remote recordings is unchanged.** Their range, 0.69–1.76 ([T-1068](remote-join.md)), still lies below ours. [T-1081](listener-rule.md) explains why the two are not like for like.
- **Other pages use the same kind of range.** We rescored none of them. [T-865](lead-placebo.md) had already grouped its own ratio by whale, and its range widened from 1.12–2.19 to 1.06–2.31. Look first at ranges that end close to 1.

## Limits

- **No new whale and no new date.** This says nothing on whether one whale reacts to another.
- **2.06–3.13 is a floor on the uncertainty.** We did not test how often it catches a planted answer. With Student t the date method still caught only 88.8% when dates differed.
- **Whales are not dates.** Fifteen wearers count here, some tagged together on one day, so leaving out one whale does not remove everything it shared. One of them (sw103a, 40 starts) is listed as unidentified and could be one of the others.
- **The planted worlds keep the silences at risk fixed**, so a redrawn start does not change what comes later.
- **The spread of 0.3 between dates is assumed**, not estimated.

## Next test

Report the range from the largest independent unit, and check how often it catches a planted answer, before quoting it. For the whales, the open question is unchanged: [two tagged whales on one clock](joining-summary.md#next-test).

Data: Assayag, Gero, Paradise and Diamant, [S19A](../../SOURCES.md#s19a-retagged-deployment), and dates from Sharma et al., [S01](../../SOURCES.md#s01-dominica-dialogues). Model and first program: @Takexito, [#737](https://github.com/DenisSergeevitch/whales2human/pull/737).
