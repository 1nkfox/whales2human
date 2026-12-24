# T-NNNN · One whale's pause, read from the other's: the number .94 does not measure it

**Two whales do start their codas nearly together, far more often than two unlinked whales would.** But the correlation of .94 that a
public notebook prints for this does not measure it. The pairs of pauses were first sorted by how close they are, and only the close ones
were correlated. Shift one whale's calls by a few seconds, so that nothing links the two, and the same kind of selection still gives .91.

**It is not a forecast either.** The pause used as the cue ends after the pause it is meant to predict, in 1,145 of 1,145 pairs. What is known
in time, the first whale's *previous* pause, does tell something. The second whale's own beat tells more, and with it the first whale's
pause adds nothing we can detect.

[#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · @solucas1 with Claude Code · design by Claude Fable 5.2, work by
Claude Opus 5.6 · 24 December 2026 · exploratory, reused recordings · [plan](../../experiments/coda-delay/plan.md), public before the
score · [how to repeat](../../experiments/README.md#coda-delay)

The notebook belongs to Assayag, Gero, Paradise and Diamant (2026), [Exploring statistical relations between coda sequences of Dominica
sperm whale pairs](https://doi.org/10.1080/09524622.2026.2684665). **We have not read the article's full text**, only its abstract through
an automatic reader. It says that a coda of a second whale can be predicted from up to ten codas of a first, with the delay between codas
among the features. Whether the article prints the numbers below we do not know. This page is about the
[notebook](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/codaspred.ipynb).

## What was computed

Whale A ends a coda. B starts its next coda after CB seconds, A starts its own next coda after CI seconds. The notebook splits the pairs in
two groups by CI and CB together. In group 1 A's next coda comes at most 1.27 s after B's. In group 0 it comes at least 1.07 s after. Inside
group 1 it prints r = .938, over all non-overlapping pairs .253. All printed counts and correlations reproduce.

## Results

| Question | Real whales | Unlinked whales | Reading |
| --- | ---: | ---: | --- |
| r among pairs at most 1.27 s apart | .934 | .910 (.885 to .930) | The cut makes most of it |
| A's next coda starts within 1 s of B's | **61%** of 623 | 26% | Real, on 12 of 12 dates |
| B starts when A's *previous* pause says A is due (−.5 to +1.5 s) | **60%** of 632 | 39% | Real, on 12 of 12 dates |

"Unlinked" means one whale's calls moved by 3 to 23 s, 1,000 times. None of the 1,000 reached the real share in either row. The differences
are +35 points (24 to 43 by date) and +20 points (15 to 25). They keep their sign and size with one tag per date, without codas marked twice,
without any one date, with either whale as A, and with three other ways to unlink the two.

**Our suspicion was only half right.** We expected that sorting alone could produce the notebook's group 1. It does not: when the same sorting is
repeated on unlinked whales it finds no such group (median r −.02, never .938 in 1,000). The group exists because the whales really start
together. What the number .938 adds to that is close to nothing.

## Is it the other whale, or one's own beat?

- **The latest pause of A hardly matters.** Give each pair another previous pause of A from the same bout: 57% instead of 60% (p .005). Most of
  the 20 points come from the usual pause of the bout and not from the last one.
- **B's own beat does better.** On 454 pairs, each date predicted from the others, the average miss is .98 s with A's previous pause, .82 s with
  B's own last interval, and .81 s with both. The gain from A is .015 s (−.020 to +.048). *Added after the score.*
- **Being in step carries over.** Where the two had started together in the round before, A's previous pause has an excess of 10 points.
  Where they had not, it is 5 points and unclear. *Added after the score.*
- **But out of step whales also come together.** Where they had not started together in the round before, A's next coda is still within 1 s of
  B's in 34% of pairs, against 15% for unlinked whales. *Added after the score.*

Two whales with similar beats, once in step, would explain the forecast from A's previous pause without any listening. They would not explain the
last point. That one fits [T-737](../current/wearer-join.md), whales starting into a coda that has just begun, or something both react to.

## The falling error

The notebook's transformer has a mean squared error of .128 from one pause and .058 from four, which looks like a gain from history. On the same
rows a rule without any fitting, "A's pause minus a constant", has .092 with the 381 pairs of the first case and .100 with the 170 of the last.
Least squares gets .102 from one pause and .104 from four, on the same 170. A longer history does not help there. The last printed number rests on
about 26 test pairs. Test sets that small move the constant rule's error between .065 and .140, so .058 is low but one lucky split and one
network could give it.

## The displayed network is given the answer

In the transformer as published in the notebook, the number to be predicted is also an input, in training and in the test (cells 246 and 247,
`model(src, tgt)` without a shift or a mask). We trained that code on group 1.

| Mean squared error, middle of the seeds | One pause, 381 pairs | Four pauses, 170 pairs |
| --- | ---: | ---: |
| Displayed network | .025 | .037 |
| The same without A's pauses, only the answer | .025 | .039 |
| The same, trained, then handed another pair's answer | 1.56 | 1.08 |
| The same trained with the answer hidden | .105 | .237 |
| Older network left in the comments, never sees the answer | .090 | .115 |
| A's pause minus a constant | .082 | .116 |
| Printed in the notebook | .128 | .058 |

So the displayed network copies the answer and ignores the other whale. **The printed numbers probably do not come from it.** The file's own
time stamps put those runs a week before the displayed code was last run, and they carry a warning that only the older network gives. Our planned
rule for telling the two apart came out **undetermined**: .128 fits only the older one, .058 is a little too low for it and fits the
displayed one. Of the stored transformer results on pauses, duration and click gaps, only cell 252 is dated after the displayed code. The
authors can settle this. Until then, do not reuse the displayed code to forecast anything, and do not read this section as a statement about the
article.

## Limits

- The recordings and dates are those of [T-314](sequence-heldout.md), [T-737](../current/wearer-join.md) and [T-902](arrival-order.md). The
  joint starts agree with the last two and are not a new finding.
- B is always the next coda in the table, chosen in hindsight. Codas of other whales are only partly marked, and several whales can share the
  label "other".
- Nothing here shows that whales do not listen to each other's timing.

## Next test

Take rounds in which the two whales are out of step. If B times itself on A, B should move toward A's beat within a round or two. If each keeps
its own beat, the gap should drift. That needs the two callers told apart independently, such as two tagged whales, over at least 20 new dates.
