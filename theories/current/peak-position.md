# T-150 · Does one whale’s late peak predict a late peak in another?

**Inconclusive.** The peak in a recent feeding buzz helped slightly
on both tag pairs. Giving the forecast a different buzz from the same
animal and period helped more. Which buzz worked better depended on
how we handled repeated maxima.

[Plan before scoring](https://github.com/SeiOkami/whales2human/blob/e7c14503107c330e519039da40d4aaf83fa43f2e/experiments/peak-position-plan.md)
· [Replay](../../experiments/README.md#peak-position)
· [PR #150](https://github.com/DenisSergeevitch/whales2human/pull/150)
· [T02](shared-rhythm.md)

## The question

Near prey, sperm whales can produce a fast series of clicks called a
*buzz*. Two series can reach the same maximum rate at very different
stages. If one whale reaches it three quarters of the way through,
should we shift the other whale’s predicted peak later?

[Isojunno and Miller](../../SOURCES.md#s101b-buzz-tables) published
half-second measurements alongside their audited buzzes. We joined
the two tables. We found no test of **where the rate peaks within the
buzz** in PRs #1–148. Related work on the same deployments tested
[effort](https://github.com/DenisSergeevitch/whales2human/pull/101),
[tilt](https://github.com/DenisSergeevitch/whales2human/pull/119),
[vertical velocity](https://github.com/DenisSergeevitch/whales2human/pull/121),
[duration](https://github.com/DenisSergeevitch/whales2human/pull/123)
and [time until another buzz](https://github.com/DenisSergeevitch/whales2human/pull/127).

## What was known at the start?

We used the two successful simultaneous tag pairs in the
[2017 Norway cruise report](../../SOURCES.md#s101t-paired-tag-times).
A and B are separate tag wearers. Within each gap between experiments,
at B’s audited onset we average the peak positions of B’s two most
recent qualifying buzzes completed within 30 minutes. We move that
forecast a quarter of the way toward the position in A’s most recent
qualifying buzz completed 30–600 s earlier. We also try repeating B’s
last position, moving the same distance away from A and moving a
quarter of the way toward the midpoint.

The outcome is the center of the **first** fastest qualifying half-second
divided by the eventual buzz duration, measured from onset. We use the
duration of the new buzz only for scoring. We need an audited onset, so
this cannot forecast the start of a pursuit. Full
[clock, coverage and quality rules](../../experiments/peak-position-plan.md)
preceded scoring. We required the authors’ fine quality flag on the buzz
and on at least four full bins. A missing or rejected target gives no score.

## How much did the timing help?

Mean absolute error is in percentage points of a buzz. Missing the
peak at 70% with a prediction of 50% costs 20 points.

| Deployment pair | Scored / forecast | Distinct A buzzes | B history | With A | Repeat B | Away from A | Toward 50% | Rotated A |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| July 1–2 · 182 | 41 / 60 | 25 | 18.194 | 17.266 | 21.669 | 19.821 | 17.330 | 17.013 |
| July 5–6 · 186 | 17 / 52 | 5 | 10.439 | 9.769 | 10.147 | 12.211 | 9.597 | 8.961 |

Giving each pair equal weight, error fell from **14.316 to 13.517**
points. Rotating A gave **12.987**. The planned gain of two points
per pair was missed on both (+0.928 and +0.670). Neither matched
forecast beat its rotations. Both cleared the coverage minimum of
ten scores from three distinct A buzzes. The gain was positive, so
the plan leaves this question open.

- For 182a as B, the update helped 11/21 times (23.638 → 22.854).
  For 182b it helped 11/20 (12.477 → 11.398). For 186b it helped
  9/17 (10.439 → 9.769). No ties. There was no score for 186a as B.
- Of 230 and 466 audited starts, 80 and 170 were outside the joint
  windows. Of those left, 36 and 98 lacked B history, then 54 and
  146 lacked an eligible A. Of the 60 and 52 forecasts, 18 and 35
  failed target quality. One more crossed a window boundary
  (`sw17_182b_87`). There were 58 distinct scored targets.
- A single A buzz contributed up to five forecasts. We rotated
  distinct A positions within tag and time window, keeping reuses
  together. The table averages every nonzero shift in each group.
  All 41 scores on 182 and 12/17 on 186 could change. One group on
  186 had only a single A buzz. Removing all forecasts using any
  one A buzz without rematching left **+0.535 to +1.000** points
  of equal-pair gain. Two overnight pairs cannot support treating
  these forecasts as independent trials.

### A cue that helped once and hurt next

In the first July 1 window, `sw17_182a_21` ended 283.9 s before
`sw17_182b_22`. The update moved the prediction from 42.85% to
48.07%, closer to 63.33%. The same cue was still eligible 591.4 s
after it ended, for `sw17_182b_24`. Moving 56.27% to 58.13% took
the prediction farther from 56.11%. The replay prints every case.

## Could the advantage be an artifact?

**Ties change the comparison.** In 21/41 and 13/17 targets, the maximum
occurred in more than one qualifying bin. Replacing the first maximum
by the last throughout makes the real cue beat rotations on both pairs
(12.535 vs 12.665 and 8.757 vs 9.672). The gain over B history still
misses the threshold. We keep the first maximum as planned.

| Planned check | Scores 182 / 186 | Gain over B history on 182 | Gain on 186 |
| --- | ---: | ---: | ---: |
| Latest tied peak | 41 / 17 | +0.950 | +0.466 |
| All full bins pass quality | 16 / 17 | +1.370 | +0.505 |
| Tag b clock −10 s | 41 / 17 | +0.969 | +0.670 |
| Tag b clock +10 s | 41 / 19 | +1.357 | +0.869 |
| A and previous B within 100 m mean depth | 9 / 0 | +2.205 | — |
| Before experimental runs only | 26 / 12 | +0.507 | +1.072 |

A move toward an ordinary peak position can help even with an unrelated
buzz. Shared prey conditions and depth could affect both whales. We
cannot establish their distance, verify a direct sound path, or exclude
stray clicks and echoes in the tag detections. The 30 s margin protects
ordering under small clock errors. It cannot show that B heard A.

## Reproducibility and next test

@SeiOkami used OpenAI Codex to check prior work, design the test and
write the [scorer before the run](https://github.com/SeiOkami/whales2human/commit/624b336dcaca156ccd09d010ddcb0e67b9df56ca).
The source dates had been studied, and we checked fields and possible
coverage before the plan. This is exploratory, with no fitting or holdout.
After scoring we added a count of tied targets. Scores did not change.

An independent implementation initially found 57 scores. It rejected a
last bin extending 10 ms past the audit end. Applying the planned tolerance
restored the fourth full bin in `sw17_186a_70` and the forecast for
`sw17_186b_109`. All 58 target and cue IDs and both errors then agreed
within 0.00006 points. Explicitly rotating the lists reproduced both
control means. Masking target measurements and later starts preserved
all 112 assignments.

A new test needs more synchronized pairs at measured separation and
similar depths. Freeze how to represent a flat peak before looking at
new recordings, and verify the first arrival on the receiving tag.
