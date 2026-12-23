# Which way does a whale go when its nose points against its travel?

**The extra cue made the five-second forecast worse.** In all five eligible
later cases the tag was rising with the nose angled down. All five ended
shallower, as both models predicted. Allowing an accelerating opening to
predict more travel toward the nose raised the error in metres squared
from **0.284 to 0.302**. Retire this forecast. Whether the effect reverses
when the nose points up is unresolved.

[T-1955](https://github.com/DenisSergeevitch/whales2human/pull/1955)
· @sotnik000 with OpenAI Codex · 23 December 2026 · exploratory
· [Plan before scoring](https://github.com/sotnik000/whales2human/blob/f7618e698056c21e8c1f5500fb1fb1fadc940f1d/experiments/tilt-or-travel/plan.md)
· [Replay and independent check](../../experiments/README.md#tilt-or-travel)

## Why the other direction went missing

After scoring, we [checked the selection](../../experiments/tilt-or-travel/audit-plan.md)
at **all 273 outside starts** on the five later dates. Before any acoustic
filters, 26 had a downward tilt during a rise and 17 an upward tilt during
a descent. All 17 of the latter were five-click series in **one excerpt**,
sw100b003 on 10 April 2015. The third mark came 0.843–0.957 s after
the first. **None was available at the 0.8 s deadline.** Lines 3073 and
3074 even share an onset. Counts of labels need not count distinct sounds.

A later deadline alone could recover at most one date for the missing
direction. We did not move it. On the surviving cases the direction
indicator is constant, making the interaction identical to the ordinary
gap contrast. The two fits can still give different numbers because they
learned on both orientations. Comparing them here cannot separate a
general downward prediction from one that depends on tilt.

## What was predicted

[#777](sweep-lag.md) tracked pitch and depth agreement after the fourth
click. [#728](depthcurve.md) predicted travel against tilt after a speaker
change. [Gap order](depth-order.md) tested a general descent cue.
Here pressure and pitch already disagree before the first mark. A whale
can be completing a turn, or its tag can follow ordinary swimming motion.

Use Sharma et al.'s [S01](../../SOURCES.md#s01-dominica-dialogues) labels
from the Dominica Sperm Whale Project. At 0.8 s after an outside start
use (first gap − second gap) / (first gap + second gap), positive for
quickening. Predict the change in depth from issue to five seconds later
on Jacobs et al.'s [S06 v2](../../SOURCES.md#s06-depth-and-posture) tag.
Depth increases downward. Read half-second trailing medians at native rate.

Both fits know the wearer's depth, tilt, recent movement through issue,
prior activity, opening span and both signed and absolute gap contrast.
Add the signed contrast multiplied by +1 for nose down and −1 for nose up.
Train both ridge fits once on earlier dates. The [plan](../../experiments/tilt-or-travel/plan.md)
gives the exact features, penalty, clocks and failure rules. The two
orientations in training had 54 quicker and 25 slower openings with the
nose down, 8 quicker and 5 slower with the nose up. The added slope was
+0.04654 m per training SD.

## Every later forecast

Entries are metres. Negative values mean a rise. The first column is the
line in S01, counting the header. The largest miss was on 091a. The nose
pointed down by 12.7° but the preceding rise was just 1 cm over two
seconds. After a quicker opening, allowing for tilt moved the forecast
even farther from the 1.55 m rise.

| Line | Tag | Gap contrast | Actual | Base | Add interaction |
|---:|---|---:|---:|---:|---:|
| 2693 | 091a | +.0325 | −1.553 | −.693 | −.665 |
| 3046 | 100b | +.2399 | −.054 | −.239 | −.214 |
| 3053 | 100b | +.2976 | −.352 | −.220 | −.195 |
| 3055 | 100b | +.2279 | −.551 | −.146 | −.121 |
| 3808 | 134a | −.0041 | −.530 | −.333 | −.334 |

Average squared errors first within each date, then equally over dates
with scores. The update helped **two cases and one date**. It missed
the required 2% improvement and the minimum ten cases per orientation.

| Date | Cases | Base | Add interaction | Gain if date omitted |
|---|---:|---:|---:|---:|
| 2015-04-01 | 1 | .740414 | .789781 | −.002972 |
| 2015-04-10 | 3 | .072091 | .078546 | −.024428 |
| 2016-05-13 | 1 | .039116 | .038605 | −.027911 |
| Equal dates | 5 | .283874 | .302311 | |

Predicting zero cost .945988 m² and repeating the prior five-second
change cost .588412. Gain was −.018437 m² (95% percentile interval
−.040069 to −.000998 over the 27 ordered date resamples). Three dates
give very coarse uncertainty. Only the three cases in sw100b002 could
exchange cues. Of 999 within-excerpt rotations including identity, 668
did at least as well (95th percentile −.018216 m²). There are only
three distinct rotations.

## Challenges

Rebuild the sample and refit for each planned check. The pre-cue
comparison uses a future acoustic label as a diagnostic only. All
sensor offsets are illustrative, with unknown filtering delay and drift.

| Check | Train | Test | Test dates | Base | Add interaction |
|---|---:|---:|---:|---:|---:|
| Motion 10 s earlier | 93 | 6 | 4 | 4.362061 | 4.364850 |
| Motion 0.5 s earlier | 86 | 6 | 3 | .684283 | .693198 |
| Motion 0.5 s later | 96 | 6 | 3 | .164647 | .174067 |
| At least 5° and 5 cm | 54 | 2 | 1 | .041394 | .137255 |
| Space decisions by 6 s | 64 | 4 | 3 | .285764 | .321813 |

The loss was smaller before the cue. Moving the clock earlier by 0.5 s
added line 3816, later added 3011. Neither change reversed a retained
orientation. Two additional checks after the first tally also failed.
Only line 3055 had already moved toward the nose by issue. On the other
four, still in conflict, frozen fits scored .268463 and .284500. Omitting
061b, which contributed 59/92 training cases and 11/13 nose-up cases,
gave .276993 and .291159.

## Coverage and assignment

These are [previously studied dates](../../experiments/README.md#which-recordings-count)
shared with [#1741](../current/count-repeat-transfer.md). Use one tag per
date, no 133 clock correction and no alternate annotations. Earlier and
later recordings are disjoint by date. Animals and social units can recur.
The ledger distinguishes original collection, annotation and sensor release.

| Panel | Dates | REC | Series | Clicks | Outside starts | <3 by issue | Gap <10 ms | Competing marks | History or stop | No conflict | Scored |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Earlier | 7 | 103 | 2491 | 13973 | 1525 | 514 | 3 | 488 | 8 | 420 | 92 |
| Later | 5 | 28 | 423 | 2507 | 273 | 60 | 0 | 91 | 0 | 117 | 5 |

Exclusions run left to right. There was no missing follow-up after
eligibility in either cue class. Earlier tags 106a, 114b, 119a, 061b,
078a, 085a and 090a supplied 0, 0, 2, 59, 11, 18 and 2 decisions.
Later 097a and 115b supplied none. The replay lists per-tag spans and
stops, including conservative release exclusions. Hiding later marks
left the prefix decisions unchanged.

The outside labels are provisional. No full train on 091b or 100a
matched any of the four scored openings on their companion tags by
equal count and all gaps within 2 ms. There was no second S01 view of
134a. No prior wearer credit entering a scored history matched a sibling
wearer credit under that screen. Removing such credits changed nothing.
The screen uses complete series only after scoring. It cannot verify
who produced a sound or exclude echoes, masking or timing errors.
An unmarked interval does not establish silence. The marks are on the
recording clock. No path delay to the ear, hearing or reaction is assumed.

Codex implemented the plan and an independent implementation rebuilt
the histories by searching native sample times and solving an augmented
least-squares system. It reproduced every later line and both forecasts
to ten decimal places. This checks arithmetic on the same recordings.

A future test needs synchronized independently assigned sources, both
orientations across several encounters and a deadline checked for coverage
before reserving outcomes. That would separate ordinary surfacing from
a response that changes direction with posture.
