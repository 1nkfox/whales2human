# Does an early second click predict another early second click?

[T02](../theories/current/shared-rhythm.md) · @vezmenov · exploratory · 2026-12-20

A coarse choice of opening could be shared even when predicting an
exact gap fails. At the **first click of B** predict whether B will
produce its second click within 180 ms, conditional on a marked
second click. I expect higher chances if A gave a second click within
180 ms too. This divides the two ranges in [W03](../discoveries/paired-starts.md).
Unlike [#5](https://github.com/DenisSergeevitch/whales2human/pull/5)
and [#8](https://github.com/DenisSergeevitch/whales2human/pull/8),
the listener has started. No alignment to B's second click. No
claim about how B chose to enter. The main rival is a shared rhythm
or situation persisting through many calls.

## Before scoring

- One view per [S01](../SOURCES.md#s01-dominica-dialogues) development
  date, tags 106a, 114b, 119b, 061b, 078a, 085a, 090a, withholding
  each entire date in turn. B is the wearer, A any other role. Fit
  once on the seven to score [Assayag et al.](https://doi.org/10.1080/09524622.2026.2684665)
  sw103a on April 12, 2016, and the 27 nonduplicate
  [S04](../SOURCES.md#s04-may-recordings) May 2018 sheets on two
  dates. Exclude unassigned sheets and the disputed 140b_27. Exclude
  disputed B credits matching another wearer's series in length
  and all gaps within 2 ms, with at least three gaps, same date.
  No spent launch dates. Prior exposure includes openings in these
  archives and timing and role tests in #5, #11, #19 and #58.
- In the same REC or sheet, require the immediately preceding start
  A 180–1,500 ms earlier. Count B once. Check tied/impossible starts,
  other marked clicks within 2 ms at A1, B1 and A2 if used, and
  B2 as an outcome guard. A is quick if a positive second interval
  endpoint by A1+180 ms is marked, otherwise late if a valid second
  click is eventually marked. Keep unknown continuations separate.
  The latter validation is retrospective. Do not equate missing marks
  with silence. Reject repeated first-two marks under a constant
  delay within 2 ms as an echo sensitivity. Recheck with ≥100 ms
  between A's classification deadline and B1.
- Logistic baseline at B1 knows start lag, counts of starts in the
  preceding 10 s before A, and the two most recent opening classes of
  B and of other voices started within 16 s before A. Use only
  completed earlier 180 ms windows at A1. Encode unknown separately
  and include seconds since last start per role capped at 16.
  Include class fraction on all eligible preceding openings with
  add-one smoothing per class over this 16 s window. Update adds
  only the new quick indicator. Raw indicators, numeric features
  standardized on training dates only, unpenalized intercept,
  sum log loss plus 2.5 times squared slopes. Compare repeating
  the last known B class with 75% confidence, 50% if missing.
- Score Brier error within each date then average dates equally.
  Report savings by date, exclusions, misses, deletion of a test day
  and refitting without the largest training date. Rotate the new
  class cyclically within each recording, refit both development and
  transfer forecasts, 999 draws, seed 223, upper tails with add-one.
  Candidate only with ≥.005 savings over baseline in each set,
  positive coefficient fitted on all development, better than
  repetition, positive after each deletion, on both sensitivities
  and on ≥5 development and ≥2 transfer dates, both tails ≤.05.
  Require ≥10 cases per date on five development and two transfer
  dates and ≥10 cases of each cue class per set. With support,
  nonpositive savings in either set fails. Other misses inconclusive.

## Additional recordings and an identity challenge

Use the [Gubnitsky et al.](https://doi.org/10.1038/s41598-025-97009-z)
team's [remote sheets](https://drive.google.com/drive/folders/1NJU28rnhKiCd9mpvk9QwfXN3_TN_geH9)
and [audio](https://drive.google.com/drive/folders/1RIA6S_0DYRkJsUUiu6bs8XOVEV4TL_Ha),
33 matched stems beginning CETI22 or CETI23, and separately the 17
[S05](../SOURCES.md#s05-birth-encounter) segments from July 8, 2023.
No known individual roles here. Do not use SegmentWhale as a persistent
identity. Treat 2022 and 2023 as two blocks in the remote archive,
without assuming any 2023 dates independent of each other or S05.
Prior inspection covers file headers, sample rows including first
and last times, label counts and six stereo clicks in CETI22-027.
The two channels there may be copies. S05 already used in launch work.

For a deliberately weaker anonymous check, refit the same models
on **all adjacent starts** of S01 development with role features
pooled into one history. Include same-role starts in training.
Apply without tuning to all adjacent starts in each external block,
never joining files. Show the same anonymous analysis on May, with
separate results for same-role and opposite-role pairs. Report an
acoustic audit on the remote cases using first-channel waveforms
around the marks. Check peak strength, similar within-series shapes
and dissimilar between-series shapes. Freeze thresholds before scores.
Use only for retrospective assessment. Interleaving and dissimilar
shapes may support two sound sources but cannot guarantee two whales.
No anonymous result can rescue failure in the tagged test.

Keep the data external. Verify key counts and scores by an independent
calculation. A stronger test needs simultaneous tags and a second-click
detector independent of the grouping. Replay from root with Python,
NumPy, SciPy, SoundFile and xlrd.

```sh
python3 -I experiments/paired_opening.py "$D" --details
```
