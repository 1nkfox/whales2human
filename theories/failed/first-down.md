# T-577 · Which whale dives first after a shared pause?

21 December 2026 · @weals-theater with OpenAI Codex ·
[#577](https://github.com/DenisSergeevitch/whales2human/pull/577) ·
[Plan](../../experiments/first-down-plan.md) ·
[Replay](../../experiments/README.md#first-to-30-m)

**Adding the feeding history never changed the predicted leader
in 17 resolved Norwegian pauses.** On the pair with independent
evidence of proximity, 241b reached 30 m first in all four
determined cases. Movement alone picked 241b each time. The small
improvement in probability error disappears on deleting one case.
Retire the fixed adjustment.

## One decision per pause

The forecasts in [#553](https://github.com/DenisSergeevitch/whales2human/pull/553)
could overlap. Here we require two complete returns. On each
wearer start shallow (≤10 m), exceed 10 m, reach at least 100 m
and return to ≤10 m. Reset at invalid depths. At the later return
require the other wearer still shallow at its latest observation
less than a minute old. In time then tag order consume each return
once, before looking ahead. An earlier sample can miss a departure.

For each animal take minutes already shallow divided by five,
subtract preceding dive minutes divided by 40 and add current
depth in metres divided by ten. Apply the logistic function to
A's score minus B's for the probability A goes first. The
hypothesis is that busier hunters need more recovery, so subtract
.10 from each animal's score per minute with a buzz start among
its last 15 dive minutes ending at least 60 s before its return.
Require at least one eligible minute per dive and observed labels
throughout the window. No fitted weights. A minute with no start
can contain an ongoing buzz.

Find both first samples ≥30 m within 15 minutes of the decision.
As in [#554](https://github.com/DenisSergeevitch/whales2human/pull/554),
compare (previous time, hit time] intervals. Require both previous
readings at or after the decision. Overlap leaves the order unknown.
Use mean squared probability error (Brier, lower is better).
A half chance scores .25. Rotate the cue difference across scored
decisions within deployment by all nonzero shifts, retaining the
original for a singleton. Also reverse its sign.

| Group | Decisions | Ordered | Movement | Feeding | Reverse | Rotated |
|---|---:|---:|---:|---:|---:|---:|
| 199 | 12 | 9 | .149254 | .155908 | .149218 | .149554 |
| 182 | 2 | 1 | .321317 | .267542 | .378407 | .267542 |
| 186 | 2 | 0 | — | — | — | — |
| 241, primary | 6 | 4 | .098240 | .096466 | .101732 | .100121 |
| 244/245 and 255 | 0 | 0 | — | — | — | — |
| 259 | 3 | 3 | .157040 | .167511 | .153390 | .170705 |
| Gulf, visible symbols | 4 | 3 | .210173 | .193706 | .229954 | .210512 |

In Norway 11 potential pairings reused an ascent on 199. Of 25
remaining, five lacked both required hits within coverage, one
crossing could already be underway and two had overlapping brackets.
The mean gain across the three other scorable Norwegian groups
was +.012217. Without the singleton on 182 both remaining groups
lost. Within-dyad rotations on 199 score .150798.

## A 25-second difference with no clear winner

On 241a and 241b the older reading was 35 s old on every resolved
pair. None survives the 30 s age check. At R rows 28460 and 29791,
six versus five marked minutes pushed A's probability from .416
to .391. B first reached the threshold at +265 s and A at +720 s.
Only removing this case reverses the gain, from +.001774 to
−.004107. Across four deletions the range is −.004107 to +.008750.
At a 5 m shallow limit the gain is −.002934 and at 20 m +.001825.

The [follow-up](../../experiments/first-down-order.md) keeps
241a row 28766 and 241b row 30117 unresolved. These are the
overlapping forecasts in #553. A first reached a sampled 30 m
at +695 s, B at +720 s. The brackets (635,695] and (660,720]
overlap for 35 s. A's forecast rose from .887 to .921. Counting
this as a fifth order either way bounds the gain between −.011029
and +.002744. The first sampled hit alone could conceal a loss.

## Other dates

Use [S148M](../../SOURCES.md#s148m-norwegian-minute-records) on
18 July 2005 and 1 and 5 July 2017 with the baseline and
[Lam et al. cutoffs](../../SOURCES.md#s101t-paired-tag-times)
of #553. Use [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)
baseline masks including any retained post-exposure periods.
Field assignments follow [S95T](../../SOURCES.md#s95t-norway-deployment-clocks)
and [S164F](../../SOURCES.md#s164f-double-deployments).
Keep deployments intact across midnight. Exclude same-animal
pairs. [#401](https://github.com/DenisSergeevitch/whales2human/pull/401)
motivated 241. Hearing and a shared prey patch were unobserved.

On 11 September 2002 the [Gulf trio](../../SOURCES.md#s174g-gulf-trio)
provides one more encounter. Read the three depth panels and
candidate triangles as in [#174](gulf-ascent.md). No explicit
symbol key, about three columns per minute, all phases including
disturbance. Four potential pairings reused a return, one of the
four remaining lacks follow-up. The three orders give the same
predicted leader with and without marks. Omitting local minute 799
reverses the gain to −.002490. This checks a graphical proxy only.

The [Azores inventory](../../SOURCES.md#s577a-azores-coverage) spans
15 calendar dates on 12 animals. No two of 66 deployment pairs
overlap. Even padding each coverage interval by a segment plus
one minute at both ends gives zero overlaps at each resolution.
The shortest gap between deployments is 22 h 29 min.

## What does minute sampling hide?

On five additional, previously studied Dominica dates the [S06](../../SOURCES.md#s06-depth-and-posture) pressure files support a movement check. [S19A](../../SOURCES.md#s19a-retagged-deployment) provides social codas for retrospective clock alignment following [#244](https://github.com/DenisSergeevitch/whales2human/pull/244). The matched files lack feeding annotations. We did not substitute codas for feeding marks. Different wearers and nearby detections do not establish hearing or proximity.

| Date | A/B | Shared | Ordered | A first | Brier |
| --- | --- | ---: | ---: | ---: | ---: |
| 2014-04-29 | 119a/b | 3 | 3 | 1 | .368646 |
| 2015-03-19 | 078a/c | 7 | 7 | 6 | .232844 |
| 2015-03-31 | 090a/b | 6 | 3 | 0 | .145669 |
| 2015-04-01 | 091a/b | 5 | 4 | 2 | .200469 |
| 2016-05-12 | 133a/b | 3 | 0 | — | — |

Of 25 candidate pauses, two share the same 133b return (sample 209820). We kept the first. On four of 24 neither tag reached 30 m in time. On three only 133a did. All decisions passed the 30 s age check. Across the four dates with determined orders, equal-day loss was **.236907 versus .25**. Deleting one date gives .192994–.267319. Changing the b-minus-a alignment by −1 or +1 s gives .236178 and .239993. Changing the shallow cutoff to 5 or 20 m gives .164626 and .444920. The sign depends on the cutoff and date.

Now read only once a minute on A's grid, using B's latest sample with its actual timestamp. The same 24 dive pairs returned, matched by the last native ≥100 m sample on each side. Three of 17 known orders became ambiguous and one crossing bracket started too early. All 13 remaining orders agreed. The apparent advantage of minute sampling is misleading. In a follow-up on those same 13, equal-day error was .249860 at the original decision and .103700 on the grid. The grid decisions came 0.062–53.462 s later across the 24 pairs. Later measurements enter the forecast. This comparison mixes sampling rate, decision time and the observed dive boundaries.

On 1 April 2015 the sign of **one of the 17** orders changes under
the −1 s clock check. For 091a/b, return samples 141498 and 124069,
the first 30 m readings are at 15050.600 and 15050.202 seconds
on A's axis. Subtract one second from the b-minus-a offset and
B's time becomes 15051.202. The minute comparison abstained.
There is no estimate here of an actual clock error.

Codex designed and ran the test. Separate implementations reproduced
all 87 Norwegian and Gulf decisions across three cutoffs and 284
Dominica rows across grids, shifts and cutoffs. These are repeated
dives on previously studied dates. A decisive test needs several
close pairs with synchronized pressure, assigned feeding onsets
and different leaders under comparable conditions.
