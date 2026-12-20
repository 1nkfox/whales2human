# Does an energy rise precede a rise on the second sparring track?

@vezmenov · 2026-12-20 · exploratory · [T02](../theories/current/shared-rhythm.md).
During close contact one juvenile's increasing received level may
precede an increase on the other's track. The strongest rival is a
common change in distance or orientation relative to the recorder.
Energy also contributed to the source assignment. A received level
is neither an emitted level nor evidence that a whale heard a cue.

## What has already been seen

[Berkenbaum et al. v1](https://arxiv.org/abs/2609.12593v1), 4 May 2023
Mauritius, one pair and one date. SHA-256
7488d49345b84da6364e8e38933ccd4db3ac206b452c4ff6d4b494ed068e38aa.
[#130](https://github.com/DenisSergeevitch/whales2human/pull/130)
by @SeiOkami related Daren's level to Ali's next **count**.
[#137](https://github.com/DenisSergeevitch/whales2human/pull/137)
read four panels to test **tempo**. I have seen plots, counts, timing
and both previous results. No paired level scores yet. The raw archive
was unavailable. Use the same image basis, stem detector, counts,
time calibration and assignments. Respect missing or covered markers.
No interpolation. No training or independent replication.

Use scenes 3 and 8 separately (both tracks ≥90% clustering recall
and ≥60% horizontal concordance). Repeat only as a stress check on
4 and 9 with less secure assignments. Exclude unresolved or single
tracks. Both directions. For each stem use the topmost colored marker
edge in its column, 9.7 pixels/dB as in #130. A constant shape offset
cancels within each track. Commit row ranges, overlap guards and a
second reading before evaluating changes.

## Prediction and checks

At a B click, forecast median received level over B's next three
marked clicks. Require all within a continuous run with adjacent
gaps 50–600 ms. Never bridge unreadable marks. Use the last A mark
100–600 ms earlier. Require six consecutive readable marks up to and
including each cutoff, with the same gap condition. The target needs
all three readable marks. Report exclusions and distinct histories,
including target censoring. No claim about absence or real-time
prediction from retrospective track labels.

Let each change be median level over the most recent three marks
minus median over the previous three on that track, clipped to ±4 dB.
Baseline is B's recent median. Add one quarter of A's change.
Repeat with B's own quarter trend already added to both. Compare
last B alone, six-mark B median, reverse A and stale A (last A
at least 1.1 s earlier with a valid six-mark history, else zero).
Check next three after skipping the next immediate B click and
the subset where B was flat or moving opposite to A. Check separate
targets using the first eligible anchor then skip two B indices.
Exact nonzero circular rotations of A changes within scene and
direction test alignment. Compare also to a future placebo using
the same A change ending near B's third future mark. A future
association could come from common motion. Never use as a predictor.

Score mean absolute dB error. Pool both directions within each scene
and weight scenes equally. Require ≥20 scores per primary scene
including ≥5 per direction, ≥.1 dB saving vs baseline in each scene,
a pooled win over each B-only, reverse, stale and mean rotated control
and positive incremental saving on top of B trend. Require positive
gain without movements in progress and on disjoint targets. Report
counterexamples, dependence on each scene and sensitivity to marker
reading. Fail if the update loses or misses the planned saving at
adequate coverage. Otherwise keep unresolved if controls or coverage
fail. Recount independently. One day cannot resolve shared geometry.
