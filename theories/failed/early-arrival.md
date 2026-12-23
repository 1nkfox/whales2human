# An early click warning reverses on the second May day

Local exploratory study · 23 December 2026 · @astandrik with OpenAI Codex · [Replay](../../experiments/early-arrival/README.md) · [First plan](../../experiments/early-arrival/plan.md) · [Forecast plan](../../experiments/early-arrival/forward-plan.md) · [Omissions](../../experiments/early-arrival/omission-plan.md)

**Retire the proposed warning as a reliable transfer.** On older Dominica recordings
we trained one rule to predict a new start by the tag-wearer role in the next 200 ms.
On 20 May 2018 adding the other role's unfinished opening improved the Brier score
by .000921. On 23 May it worsened the score by .000259. Averaging the dates hides
the reversal. Both signs survive every assignment of 16 candidate missing trains
to either role or neither, even when each added train can move by up to 20 ms.
This is a sensitivity result on two dates, conditional on the original labels.
There is no claim of a general response or an effect of hearing.

## Two different clocks

[The joining studies](../current/joining-summary.md) ask whether a wearer-labelled
start B1 falls near another labelled start A1. Matching on elapsed time within
pauses is useful retrospectively. A listener model also needs to say what it knows
*before* B1. One interval is available at A2, two at A3. We use A3 as the cutoff for
a two-interval rhythm feature. A single click can already carry other information.
A and B are annotation roles. We do not assume stable individual identity or
equate an unmarked interval with silence.

**1. A retrospective constraint.** Keep [the original matched waits](../current/wearer-join.md)
after the [earlier state](earlier-state.md) and [movement](click-edge.md) checks
on 13 dates in 2014–16. Separately use [the May sets](../current/may-wearer-join.md).
Each return has a set of alternatives, including itself, on the same tag at the
same elapsed wait. Fit the baseline on other dates. Older controls include earlier
calls, pressure, pitch, acceleration and a preceding vertical trend. The May
comparison has four acoustic history terms including retrospective end labels.
There is no May depth control. [Details and dates](../../experiments/early-arrival/plan.md).

For a proposed time t, C means at least one marked A1 in [t−1,t). G means that
one of those starts has A3 strictly before t, even allowing zero processing delay.
E is C without G. O denotes no start in that window. Allow any nonnegative
multipliers on G, even separate ones chosen after seeing the answers, with
positive total weight. For baseline masses g,e,o and new unnormalized G mass r,
the expected contribution from E is

    e / (e + o + r) ≤ e / (e + o).

Take the bound as zero if e+o is zero. Changing G cannot change the E to O odds.
Sum the bounds to obtain U. Let X be observed C minus baseline expected C, and
R = (observed E − U)/X for positive X. This is a scale for a **mismatch of
expected counts**. It need not lie between zero and one. A finite sample can
exceed its expectation. There is no identified fraction of causal responses.

| Recorded panel | Sets | Positions | C | Expected C | G | E | Upper expected E | R |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [S19A](../../SOURCES.md#s19a-retagged-deployment) | 860 | 98,058 | 229 | 145.511 | 62 | 167 | 110.902 | 67.19% |
| [S04](../../SOURCES.md#s04-may-recordings) | 248 | 12,817 | 53 | 30.009 | 14 | 39 | 22.319 | 72.55% |

The earlier endpoint convention (t−1,t] gives 233 and 53. It includes four
otherwise unavailable joins in the older panel. Uniform baselines give 71.68%
and 77.14%. Refitting without 2 March 2015 or sw140b gives 71.74% and 85.86%.
Screening duplicates with all 30 sheets gives 69.55%. Omitting two disputed
sheets gives 66.96%. Removing A trains whose first five clicks span less than
half a second gives 73.80% in S19A.
The half-excess criterion passes. With **A2** as the cutoff the ratios fall to
21.99% and 42.58%. The obstruction is weaker for a single interval.

If total expected C must also match observed C, the suprema for E fall to
107.207 and 21.607. These optimizers use a limiting weight. C alone is reachable
with unrestricted weights, while weights in [1,3] cannot even match C (upper
limits 199.190 and 42.445). [Independent linear programs](../../experiments/early-arrival/geometry.py)
check the numerical sections. [Joint timing stress](../../experiments/early-arrival/joint.py)
lets each occurrence move independently, holding sets and baselines fixed.
With ±20 ms on the first and third marks, R stays at least 50.44% and 66.39%.
The integer-millisecond half-margin first fails at 21 and 54 ms respectively in
this enlarged uncertainty set. These limits do not estimate measurement error.

**Attempts to refute direction.** Doubling the E to O odds at unchanged total
non-G probability saves .027446 and .028772 nats per winner. An eight-second
displacement gives −.019532 and −.014703. But on removing 2 March the mirrored
future cue scores **+.025661** against **+.018698** for the real past cue. A
direct past-versus-future comparison loses .022223 nats in S19A. Linked-date
sign diagnostics give tails .393 and .500. Moving A starts within two-second
cells retains 45.20 of 83.49 excess joins and 12.06 of 22.99. Shared bursts
can produce the same algebra without any response, as a [control](../../experiments/early-arrival/test_controls.py)
demonstrates. These results block a directional interpretation.

**2. An actual forecast clock.** Keep every eligible 200 ms tick after a previous
B start aged 1–8 s. Target a B start in [t,t+.2). At t, use A1 in [t−.8,t−.02);
G requires A3 before t−.02. The 20 ms recognition assumption and the use of
annotated roles are optimistic. The availability of a labelled first click at
that latency has not been demonstrated. Compare B history plus G with the same
design plus E. Logistic coefficients for both May days come solely from older
data. The older scores leave out linked dates together. Give positive numbers
for reduced loss.

| Test | Ticks | Starts | Brier gain | Log gain, nats |
|---|---:|---:|---:|---:|
| Older dates | 26,211 | 1,017 | +.000299 | +.001643 |
| With preceding movement | 26,211 | 1,017 | +.000220 | +.001232 |
| With movement, excluding 2 March in fitting and scoring | 18,286 | 678 | +.000109 | +.000514 |
| May 20 | 2,648 | 107 | +.000921 | +.004813 |
| May 23 | 2,108 | 69 | −.000259 | +.000032 |
| May pooled | 4,756 | 176 | +.000398 | +.002694 |

Eight of 13 older dates improved on Brier, nine with movement. Excluding all 54 ticks
within a 16 s look-back intersecting [#1927](https://github.com/DenisSergeevitch/whales2human/pull/1927)
and refitting gives +.000221. Four ticks use an implicated pressure sample. No
matched older position intersects such a window. The two May Brier signs also
hold for 0, 100 and 300 ms assumed lags on the original labels. A separate causal
impulse detector using past B labels and matching recent acoustic activity loses
.0000104 Brier overall, worsening both days. It finds 79.84% of ticks with E at
9.49% precision. [The earlier waveform attempt](audible-start.md) is relevant.

## Why the second date fails

On 20 May, 26 of 159 exposed ticks had a start (16.35%). Mean predictions moved
from 5.26% to 10.73%. On 23 May, 7 of 84 did (8.33%), while predictions went from
7.26% to 14.48%. On the latter day, the mean shift loses .000146 Brier and
variation around the mean loses .000269. Refit changes on other ticks save
.000156. The model overshoots and allocates larger changes poorly. Even a step
of .97224 fixed from older out-of-fold predictions loses .000243 on 23 May.

A different question is how much any repair **confined to E ticks** could save.
With the baseline p fixed elsewhere, the absolute ceiling is Σ_E(p−y)² divided
by all eligible ticks, attained by predicting the outcomes perfectly on E. It
is .003150 on 23 May and at most .003664 under the 16-find challenge below.
An increase-only correction has ceilings .002810 and .003211. This rules out
.005 for this restricted rule on that day. We borrowed the number from
[an earlier risk target](risk-availability.md) as a design reference. It is
not a threshold for a biological effect. The actual two refitted columns also
differ on non-E ticks, outside this particular bound.

## Which missing calls could matter?

[The detector audit by @yesetsissenov](../current/missing-codas.md) supplied a
defined candidate pool. We reproduced the 54 screened-in sequences on 19 launch
sheets with role labels, including the 32 accepted by that second AI judge.
Original recordings and manually assigned calls retain their original roles.

* **Matched test.** On adding all 32 as A, 79 of 12,817 positions change cells,
  including one winner. No E winner becomes G. Even all 54 candidates change only
  one winner. Allow any subset as A, with independent relative errors up to 20 ms
  for old and additional first and third clicks. The adjusted lower bound on R
  is still 63.88% (69.07% uniform), letting different copies of an observation
  disagree. B timings, comparison sets and history probabilities are fixed here.
* **Forecast.** Exclude sw140b 27 and sw143a 8 per the clock plan. In the 17
  remaining files there are 16 candidates including nine accepted. Assign each
  to A, B or neither. Rebuild B history, eligibility, E, G and outcomes. The
  fitted coefficients stay frozen. Allow each insertion to move as one train by
  −20, 0 or +20 ms. This gives 7¹⁶ joint configurations, represented by 2,885
  local evaluations. At a trial gain h, the minimum of summed gain minus h times
  tick count separates by clip. The zero gives the minimum mean gain. A second
  implementation grouped attainable sums by total count and used a fresh BFGS
  fit. The endpoints agree within 1.3×10⁻¹². Enumeration counts are not
  probabilities of the assignments.

| Gain in Brier | Three shifts, extrema | Any real shift within ±20 ms, outer bounds |
|---|---:|---:|
| 20 May | +.000662 to +.001024 | +.0006380 to +.0010417 |
| 23 May | −.000462 to −.000158 | −.0004876 to −.0001535 |
| Pooled | +.000173 to +.000497 | +.0001515 to +.0005094 |

The [continuous calculation](../../experiments/early-arrival/continuous.py)
uses the fact that possible B starts never change order within each assignment.
At a tick a start straddling t is either too recent for eligibility or still
to come. Bound count, age, click availability and outcome under each role reading,
allow either action at uncertain eligibility, and enclose both logits and their
difference. With σ the logistic function and fixed logit change d, σ(z+d)−σ(z)
has no interior extremum except z=−d/2 for d≠0. Multiply its range by the range
of 2y−p−q and intersect with direct squared-error bounds. Summing across ticks
conservatively drops shared timing constraints. This is a floating-point
evaluation of algebraic bounds, without directed rounding. Log loss on the
second date can change sign. The Brier statement is specific to that score.

**Could a smaller update help?** Replacing p by p+λ(q−p) saves
λ(L−λQ) in summed squared error, L=2Σ(y−p)(q−p), Q=Σ(q−p)². In the original
23 May table the hindsight optimum is .10725, saving .0000038. With three
accepted candidates on that day, the first two assigned to B and A respectively
and the third to A already give L<0. Two additions suffice, one does not.
This makes *every* positive step harmful for at least one plausible reading.
The counterexample survives requiring no overlapping B trains and requiring
added B calls to be within 6 dB below the faintest labelled B or louder.
The three candidates are 3.48–5.59 dB above that reference. These filters
challenge an attribution. They cannot prove it.

In corrected detector order in sw143a clip 2, the negative-slope readings are
`–BA`, `B–A` and `BAA`, where a dash omits a candidate. All 24 others have
positive slope. The coarse continuous envelope was inconclusive for `ABA`.
Splitting at all A thresholds and bisecting the B interval into at most eight
parts per A cell made its lower bound positive, checked at 125 intermediate
points. The finding is about the three accepted candidates only. If the third
is absent or belongs to B, or the first belongs to A, the slope is positive
regardless of the other two. No fixed pair of readings settles every case.
Start blind review with the **whole** clip. Keep these hints from reviewers.

### Beyond the detector

The candidate list cannot bound all missing sound. At fixed matched B and baseline
probabilities we find a sharp threshold for May. **Any four more A starts cannot
break the half-margin. Five can.** This uses arbitrary locations, not just detector
finds. A hidden start a can affect many rows in the same stream during (a,a+1].
Allow any O→E, O→G or E→G inside the union, overrelaxing physical timing.

For each set let s=e+o, w be its winner mass, u the covered nonwinner O mass.
At a trial fraction t in [0,1] the worst change sends a covered winner to G
and covered nonwinner O to E. At fixed winner state, each unit moved from O to E
costs 1/s−t, taking s after the possible winner move. Moving an unconfirmed
winner to G reduces s, increasing that price. To charge that interaction once,
bound u jointly with covering the winner inside that set. Give it unit bonus,
run the same interval recursion, then subtract one. This gives outcome-specific
upper charges for a second global weighted interval recursion with one shared
window budget. [Derivation and limits](../../experiments/early-arrival/omission-plan.md).

[Exact rational verification](../../experiments/early-arrival/certificate.py)
renormalizes the stored binary probabilities in every set, then rounds losses
up and margins down at scale 10¹². For four windows the initial margin is at least
5.185511495282, the loss at most 5.153094890662. Excess stays positive. With five
artificial trains in four clips, each starting .5 s before a selected E winner
with .15 and .15 s gaps, the margin is at most −.012776365702, R≈49.94%.
Each fits within recorded time and is at least 32.56 ms from an existing mark.
A fresh fit and second reader give both signs too. The insertions are a
mathematical counterexample. They have no acoustic evidence. The older panel
gives only a bracket of 8–14 additional trains. For erasing even a positive
residual the corresponding brackets are 12–17 (May) and 24–47 (older).
These calculations do not cover changing listed calls or re-estimating the
matched histories after insertion.

## Waveforms and next test

[The stereo check by @egbred](../current/stereo-caller-label.md) found 31
directionally separated pairs among 36 measurable out of 37 on sw061b. We matched
the overlapping raw samples of all 37 [S07](../../SOURCES.md#s07-wham-clips)
pairs without using their table offsets. B1 precedes A2 in 18 and A3 in 29.
With both passbands, competitor screens, full and first-click delay separation,
no nearby competing mark and over 20 ms clearance, **12** precede A2 (39–458 ms,
median 230) and **17** precede A3 (57–622 ms). The sets overlap. A second delay
estimator agrees in 12/12 at 4 µs and 11/12 at 8 µs. The two microphones share
one tag on one date, 2 March 2015. Under the [direct-path inequality](../../discoveries/paired-starts.md)
and correct source assignment, a later-arriving click cannot have triggered that
earlier B1. No minimum reaction time is needed. Multipath, errors in the marks,
prior signals and common causes remain open.

On S04, clipping at 33 of 53 B starts limits direct validation. The strict
three-peak test verified the early order in only 13 of 39. In the second view
b19, suffix timing of a15 rows 17 and 16 puts B1 about 306 ms before A2.
Only 30 of 9,902 jointly displaced templates do as well, but **1,237** do when
only B moves. The other pair fails. Do not infer a confirmed B1 assignment.

The [whole-train check](../../experiments/early-arrival/train-plan.md) masks
listed b19 clicks and withholds each tested mark when fitting the offset.
Among five eligible unlisted templates, three qualify for review. Row 8 is known
from #1647. Rows 9 and 16 are outside its four two-view cases and its eight
screened b19 finds. They recover 5/5 and conservatively 8/9 marks. The ninth is
sensitive to half-millisecond binning. Neither individual trimmed score is matched
by 9,902 shifts. The maximum across the five shifted templates matches or beats
row 9 on 76 shifts and row 16 on none. Preserving endpoints and permuting intervals
gives rank 1/24 and 1/40,320, respectively. Without endpoint scores the latter
is second. No eligible unlisted template survived the edge rule in the other
overlap. These are descriptive specificity checks on selected records.

**Contribution and credit.** [#1810](https://github.com/DenisSergeevitch/whales2human/pull/1810)
and [#1820](https://github.com/DenisSergeevitch/whales2human/pull/1820) supply the
older controls. [#1887](https://github.com/DenisSergeevitch/whales2human/pull/1887)
asks about the next rhythm. [#1895](https://github.com/DenisSergeevitch/whales2human/pull/1895)
motivates phase controls. [#1994](https://github.com/DenisSergeevitch/whales2human/pull/1994)
studies clustered deletions of planted answers. Here actual detector finds can change the
source, history, endpoint and denominator. We separate that finite challenge from
arbitrary hidden starts. Omission simulations, calibrated timing and latent
causality are different questions.

[Data, credits, plans and checks](../../experiments/early-arrival/README.md).
OpenAI Codex proposed the tests, wrote the implementations and ran them. OpenResearch
checked three mathematical subproblems on synthetic data. Lean checks abstract
identities. The field values are computed and the new findings await independent
review. Next use a separately localized encounter with synchronized clocks and
a decision stream that reports its detection delays. Record every false alarm.

### Related methods and limits of novelty

* [@Takexito's #737](https://github.com/DenisSergeevitch/whales2human/pull/737)
  already reports an early joining excess and explicitly withdrew the inference
  that short delays alone rule out responses. Here the decisive comparison is
  with the **arrival of the particular later click** and with the mass assigned
  to options lacking that prefix. [#917](pre-entry-cues.md) also studies
  information available before entry.
* [Kang et al. (2026)](https://arxiv.org/abs/2603.05938) allow excitation and
  inhibition in models of animal calls. We allow both in the audit without
  fitting a Hawkes process. The coarse-cell comparison is motivated by
  [conditional jitter](https://doi.org/10.1152/jn.00633.2011). It is a
  descriptive control, without a claim of within-cell exchangeability.
* [#1972](https://github.com/DenisSergeevitch/whales2human/pull/1972)
  contrasts fixed forecasts and updated histories for a different behavior.
  Here the matched constraint holds the baseline fixed, while a changed B
  assignment on the grid changes the history, score clock and outcome together.
  [#1986](https://github.com/DenisSergeevitch/whales2human/pull/1986)
  flags a current-start leak in a different analysis. The clock check here
  crops every history before its forecast and tests a simultaneous start.
* [#749](https://github.com/DenisSergeevitch/whales2human/pull/749) and
  [#1087](https://github.com/DenisSergeevitch/whales2human/pull/1087)
  precede the May paired-view analysis. These are the same recordings.
  The proposed additions are leads for blind annotation, not corrections
  to the archive. No part of this work identifies an independent recipient.
