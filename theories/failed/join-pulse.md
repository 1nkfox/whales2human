# A second voice joined more often than expected, but the forecast depended on the date

[T-1000 · PR #1000](https://github.com/DenisSergeevitch/whales2human/pull/1000)
· @Waland2 with OpenAI Codex · [T02](../current/shared-rhythm.md)
· [Plan before scoring](../../experiments/join-pulse-plan.md)
· [Decisions and changes](../../experiments/join-pulse-checks.md)
· [Reproduce](../../experiments/README.md#one-second-joins)

**Retire the rule that doubles the predicted rate of a return for one
second after the tagged whale starts a coda.** On seven development
dates it gained **0.0022** nats per return against a required **0.005**.
Matching recent activity turned that into a loss of **0.0069**.

There is a timing pattern worth explaining. On seven other dates,
**46 of 301** marked returns followed a tagged whale's start within a
second, against **26.93 expected** at the same point in the returning
voice's own pause. The gain was **0.0394**. Even allowing every first
mark within 15 ms of a tagged whale's click to move to the second mark
left at least **17.67 excess joins**. But checking both calls for a
consistent, distinct voice left only **12** informative comparisons.
We cannot establish that the same animal returned or heard a cue.

## What was forecast

A coda is a short series of clicks. Call the tagged whale A. B is a
different voice label in that recording. Following
[@Takexito's #548](https://github.com/DenisSergeevitch/whales2human/pull/548),
ask whether B is more likely to start again just after A starts.
We use a fixed forecast and narrower local comparisons. This is a
new sensitivity test on those recordings, not a replay of #548's
fitted model. [#737](https://github.com/DenisSergeevitch/whales2human/pull/737)
tested the opposite direction.

Take an observed pause of length *d* from B's last click to its next
start. Compare every pause of that same role in the same recording
block that reached *d*, including this one. At that elapsed time
the baseline gives each an equal chance of being the one that ended.
The candidate gives twice the weight to each where A began in the
preceding second, strictly after B finished and before the prediction
instant. No future click enters that cue. Selection and checking the
recorded labels are retrospective. This is conditional on an annotated
return, with no estimate of the chance of silence.

If *k* pauses qualify and *h* have the cue, the baseline chance is
1/*k*. The candidate gives the returning pause either 2/(*k* + *h*)
if cued or 1/(*k* + *h*) otherwise. The gain is the natural log of
candidate probability divided by baseline probability. Positive is
better. Expected joins sum *h/k*. A cue shared by all or none gives
zero gain. Count each return once. Weight dates equally for the score.

- **Miss.** On 24 April 2014, [S19A](../../SOURCES.md#s19a-retagged-deployment)
  lines 3404→3406, A started 1.7265 s before B returned. Six of 12
  pauses had a more recent start. Weighting them cut the chance assigned
  to the actual return from 1/12 to 1/18.
- **Hit with a timing problem.** On 12 April 2016, lines 3188→3190,
  only this pause among 16 had the cue. Probability rose from 1/16 to
  2/17. A began just **10.8 ms** earlier at the recorder. Even a correct
  prediction gives no evidence that B had time to react.

## Counts and changes of start time

[Assayag, Gero, Paradise and Diamant, S19A](../../SOURCES.md#s19a-retagged-deployment),
Dominica Sperm Whale Project. One scoring tag per date. The last
seven dates include [six already scored dates](../../experiments/README.md#which-recordings-count)
and 103a. All recordings have been studied. We held the later panel
apart for this reanalysis. It offers no independent confirmation.

| Date | Tag | Returns | Joins | Expected | Helped / hurt | Gain | Range at 15 ms |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 106a | 43 | 12 | 8.59 | 10 / 8 | +.0362 | +.0362 |
| 2014-04-24 | 114b | 19 | 5 | 5.97 | 4 / 8 | −.0711 | −.0711 |
| 2014-04-29 | 119b | 19 | 0 | 0 | 0 / 0 | 0 | 0 to 0 |
| 2015-03-02 | 061b | 773 | 110 | 82.92 | 101 / 453 | +.0049 | +.0024 to +.0064 |
| 2015-03-19 | 078a | 80 | 11 | 10.12 | 9 / 25 | −.0100 | −.0100 to −.0093 |
| 2015-03-26 | 085a | 196 | 62 | 41.79 | 53 / 39 | +.0487 | +.0483 to +.0502 |
| 2015-03-31 | 090b | 110 | 3 | 1.55 | 3 / 4 | +.0065 | +.0065 |
| **Development** | | **1,240** | **203** | **150.93** | **180 / 537** | **+.0022** | **+.0018 to +.0027** |
| 2015-04-01 | 091b | 31 | 3 | 1.27 | 2 / 0 | +.0366 | +.0258 to +.0366 |
| 2015-04-07 | 097a | 24 | 4 | 4.40 | 0 / 1 | −.0140 | −.0140 |
| 2015-04-10 | 100b | 105 | 14 | 8.18 | 13 / 16 | +.0265 | +.0219 to +.0319 |
| 2016-04-12 | 103a | 71 | 13 | 7.15 | 12 / 11 | +.0431 | +.0396 to +.0431 |
| 2016-04-24 | 115b | 34 | 2 | .78 | 2 / 2 | +.0198 | +.0198 |
| 2016-05-12 | 133a | 17 | 7 | 3.22 | 6 / 2 | +.1341 | +.1341 to +.1753 |
| 2016-05-13 | 134a | 19 | 3 | 1.93 | 2 / 2 | +.0295 | +.0213 to +.0295 |
| **Later** | | **301** | **46** | **26.93** | **37 / 34** | **+.0394** | **+.0355 to +.0460** |

## How fragile is the prediction?

Both panels cleared the support floor of 40 changed predictions
on at least five dates. Pooling returns gives +.0108 on development,
but 2 March alone supplies 773 of 1,240. Under the planned equal-date
score, conditional log loss fell from 1.4978 to 1.4957 on development
and from 1.3780 to 1.3387 later.

| Check | Development | Later |
| --- | ---: | ---: |
| 95% range from resampling dates | −.0254 to +.0263 | +.0129 to +.0749 |
| Omit each date in turn | −.0056 to +.0144 | +.0236 to +.0483 |
| Omit largest by count (061b, 100b) | +.0017 | +.0415 |
| Circular shifts doing at least as well | 56 / 999 | 0 / 999 |
| Require 0.2–1 s lead | +.0004 | +.0207 |
| Look **ahead** one second for A instead | −.0109 | −.0275 |
| Also match recent activity | −.0069 | +.0298 |

Removing 16 April 2014 or 26 March 2015 reversed the development
gain. The large later score on 12 May 2016 rests on just eight
changed forecasts. Removing that date still left +.0236. The ranges
describe seven dates each, with possible repeat animals. Shifting
the wearer's train within each block preserves its cyclic spacing
but can break common activity changes. It is a diagnostic, not a
randomized experiment. The activity comparison also matches whether
A and B each started in the ten seconds before B's prior call.

**Could an extra pulse create the excess?** A click can contain
several pulses. For every B opening within ±15 ms of any A click,
allow the first or second marked click to be B's start. There were
28 eligible changes on development and 16 later. We tried every
combination within each independent calculation (one block and
local B) and rebuilt the sets of pauses still open at each return.
Adding minima is exact because no group shares a score term with
another. Histories, cohort and call ends stay fixed. A disputed
**whole call**, a missing earlier click, or a longer echo can fall
outside this test.

- At 15 ms, development joins range from 201 to 207 and excess
  over expected from 49.26 to 54.29. Later the ranges are 46–50
  and 17.67–21.08. The extrema for each quantity can differ.
- Widening to ±30 ms (66 and 24 opportunities) leaves development
  gain between +.00003 and +.00359, below .005 even at best.
  Later it is +.03223 to +.04766. These are bounds on changing
  annotations, separate from sampling uncertainty.
- **After development**, we tried a lighter adjustment. The
  [fitted 1.483 multiplier](../../experiments/join-pulse-checks.md#freeze-before-the-later-panel)
  gave +.00544 in sample and +.02475 later. Even choosing a common
  multiplier ≥1 and the timing assignments with hindsight on development
  yields at most +.005746 at 15 ms. This describes how close the
  threshold was. It does not replace the failed prediction.

## Two apparent starts under the microscope

[@egbred's #914](https://github.com/DenisSergeevitch/whales2human/pull/914)
flagged these examples. We followed the
[#748](https://github.com/DenisSergeevitch/whales2human/pull/748)
ordering of [Paradise et al.'s WhAM clips, S07](../../SOURCES.md#s07-wham-clips).
Both pairs are from 2 March 2015 by this inferred join. Each pair of
crops shares identical stereo samples (234,431 and 133,577 frames).
This checks alignment, without providing a second recording or a
verified deployment label.

Compare the first marked B pulse to the same delay after other A
clicks, and to later B clicks. A sensor delay measures the difference
in arrival between the tag's two microphones. It is not the time a
sound took to reach a listener.

| S19A lines | Delay after A click | Best stereo correlation with A / B | Sensor delay in µs, first mark / A / B | Detected added B |
| --- | ---: | ---: | ---: | ---: |
| 42→43 | 3.100 ms after click 1 | .946 / .606 | −6.63 / −6.46 / +14.33 | 46 / 48 |
| 140→141 | 9.425 ms after click 4 | .990 / .673 | +1.56 / +1.72 / −5.11 | 0 / 10 |

The dominant pulse on line 43 looks like **A**. On line 141 we
**abstain**. The same method confidently picked A even when we added
a real later B click to every held-out example. The template comparison
recognized all 16 and five A controls, but a louder signal can hide B.
The mixtures reuse the same few clicks.

A [post hoc check](../../experiments/join-pulse-checks.md#after-the-later-scores-and-the-two-template-tests)
used the channel relationship on A to predict the second microphone.
Line 43 left more unexplained signal than any held-out A example
(245 vs 80–175 in sample units). That could include B or simply a
change in A. Line 141 was inside the A range (50 vs 39–86), even
though all 30 full-strength mixtures exceeded it. Neither test
excludes a fainter simultaneous start.

**Moving both marks still gives two joins.** The next B marks fell
318 and 434 ms after A began. Line 43 then has one cued pause
among three instead of four. Moving both changes the overall
development gain from +.002175 to +.002142.

## What survives a check on the voices?

The [pulse spacing check](../current/alternating-voices.md) looks at
spacing **within** each click. These post hoc comparisons use later
measurements to challenge the role labels. They cannot be used to
issue the original forecast.

| Rebuild comparisons after screening | Development returns / changed / gain | Later returns / changed / gain |
| --- | ---: | ---: |
| B pulse spacing differs from A by >0.10 ms | 783 / 404 / −.0005 | 148 / 34 / +.0394 |
| Also require the previous B to differ from A and match B within 0.05 ms | 329 / 100 / −.0169 | 75 / 12 / +.0479 |
| Separately, flag any positive gap under 15 ms between clicks | 1,177 / 681 / −.0049 | 292 / 65 / +.0422 |

The pulse checks lack enough A measurements on 119b and 115b.
The stricter comparison has informative forecasts on six development
dates but just four later dates. Similar pulse spacing cannot identify
a whale. Different paths can alter it too. The last check was prompted
by line 2838 on 097a, with two marks just 4.7 µs apart. That date's
only changed forecast disappears.

## Coverage and next test

The 3,933 S19A rows include 892 alternate views used only for screening.
The selected 99 and 50 recording labels contain 2,423 and 618 codas
(13,938 and 3,309 declared clicks). One 54-click row lacks enough
interval columns. Split recordings after a start gap over 30 seconds.
Of 1,575 and 392 non-wearer calls, exclude in order 149/53 first
within voice and block, 16/2 with incomplete previous or returning
call, 0/0 own overlaps, 26/2 whose second mark is too late, and
144/34 intersecting unsafe rows. No unmarked terminal pause is scored.
The [plan](../../experiments/join-pulse-plan.md) details duplicate
screens. Even a clear first arrival on A's tag does not establish a
direct path to B. A shared rhythm or the way calls were selected
could produce a cue without a response.

Codex separately rebuilt the source rows with exact fractions, SQL
window functions and a matrix of elapsed times. All 1,541 case
identifiers, risk counts, scores and both panels' extrema agreed
to printed precision. A second waveform read using a single merged
stream per pair, explicit time shifts and upsampled delay estimates
recovered both correlation rankings and 46/48 versus 0/10.

**Next test.** On new, continuously recorded pairs, assign each
animal from its own tag and time A's first arrival at B. Have an
independent annotator mark B's starts without the forecast. Compare
the same pauses where B's earlier rhythm and the new cue disagree,
including movement histories and shared activity.
