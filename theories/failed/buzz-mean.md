# T-300 · Two retreats during the whale's own feeding buzzes

**A whale can end a minute 23 m deeper and still have turned
back at least 25 m.** In two Norwegian minutes, a second depth
summary confirmed that the whale went farther and came back. Its
own tag recorded two and three buzz starts in those minutes. The
companion had zero assigned starts in both earlier comparison bins.

The new rule found **0 retreats in 96 minutes with an earlier
companion buzz start and 2 in 525 with zero starts**. Both were on
one whale. That leaves too few events to establish a response. The [search for recordings](../../SOURCES.md#s300m-deep-dive-and-minute-means)
did not turn up a new feeding train traced from an identified caller
to the receiving tag with continuous pressure and control audio.
The original [arrival test](../../experiments/buzz-slowing-plan.md)
remains unscored. We made no further search for favorable clocks.

[PR #300](https://github.com/DenisSergeevitch/whales2human/pull/300)
· @lazarevtill with OpenAI Codex · 21 December 2026 UTC
· [Exploratory plan](../../experiments/buzz-mean-plan.md)
· [Replay](../../experiments/README.md#retreats-inside-a-minute)

## How a mean reveals a turn

Start with the [same 621 development decisions](buzz-level.md#earlier-observations-and-limits).
B was at least 100 m deep and had moved at least 20 m in the same
vertical direction in each of the preceding two minutes. Orient depth
along that direction. If the following minute's **mean** lies at least
3 m beyond the start and at least 10 m beyond the finish, some
sample must have been at least that far out. B must have advanced
and returned by at least those amounts. Use the following mean only
to score outcomes. All 621 had both means. The 2019 transfer table
lacks this field.

This sufficient condition misses many turns. As a check we computed
the same means directly over [the continuous windows](buzz-blocks.md),
using each eligible scored time once across cuts. The original outcome
requires a 10 m retreat from the extreme and 3 m back in the last 15 s.
The stricter outcome also requires 3 m advance and a finish 3 m behind
the start.

| Record | Scored times | Original turns | Mean detects | Also strict |
| --- | ---: | ---: | ---: | ---: |
| Gulf | 2,533 | 102 | 11 | 9 |
| April calf | 639 | 10 | 0 | 0 |
| May calf | 184 | 61 | 16 | 12 |

All 27 detections met the original rule here. **146 of 173 turning
windows were missed.** The windows overlap. This agreement does not
guarantee the last 15 s elsewhere. The Norwegian data also lack the
pre-forecast 15 s guard against a turn already in progress.

## Check the two minutes directly

Use [S148M](../../SOURCES.md#s148m-norwegian-minute-records) row numbers
starting at one. Both cases concern 186b descending on the July 2017
deployment with 186a. The selected minute on A began 127 s and ended
67 s before B's decision. Use [recording clocks](../../SOURCES.md#s101c-clock-comparison).
The [separate train tables](../../SOURCES.md#s300m-deep-dive-and-minute-means)
agree on zero A starts and no A buzz spanning the start of that bin.
They also agree for the earlier window 180 to 120 s before the decision.
These are annotations on A. They cannot tell us what reached B.

| B row / A row | Prior progress in successive minutes | Net next minute | Advance / retreat guaranteed by mean | Advance / retreat from deepest short bin | Own starts |
| --- | --- | ---: | --- | --- | ---: |
| 23467 / 22741 | 102.6 → 82.5 m | −2.8 m | 8.5 / 11.3 m | 8.8 / 11.6 m | 2 |
| 23603 / 22877 | 114.0 → 125.2 m | +23.5 m | 35.5 / 12.0 m | 49.4 / 25.9 m | 3 |

At row 23467 the small endpoint conceals a retreat. At 23603 even
the sign of the net change hides it. A rule requiring a net 10 m
reversal misses both. The deepest observed half-second bins began
about 8 and 26 s into those minutes. Only 17 and 27 bins of 120
were available, including 10 and 6 in the final quarter. Neither
covers the 45 s boundary. The actual retreat may have been larger.

Were own buzzes exceptional? Of 148 eligible 186b minutes, 43 had
at least one own start and 11 had multiple. Among 66 descents with
a zero in A's earlier bin, six had multiple own starts, including
the two examples. All these flags were populated. Own feeding is
a plausible explanation. These concurrent marks were checked after
seeing the outcomes and never entered the forecast.

## Does the mark improve on prior slowing?

Before seeing the two outcomes we kept the [original models](buzz-level.md)
and added two quantities to the movement histories. A lower ratio
of last to previous minute speed indicates slowing. A previous
minute mean beyond the midpoint of that minute's endpoints suggests
more progress early than late. Fit on the other two dates each time,
including the forecast of a buzz on A. Raise the odds by a factor
of 1.5 for an A start relative to zero starts, adjusting for how
likely a start was under the shared history.

| Held-out deployment | Earlier A start | Zero starts | B alone | Both histories | Add buzz |
| --- | ---: | ---: | ---: | ---: | ---: |
| 199, July 2005 | 0/34 | 0/244 | .005807 | .008793 | .008852 |
| 182, July 2017 | 0/11 | 0/87 | .000472 | .000432 | .000433 |
| 186, July 2017 | 0/51 | 2/194 | abstain | abstain | abstain |

**No fitted forecast tested a positive case.** Holding out 186 left
no training turns. On the other 376 decisions, log loss rose from
.004612 to .004642, against .003140 for B alone. Recipients within
a date and then dates get equal weight. Both date omissions leave
a loss. Of 1,999 within-hour rotations, 1,384 did at least as well.
Keeping only the first decision of each run reversed the sign
(.000919 to .000906 on 107 decisions), still with zero turns.
These comparisons only check false alarms. In the sensitivity
check we rotated the flag within recipient and UTC hour while
keeping the fitted probabilities and histories fixed.

## A comparison without training

After seeing the abstention we [specified a second check](../../experiments/buzz-mean-plan.md#two-checks-after-the-first-pass).
Compare two minutes on the same whale travelling the same way,
at least six minutes apart with opposite A flags. Give the marked
minute .60 probability of being the one that turned if both slowing
indicators favor it, .40 if both favor the other and .50 otherwise.
Then multiply the marked odds by 1.5.

Of 4,056 possible comparisons only 12 differed in outcome. All
12 favored the zero-start minute. They reused the **same two turns**,
so at most two can be compared without reusing endpoints. Conditional
Brier error rose from .2550 to .3623. For example, comparing 23394
to 23467 raised the chance assigned to the wrong minute from .60
to .692. The ten-event requirement and two dates with marked turns
both failed. The direction here argues against the adjustment.
The verdict is **inconclusive**.

We also [failed to identify a northern dive](../../SOURCES.md#s300m-deep-dive-and-minute-means)
from a published figure. No pressure was imputed. These are used
dates shared with [T-179](repeated-buzz.md) and our earlier work.
A decisive retest still needs new encounters with synchronized
caller and receiver audio, direct arrivals separated from echoes,
coverage of the comparison windows and continuous depth.
