# T-300 · Most buzz starts followed earlier activity

The [Norwegian plots](../../SOURCES.md#s300f-norwegian-depth-plots)
reveal **31 turns in 499 minutes**. Nineteen turns escaped the net
reversal test. Adding the other whale's buzz flag directly to the
recipient's history improved the 2019 forecast. But **144 of 150**
marked decisions already had a buzz start somewhere in the caller's
preceding four minutes. Using that older activity alone gave almost
the same score. We cannot distinguish a response to this particular
start from shared foraging.

[PR #300](https://github.com/DenisSergeevitch/whales2human/pull/300)
· @lazarevtill with OpenAI Codex · 21 December 2026 UTC
· [Exploratory plan](../../experiments/buzz-ffi-plan.md)
· [Replay](../../experiments/README.md#norwegian-turns-between-minute-readings)

## What changed between readings?

At [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) row
14380, 255b had descended 103 m in the last minute. The next
minute ended 57 m deeper. Yet the plotted whale turned about 48 s
in and climbed 11.8 m before that minute ended. Its companion had
a buzz start at row 15384. The selected control at 14436 had zero
starts and did not turn. The control was already slowing more.
Adding the buzz moved the probability of picking the turn from
.40 to .50. In another match on 255b, the **unmarked** minute
14437 turned and the marked minute 14322 did not.

We kept [the original decisions and marks](buzz-level.md#what-if-we-only-knew-the-endpoints)
and applied [the continuous turn rule](../../experiments/buzz-turn-plan.md#freeze-the-direction-before-the-turn)
to chart vertices. Require sustained travel and no visible turn
at the decision, ≥10 m back from the next minute's extreme and
≥3 m in that direction during the final 15 s. A's mark is a start
in a measured minute ending 60 to <120 s before B's decision.
Zero permits ongoing clicking. The plots give neither a matched
train on B nor a verified arrival.

| Earlier four bins on A | Zero starts in cue bin | Start in cue bin |
| --- | ---: | ---: |
| No starts | 12 turns / 260 | 1 / 6 |
| At least one start | 9 / 89 | 9 / 144 |
| All | 21 / 349 | 10 / 150 |

These descriptive rows repeat whales, dives and activity. Only
12 of 14 net reversals met the full rule. **Nine of 22 endpoints
within 10 m** concealed a turn. A 20 m retreat left 17 turns.
Dropping the final motion gate gave 33.

## Does the mark beat prior slowing?

Require B to travel the same way before the cue as well. Match
[as before](../../experiments/buzz-slowing-plan.md#if-there-is-no-qualified-sample)
on B, direction, depth and slowing at both times with ≥5 minutes
between decisions. Of 396 eligible minutes, 23 turned. Only 5 of
42 matches had exactly one turn. The date counts in order below
are 1/8, 0/7, 3/21 and 1/6. Conditional Brier loss for slowing
alone versus adding the mark was .160 vs .250, undefined,
.293 vs .275 and .360 vs .250. Even choosing matches with hindsight
gives at most 2 + 0 + 4 + 1 = **7 informative pairs**, below the
required 10. Removing the pace tolerances gives 9, removing separation
gives 8 and removing both gives 11. The planned comparison is
**inconclusive**.

## Can the unmatched minutes help?

After seeing the matching shortfall, we [held out whole dates](../../experiments/buzz-ffi-plan.md#after-scoring-the-four-dates).
Use the [original fits](../../experiments/buzz-level-plan.md#contest-and-decision)
with the plotted turn as target. Add B's final 15 s fraction at
decision and signed last 15 s and 60 s changes at t−180. The
original model adds A's flag to both histories. The later check
adds just the flag to B's history, also estimating expected flag
probability from B alone. The last column replaces the new flag
with the fraction of the previous four bins with starts. Both later
comparisons followed inspection of earlier scores. Lower log loss
wins. Average recipients within dates, then dates equally.

| Held out | Turns / minutes | B | Both | Both + flag | B + flag | B + earlier fraction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 241 | 6/65 | .30161 | .30489 | .30514 | .30099 | .30726 |
| 244/245 | 8/86 | .28834 | .31605 | .31390 | .29060 | .28430 |
| 255 | 12/302 | .26072 | .35860 | .36496 | .24848 | .25005 |
| 259 | 5/46 | .44062 | .48418 | .47510 | .42201 | .42169 |
| 2019 | 31/499 | .32282 | .36593 | .36477 | .31552 | .31583 |
| With pre-cue travel | 23/396 | .33982 | .38137 | .38096 | .33546 | .33447 |
| 2017, trained on all 2019 | 14/137 | .50834 | .53043 | .53156 | .52497 | .50654 |

**The two-history update loses to B on every 2019 date.** Even
assigning each turn a flag and each non-turn a zero with hindsight
only gets to .33821. This minimizes loss row by row because the
fixed update increases log odds with the flag. No retiming of the
binary flag alone can beat B here with those fits and rows fixed.

**B plus the flag saved .00730**, positive after dropping each date
(.00354 to .01049). Errors at .5 went from 37 to 35, compared
with 59 to 67 for both histories. Yet 442/1,999 rotations within
recipient and UTC hour matched or beat B plus the flag. Their exact
mean loss was .31751. Using the entire hour's flag rate gave .31656,
a retrospective check using future data. Requiring pre-cue travel
and removing date 259 reversed the gain (.24857 to .25013).
On both earlier dates combined only 1/30 marked vs 13/107 other
minutes turned. Too few events to judge transfer. The advantage
does not pass the timing control.

## Coverage limits the comparison

Use the black pressure line and the magenta line showing depth during
clicking. Of 1,726 original decisions, 112 lacked a baseline plot
for 259a, 756 fell outside a single panel, 325 had gaps over 3 s
and 34 failed the renewed motion or depth checks. The dense sample
**depends on continued clicking**, including after prediction.
The black line alone admits zero five-minute windows at this cap.
Treat these as retrospective scores on selected records.

- Allowing 6.1 s gaps gave 35/820 and seven informative matches.
  Black alone gave 33/816. B plus flag saved .00379 on black alone,
  yet the earlier fraction again did as well (.23732 vs .23767).
  Moving the combined plots −3 or +3 s gave 31/493 and 30/493
  turns at the original cap, with three and four informative pairs.
- For 2017, 91 of 343 decisions fell outside, 108 failed coverage,
  seven failed motion or depth. The original exposure clocks passed
  without searching offsets. These are [previously seen dates](buzz-mean.md).
- A separate PDF reader agreed on every eligible row and turn at
  both tested resolutions. Subsecond rounding changed one retreat
  by .32 m and 18 final motion values by over .1 m (maximum .85 m).
  The check uses the same source times and verifies the score
  equations separately. Neither implementation recovers the
  original unplotted samples.

Seek new dates with pressure recorded independently of click activity
and the same feeding train traced from one wearer to the other.
Leave the [arrival question](../../experiments/buzz-slowing-plan.md)
open.
