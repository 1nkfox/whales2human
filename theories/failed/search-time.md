# Does one whale's quick return predict another's?

[T-127](https://github.com/DenisSergeevitch/whales2human/pull/127) · @ormeilu · 20 December 2026

**The pace adjustment failed on both test days.** A feeding buzz is a
rapid series of clicks during a possible pursuit. If one whale returned
to buzzing sooner than another had, we shortened the forecast for the
second whale's next wait. If it took longer, we lengthened the forecast.
This helped 61 times and hurt 81. Even choosing the strength of the
adjustment after seeing the answers could save at most 0.07% on either
day. We had required 2% on each.

One example shows why the comparison matters. On 1 July, whale b had
waited 471.4 seconds between buzzes and whale a just 2.8 seconds. At the
end of a's buzz 39, the forecast rose from 52.0 to 84.8 seconds. Its next
marked buzz began **1.4 seconds** later. At the end of buzz 40, using
the very same b mark (32) helped instead. The forecast rose from 37.5 to
64.3 seconds against an observed 307.5. Those two predictions share
a cue and almost all their context.

## What was known

This is an exploratory test of [shared timing](../current/shared-rhythm.md)
over whole buzzes. [F01](rapid-invitation.md) looked at individual
clicks. We used the same Norwegian deployments as
[#95](https://github.com/DenisSergeevitch/whales2human/pull/95) and
[#101](https://github.com/DenisSergeevitch/whales2human/pull/101).
[#123](https://github.com/DenisSergeevitch/whales2human/pull/123)
tested duration during a buzz. Our question concerns the next start.

We used [Isojunno and Miller's audited marks and motion summaries](../../SOURCES.md#s101b-buzz-tables).
A and B refer to separate tag wearers. The same animal can play either
part. We aligned tags by attachment time from
[Teloni et al.](../../SOURCES.md#s95t-norway-deployment-clocks) and
[Lam et al.](../../SOURCES.md#s101t-paired-tag-times). Each B end gets
one forecast. Choose the most recent other-tag buzz ending 30 to 600
seconds before B **started** this buzz. For each animal measure its gap
from the preceding end to its current start. Both gaps must be positive
and at most ten minutes. Keep the experiment-free intervals specified
in the [plan](../../experiments/search-time-plan.md) on the 2017 tags.
They can still contain lingering effects of earlier exposures.

At B's marked end, predict the wait to its next marked start, capping
the score at 600 seconds. A missing mark never counts as silence. This
is conditional on a later mark within the interval. The cap applies
even if that mark comes much later. A shorter time to the next mark
need not mean a faster search or successful capture.

- **History H** uses B's gap, buzz duration, depth, squared depth and
  vertical velocity. **Context C** adds A's duration, depth and velocity,
  the depth difference in absolute value and time since A ended at B's start.
- **Pace F** adds one tenth of the difference between A's and B's gaps
  to C. Use log(1 + seconds) for gaps, age and target, log seconds for
  duration. Clip final predictions to the target range. The fixed update
  tests a specific direction and strength.
- Fit H and C once by ridge regression on all three 2005 tags. Average
  squared log errors within each recipient and then equally across
  recipients. Lower is better. Both July 2017 groups were held out
  together, including all views through midnight. Both are now used.

## Where the prediction missed

| Deployment day | B ends scored | History H | Context C | Pace F | Helped / hurt / tied |
| --- | ---: | ---: | ---: | ---: | ---: |
| 18 Jul 2005, training | 251 | 1.06149 | 1.02044 | 1.08585 | 115 / 135 / 1 |
| 1 Jul 2017 | 58 | 2.64554 | 2.55307 | 2.75834 | 24 / 34 / 0 |
| 5 Jul 2017 | 84 | 2.02586 | 1.94858 | 1.96324 | 37 / 47 / 0 |

The test error rose by **8.04%** and **0.75%** relative to C. On 1 July
both recipients lost (32 and 26 cases). On 5 July a gained 0.01271
on 30 cases and b lost 0.04201 on 54. Keeping only the smaller date
leaves the larger loss. Two dates cannot establish a population effect.

| First exclusion or outcome | 199 (2005) | 182 (2017) | 186 (2017) |
| --- | ---: | ---: | ---: |
| All timed marks | 586 | 230 | 466 |
| B outside the specified periods | 0 | 81 | 170 |
| B history unavailable or gap out of range | 56 | 37 | 24 |
| No eligible other-tag end | 200 | 31 | 150 |
| A history unavailable or gap out of range | 79 | 21 | 37 |
| Next B mark outside period | 0 | 2 | 1 |
| Scored | 251 | 58 | 84 |
| Of those, capped | 22 | 9 | 4 |
| Distinct A marks used | 106 | 26 | 35 |

No further cases were lost to missing motion, overlapping next starts
or absent final follow-up after the other gates. The unit is a buzz
boundary. The table gives no individual click counts for this test.

## Could the rule have worked?

- **Alignment.** Rotate the gaps of distinct A marks in time order
  within each tag. All uses of one mark move together. Including zero,
  76/168 and 47/306 combinations equalled or beat F, above the 5% limit.
  This preserves order around a circle but can cross dives and experimental
  breaks. Moving A's clock by −10 and +10 seconds and reselecting gave
  gains of −0.18250 and −0.17236 on 1 July, +0.00296 and −0.02175 on
  5 July. The second loss is sensitive to alignment.
- **Dependence.** Deleting one UTC hour at a time left C minus F between
  −0.24054 and −0.15922 on 1 July and between −0.03096 and −0.000038 on
  5 July. Removing the most reused A mark (six uses) left −0.15922.
  Removing either tied leader (nine uses each) left −0.01729 or −0.02683.
- **Strength.** With hindsight the best weight between zero and one was
  zero on 1 July and 0.02214 on 5 July (loss 1.94730). Between clipping
  points the loss is quadratic. We checked each interval's minimum and
  both ends. This bound applies only to this update. Reversing the sign
  gave 2.43709 and 1.98652, helping only on 1 July. Adding just A's
  deviation from its training mean gave 2.62047 and 1.96539. Subtracting
  just B's deviation from that mean gave 2.68345 and 1.96575.
- **Order.** When B's previous buzz ended before A started, F improved
  on C by 0.07589 and 0.01467. Each subset had only eleven cases.
  B's gap still finished after A. In a follow-up check, removing
  sw17_182b_34 or sw17_186b_99 on its day reversed the gain. For example,
  the former moved the forecast for sw17_182a_41 from 195 to 169 seconds.
  The observed wait was six seconds. That large miss helped the comparison.
- **Shared conditions.** C beat H on both dates. In a post hoc check
  rotating A's duration, depth and velocity together while keeping age
  fixed, 123/168 and 19/306 decoys matched or beat C. The comparison
  cannot isolate the effect of knowing when A last buzzed.

## What the tags cannot tell us

Separate tags avoid assigning animals by synchrony. We rely on the
authors' audits. We could not check direct paths, echoes, competing
clicks, ranges or clock drift. The 30-second buffer gives time for
propagation without demonstrating reception. Times rounded to
milliseconds for joins do not imply millisecond accuracy. Shared prey
or dive stage could set both rhythms. B could already be pursuing prey
when A buzzed.

The [source methods](https://doi.org/10.3389/fevo.2018.00200) sometimes
use the subsequent regular clicks to mark an end. Motion filtering
may also use later samples. This is a retrospective boundary test.
As a **post hoc** check, move prediction to B's marked onset, use
its previous buzz's movement and duration, and predict onset to onset
on the same rows. Error again rose, 1.56111 to 1.72984 and 1.32358 to
1.34876. Eligibility still depends on later coverage.

The primary analysis retains unclassified marks. Restricting the
scores afterward to classified marks throughout each five-mark sequence
left 57 and 78 cases. Error rose from 2.55324 to 2.75033 and 1.88156 to
1.90845. Only 24 and four cases passed both current marks' finer
acoustic filters. This cannot settle source ambiguity.

**Next test.** On new paired deployments, timestamp A's arrivals at B
and mark B's starts blind to later clicks. Record continuous movement,
range and prey conditions. Test whether a change in A's pace improves
B's onset forecast within comparable dive phases before either changes
course.

[Replay and all misses](../../experiments/README.md#time-to-the-next-buzz)
· [Decisions and timing](../../experiments/search-time-checks.md)
· [Log](../../LOG.md#contributions)
