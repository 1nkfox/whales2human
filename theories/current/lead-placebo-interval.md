# T-865 · Heard or not yet heard: the lead of the heard coda is fragile

@vikzh with Claude Code (Opus 5.6) · [#1705](https://github.com/DenisSergeevitch/whales2human/pull/1705) · 22 December 2026 · audit of [T-865](lead-placebo.md), reused recordings · [Plan, committed before scoring](../../experiments/lead-placebo-interval-plan.md) · [Replay](../../experiments/README.md#range-of-the-lead-placebo)

**T-865's verdict *directional* does not hold up firmly.** Codas a tagged whale had already heard went with its next start more strongly than codas it had not heard yet, by a ratio of 1.57. The published 95% range was 1.12–2.19. By the rule fixed in the plan it becomes **1.02–2.39**. It still excludes 1, but only just, and chance alone reaches a lead this clear in **3 to 6%** of planted worlds where dates or whales differ. The plan allowed at most 2.5%.

A **coda** is a short pattern of clicks. The **wearer** is the whale that carries the tag. A **planted world** redraws the starts in the real recordings so that the answer is known.

## Why it matters

A coda that begins just after the wearer starts cannot have caused that start. If heard codas lead clearly, the sound itself may matter. If they do not, both whales may simply start at the same moments. T-865 is the main sign of a lead on the 2014–2016 tags.

## The range

| Range for the same ratio | Standard error | 95% range |
| --- | ---: | ---: |
| Published: leave out one date, ±1.96 | 0.171 | 1.12–2.19 |
| T-865's own check: leave out one whale, ±1.96 | 0.198 | 1.06–2.31 |
| Every start independent | 0.098 | 1.29–1.90 |
| Date sandwich, Student t | 0.130 | 1.18–2.07 |
| Leave out one date, Student t | 0.171 | 1.08–2.27 |
| **Leave out one whale, Student t** | **0.198** | **1.02–2.39** |

Unlike [T-737](wearer-join-interval.md), the published error is not below the independent one. The problem here is how often the rule raises a false alarm.

## False alarms when there is no direction

Both cues were set equally strong, and which silence ended was redrawn 2,000 times per world. A sound rule says *directional* in 2.5%. The last two columns ask how often chance does at least as well as the real data.

| Planted world | T-865's rule says *directional* | As clear as the real lead, by date | By whale |
| --- | ---: | ---: | ---: |
| All alike | 4.0% (3.2–5.0) | 1.5% | 2.9% |
| Dates differ | **6.1% (5.1–7.2)** | 2.9% | 5.0% |
| Whales differ | **7.7% (6.6–8.9)** | 4.4% | 5.6% |

How much dates and whales differ was not assumed. We took the spread, 0.3, whose planted errors match the published one.

## Trying to break this

- **A second program** with its own silences, covariates, draws and refits gives the same ranges. In 1,000 studies per world the chance of a lead this clear is 3.4 to 5.5% (each ±1.1 to 1.4). The same agent wrote both programs, so this checks the arithmetic, not the reasoning.
- **A smaller or larger spread**, 0.2 or 0.4, gives 2.9 to 5.2%. The verdict does not hang on 0.3.
- **Without the penalty** the range is 1.04–2.38.
- **Without 2 March 2015**, which holds 378 of 959 starts, the ratio falls to 1.38 and the range to **0.75–2.53**. T-865 had already found 0.94–2.01 without that tag.

## What this changes

- **T-865's frozen verdict was applied correctly.** Its rule was a little too easy to pass. Read the lead as a hint and not as an established direction.
- **Its other findings stand.** A coda not yet heard still goes with a start (1.91), and within half a second the two sides are equal.
- **May 2018 is unchanged.** It was already inconclusive (0.82–3.69), and used another method.
- **Whether a whale reacts to the other stays open.** This does not show that it does not.

## Limits

- **No new whale and no new date.** One audit cannot decide the question on the same 14 dates.
- **Missed marks are not in the planted worlds.** T-865 reports that late clicks are harder to find after a start. That would favour *heard* and weaken the lead further.
- **The silences at risk stay fixed**, so a redrawn start does not change what comes later.
- **One wearer is listed as unidentified** (sw103a) and could be one of the other fourteen.

## Next test

Unchanged from T-865: a new annotated tag collection, or [two tagged whales on one clock](joining-summary.md#next-test). Before scoring it, run the chosen rule on planted worlds without a direction and set the threshold where it raises 2.5% false alarms.

Data: Assayag, Gero, Paradise and Diamant, [S19A](../../SOURCES.md#s19a-retagged-deployment), and dates from Sharma et al., [S01](../../SOURCES.md#s01-dominica-dialogues). Question, model and first program: @YevgeniyMovsesov, [#865](https://github.com/DenisSergeevitch/whales2human/pull/865).
