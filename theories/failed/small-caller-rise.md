# T-small · A small caller's coda and the wearer rising

22 December 2026 · @aklto with Claude Code (Opus 5.5) · PR pending · track [T01](../current/dive-intention.md) (listener stage) · **exploratory**
· [Frozen plan](../../experiments/small-caller-rise-plan.md)
· [Replay](../../experiments/README.md#small-caller-and-the-wearer-rising)

**Not supported.** We asked whether a tag wearer that hears a coda from a much
smaller whale moves differently over the next 30 s than after a coda from an
adult-sized whale. Caller size came from the coda's inter-pulse interval (IPI)
in the S19A table. A caller counted as small when its IPI was at least 0.6 ms
below the wearer's own. We predicted that the wearer would rise. The forecast
already used the wearer's depth, its vertical speed over the last 5 s and 30 s,
its pitch, its own calling and the bout's activity. Adding the caller's size
class did not help. The equal-date gain in mean squared error was
**−0.177 m²** (−0.64% of the baseline). It was positive on **1 of 4** scored
dates. The rotation p was **0.569** (999 draws). The fitted effect was
**−0.03 m** of extra rise. A uniform planted rise of 2 m on the same anchors
would have passed the rule, and 1 m would not (post hoc). The placebo gate
adds nothing to that check.

What was tested is a pooled effect that carries over between dates. The test
rests mainly on one tag: 061b on 2015-03-02 holds 34 of the 64 small-caller
anchors, probably from one bout and a few callers. Three other dates add 5,
11 and 7 anchors. Read the result as "no transferable rise detected on
essentially one informative tag." It does not show that small callers have no
effect. Post hoc checks of the within-date contrasts and of a calf-range cue
(IPI ≤2.0 ms) point the same way (see below).

Both arms of the comparison contain a heard coda, so "a call happened" is held
fixed. This avoids the 80% cue prevalence that limited
[T-1174](heard-coda-surfacing.md).

## Counts

The unit is an **anchor**: the end of a heard (`Focal` 0) coda that falls at
least 30 s after the previous anchor on the same tag. The 30 s outcome windows
on one tag therefore never overlap. Tags on one date may hear the same coda, so
we keep each date's tags together when scoring by date.

- There are 23 tags with S06 prh files. We excluded four: 078b (9 wearer
  codas), 115b (7), 114a (1 wearer coda, no heard codas) and 133b (no `Focal`
  labels). The remaining 19 tags on 13 dates give **347 eligible anchors**,
  and **64** of them have a small-caller coda in the previous 10 s (S=1).
- The S=1 anchors are concentrated. Tag 061b on 2015-03-02 holds **34 of 64**.
  The others are 085a (11), 103a (7), 078a (5), 091a (2), 119b (2), 106a (1),
  090a (1) and 134a (1).
- **Four dates were scored**, each with at least 3 anchors in both arms.

| Date | Anchors | S=1 | Mean 30 s change after S=1 / S=0 (m, + deeper) | Gain (m²) |
| --- | ---: | ---: | --- | ---: |
| 2015-03-02 | 114 | 34 | +1.03 / +1.13 | −0.6893 |
| 2015-03-19 | 22 | 5 | −2.73 / +4.48 | −0.0134 |
| 2015-03-26 | 43 | 11 | −1.46 / +1.26 | −0.0052 |
| 2016-04-12 | 17 | 7 | **+23.69** / +3.26 | +0.0007 |
| **Equal date weight** | | | | **−0.1768** |

Gain is the baseline MSE minus the MSE with the cue, so a positive value
favours the cue. Each date is predicted from models fitted on the other 12
dates. The raw means for 2015-03-19 and 2015-03-26 lean toward rising, but the
baseline already predicts that difference from the wearer's own state.

**Counterexample.** On 2016-04-12 (tag 103a), the wearer went **deeper** after
small-caller codas, by +23.7 m on average against +3.3 m after adult-sized
ones. This is the opposite of the prediction. This date gives the only positive
gain, and it is tiny (+0.0007 m²). Across all anchors, the fitted cue
coefficient is a negligible −0.03 m.

## Checks

| Check | Result |
| --- | --- |
| Rotation: S labels shifted circularly along each tag's time-ordered anchors (999 draws, seed 20261222) | null mean −0.1946, 95th percentile +0.3470, **p = 0.569** |
| Pre-trend placebo: outcome depth(t) − depth(t−30), features at t−30 | G_pre −0.2574 on the same four dates. The cue does not "predict" the past either |
| Delete each scored date and refit | −0.7689 to −0.2796, 0/3 every time |
| Small threshold 0.4 / 0.8 ms | −0.6542 (1/5, 98 S=1) / −0.2099 (2/4, 58 S=1) |
| One tag per date (most anchors) | −0.0687 (2/4) |
| Drop heard codas within 2 s of a wearer coda | −0.8477 (1/3, 261 anchors, 42 S=1) |
| Anchors at depth(t) ≥ 10 m | −0.1504 (1/3, 276 anchors) |
| Separate recount (pandas, `numpy.linalg.lstsq`, own prh reader; same agent, separate code) | 347 / 64 anchors, the same four date gains to four decimals, G −0.1768, 1/4, β −0.029, G_pre −0.2574, rotation p 0.595 (199 draws), NOT SUPPORTED |

### How large an effect could the design see? (post hoc)

We wrote [small_caller_rise_power.py](../../experiments/small_caller_rise_power.py)
after the result. It imports the scorer unchanged. It subtracts a planted rise
δ from the outcome on the real S=1 anchors and reruns the frozen rule, with a
199-draw rotation.

| Planted rise | G (m²) | Dates positive | Rotation p | Frozen rule |
| ---: | ---: | ---: | ---: | --- |
| 0 m | −0.1768 | 1/4 | 0.615 | not passed |
| 1 m | +0.2983 | 4/4 | 0.105 | not passed |
| 2 m | +1.2274 | 4/4 | 0.005 | passed |
| 3 m | +2.6107 | 4/4 | 0.005 | passed |

So on these anchors the design would detect an extra rise of about 2 m in
30 s. It would probably miss an extra rise of 1 m. The plant shifts every S=1
anchor by the same amount, which is easier to detect than a variable response.

### Checks added after an independent review (post hoc)

A reviewer raised five problems. The cue might mostly be ordinary adult
variation in IPI. The pooled leave-one-date-out gain cannot see effects that
differ from date to date. The near-surface floor could favour the null. Anchor
attrition was not reported. And the power check's placebo gate is passed
trivially. We wrote
[small_caller_rise_review.py](../../experiments/small_caller_rise_review.py)
after all of the results above. It imports the scorer unchanged. The earlier
output and the verdict are unchanged.

| Check | Result |
| --- | --- |
| R1 · Calf-range cue: a heard coda IPI of 0.8–2.0 ms, absolute | 42 S=1 anchors, 3 scored dates. Gain **−0.6268** (2/3 positive: +0.0326, +0.0102; 2015-03-02 −1.9233). Coefficient **+0.28 m**, meaning deeper, the wrong direction |
| R2 · Within-date contrast: mean baseline residual for S=1 minus S=0, baseline fitted on the other dates | 2015-03-02 −0.34 m, 2015-03-19 +0.40 m, 2015-03-26 +0.57 m, 2016-04-12 −2.28 m. Within-date permutation p is 0.56–0.78 on every date. The anchors within a date are not independent, so this is only a guide |
| R3 · Depth floor 0.5 m instead of 2 m | 364 anchors, 67 S=1, gain −0.1604 (1/4), coefficient +0.05 m |
| R4 · Attrition | 2,310 heard codas on the 19 tags. 386 candidate anchors after the 30 s rule. 347 eligible. 39 dropped for depth outside 2–300 m, missing depth or pitch, or the end of the prh |
| R5 · Small-coda IPIs on 061b (signature 3.09 ms) | 170 codas, spread from 1.10 to 2.50 ms. 121 fall in the bins up to 2.00 ms (0.05 ms bins). So this is not one cluster just under the adult range |

R2 answers the concern about effects that differ between dates. Once the
wearer's own state is accounted for, the raw +20 m difference on 2016-04-12
shrinks to −2.3 m, which is not distinguishable from label shuffles. No date
shows a contrast that the pooled test could have missed. In the power check
(above), the placebo gate passes automatically because G_pre is negative and
was hard-coded at its observed value. Planting a rise does not change the
pre-trend outcome, but the gate still adds nothing there.

## What this cannot show

- **Reused recordings.** This owner and others have already used every date
  ([T-1174](heard-coda-surfacing.md), #876, #877 and the
  [recordings that count](../../experiments/README.md#which-recordings-count)).
  The 0.6 ms threshold and the 30 s horizon were chosen after a census of the
  cue alone, without looking at any movement. This is an exploratory negative
  result and cannot be confirmed here.
- **Caller size is inferred, not known.** IPI on another whale's coda can be
  misread when the caller is far away or overlaps another
  ([#748](https://github.com/DenisSergeevitch/whales2human/pull/748) estimates
  about 22% wrong on one S19A tag). A misread adult IPI would dilute the
  contrast. We did not check the IPIs against audio. The small codas need not
  come from calves. A juvenile or an echo could also produce a short IPI.
- **One dominant date.** 2015-03-02 holds 34 of 64 S=1 anchors and the
  largest negative gain. Deleting it leaves 0/3 positive dates, so it does not
  hide a positive result.
- **Shared situation.** Even a positive result could not have separated a
  response to the call from the wearer and the small whale simply being in
  the same place. The pre-trend placebo checks only whether the movement had
  already begun.
- **Coverage.** Only annotated heard codas define anchors. Time without
  annotation is not treated as silence.
- **Recount scope.** The same agent wrote the recount, in separate code. It
  reproduces the anchors, the primary gain, the date signs, the coefficient,
  the pre-trend placebo and the verdict. Its rotation p (0.595, 199 draws,
  another seed) is not the scorer's 0.569. It only falls on the same side of
  both thresholds. The recount reimplements the same prh handling: the
  release cuts, the median filter and the pitch-sign rule from
  `heard_coda_surfacing.py`. So it checks the code, not the input
  conventions. It does not recompute the sensitivities, the power check or
  the post hoc review checks.
- **Choices made after the census.** The census script was committed only
  with the results, although the plan quotes its output. The census printed
  counts at 0.3 and 0.6 ms, and 0.6 ms was chosen. The 0.8 ms IPI floor and
  the 10 s cue window were set without separate justification. Only cue
  counts were read, but these are still choices made on the same tags.
- **Split.** The plan did not list dates by split. All 13 dates are reused,
  and the four scored dates follow from a count rule applied after the run.

## Related work

- [#353](https://github.com/DenisSergeevitch/whales2human/pull/353) (open)
  predicted that an adult would stay at its depth after closely spaced pulses.
  It used ten alerts on published depth plots from one other date, and the
  prediction failed. Here the cue is the caller's size class relative to the
  wearer, taken from S19A IPI, with S06 depth on 19 tags, a rotation null and
  a pre-trend placebo.
- [#289](https://github.com/DenisSergeevitch/whales2human/pull/289) (open)
  tested the reverse direction: adult-like clicks and a calf's ascent.
- [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) (open)
  audits IPI reliability. It sets a limit here rather than testing this
  question.
- [#429](https://github.com/DenisSergeevitch/whales2human/pull/429) and
  [#1163](https://github.com/DenisSergeevitch/whales2human/pull/1163) (open)
  cover movement around any companion call and calf roll after a buzz.
- [T-1174](heard-coda-surfacing.md) and
  [T-514](../current/surface-chorus.md) compared a heard coda with no heard
  coda. Here both arms contain a heard coda.

Data: [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment)
provides the `Focal` labels, times and IPIs, built on
[Sharma et al., CETI and DSWP, S01](../../SOURCES.md#s01-dominica-dialogues).
[Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture) provides depth
and pitch.
