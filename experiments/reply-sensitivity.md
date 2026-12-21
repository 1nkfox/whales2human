# How strong a coda reply would a date-held-out forecast detect?

T-476 · [#476](https://github.com/DenisSergeevitch/whales2human/pull/476) · @gulldan · 2026-12-21 · exploratory diagnostic of a test design ·
related [F05 sensitivity](listener-sensitivity.md) ([#140](https://github.com/DenisSergeevitch/whales2human/pull/140)),
[positive control](positive-control-plan.md) ([#89](https://github.com/DenisSergeevitch/whales2human/pull/89))

**On the seven development dates no rule found a planted reply in 80% of
corpora, even when one whale answered half of the other's codas.** A
forecast of "the listener starts a coda in the next 2 s" was scored with
dates held out, own history against own history plus the partner's cue. A
responder was planted in the real [S01](../SOURCES.md#s01-dominica-dialogues)
time lines. The usual verdict, a mean of date gains, found it in at most
36% of corpora. A loss under a design of this shape does not bound replies
of that size.

[Plan, written before the scorer](reply-sensitivity-plan.md) ·
[script](reply_sensitivity.py) · [replay](README.md#reply-sensitivity)

## What was planted

58 recordings with two local labels of at least 5 codas, one tag per date,
13 dates (39 recordings on the 7 development dates). A has 1,319 codas and
B has 859. In each corpus B's time line is rotated within the recording,
which removes timing between the labels. Then B's nearest coda is moved to
0.3–2.0 s after a chosen share of A's codas. A never replies to B.

Three rules were compared. **R1**: mean date gain above zero with a
one-sided t-test at 0.05. **R2**: mean date gain above the 95th percentile
of 200 rotated corpora with nothing planted. **R3**: row-weighted gain above
its 95th percentile. Detection rates come from 200 fresh corpora per row.

## Result

Share of corpora in which each rule fired.

| Planted share (realised) | 13 dates: R1 | R2 | R3 | 7 development dates: R1 | R2 | R3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 (nothing planted) | 3.0% | 5.5% | 4.5% | 4.0% | 2.0% | 1.5% |
| 0.1 (0.099) | 5.0% | 13.5% | 0.5% | 3.5% | 6.5% | 13.0% |
| 0.2 (0.200) | 13.0% | 28.5% | 1.5% | 9.5% | 25.5% | 40.0% |
| 0.3 (0.298) | 18.0% | 42.5% | 20.0% | 8.0% | 31.5% | 48.0% |
| 0.5 (0.472) | 8.5% | 54.0% | 94.0% | 10.0% | 35.5% | 42.0% |

- **All three rules are valid.** With nothing planted they fire in 1.5% to
  5.5% of corpora.
- **The date t-test (R1) is nearly blind.** It never exceeds 18%. Small
  dates carry noisy gains and count as much as large ones.
- **The date mean against rotations (R2)**, the usual verdict here, reaches
  54% on 13 dates and 36% on 7.
- **The pooled gain (R3)** finds a half-share responder in 94% of corpora
  on 13 dates and no more than 48% on 7. Below a share of 0.3 on 13 dates
  it fires less often than with nothing planted.
- **Planned verdict for the 7-date design: blind.** No rule reaches 80% at
  a share of 0.2, or at any tested share.

Detection does not rise steadily with the share. Planting moves B's real
codas, so B's own rhythm is disturbed more as the share grows, and the
own-history model changes with it. 2 March 2015 carries 67.5% of the grid rows on 13 dates and 79.1% on
the 7 development dates, so holding it out leaves little to train on.

## The real time lines, as a by-product

| | Mean date gain (rank among 200 rotations) | Pooled gain (rank) | R1 |
| --- | ---: | ---: | --- |
| 13 dates | +0.00087 nats (tail 0.129) | +0.00191 (tail 0.015) | no, t = +0.29 |
| 7 development dates | +0.00015 (tail 0.547) | +0.01549 (tail 0.010) | no, t = +0.02 |

By the date mean the partner's cue adds nothing. By the pooled gain it
beats almost every rotation. These dates are reused and one date holds two
thirds of the pooled rows, so this is not a finding. It agrees with what
[#124](https://github.com/DenisSergeevitch/whales2human/pull/124) and
[#104](https://github.com/DenisSergeevitch/whales2human/pull/104) measure
directly: starts of two labels are not independent in time. It does not
show a reply, and the two summaries disagree for the same reason the
rules above do.

## What this does and does not say

- It measures one forecast shape with one planted mechanism. Tracks with
  other targets, horizons and abstention rules need their own planting
  before their losses are read as bounds.
- It does not say replies exist. It says that a date-mean verdict on these
  dates would usually miss a responder that answers one coda in five.
- A rotation keeps slow shared changes only partly. A stricter null would
  make detection harder, not easier.
- **Suggested practice.** A failed listener track could report, beside its
  score, the smallest planted effect its own scorer finds in 80% of
  rotated corpora. A verdict rule should be chosen on planted corpora
  before the real score is read.

## Checks

- A three-corpus smoke run preceded the full run to confirm that the
  script executes. No setting changed after it.
- The same forecast with scikit-learn on the same 58 pairs gave +0.0008
  and +0.0019 on 13 dates and +0.00011 and +0.01557 on 7, within 0.0001
  nats of the script.
- The pilot disclosed in the plan (all tags, 30 corpora per row) showed
  the same ordering: R1 at most 20%, R3 at 100% for a half share.

Run with NumPy 2.5.3 and Python 3.13.18, about ten minutes on one core.
