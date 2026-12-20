# Does the next pitch cycle run late after another whale's coda?

@ildarshidullin-png · 20 December 2026 · exploratory

[Listener question](../theories/current/dive-intention.md). A brief
interruption could change timing without changing stroke count
([#106](https://github.com/DenisSergeevitch/whales2human/pull/106))
or spectral power ([#96](https://github.com/DenisSergeevitch/whales2human/pull/96)).
Predict that an established oscillation of B's pitch will run **0.3 s
late** after the first recorded click of an incoming coda. Three samples
give a measurable fraction of a cycle. This is a proposed forecast,
not an estimate of reaction time. The strongest rival is a cycle
already slowing as both animals change their activity.

I read earlier PRs including #31, #37, #59, #71, #76, #85, #96, #106
and #128, the papers and file inventories. I checked CSV schema,
tag and date counts, missing intervals and MAT field shapes. I have
not examined pitch trajectories or scores for this test. My
[#119](https://github.com/DenisSergeevitch/whales2human/pull/119)
used Norwegian feeding buzzes. This test uses Caribbean social codas.

## Recordings and timing

Use the [Assayag et al. table](../SOURCES.md#s19a-retagged-deployment)
at aab40e2 (SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`)
and [Jacobs et al. v2](../SOURCES.md#s06-depth-and-posture) pitch and
pressure on the same tag. Use the fixed one-per-date views and release
rules of [T-37](entry-motion-plan.md), 106a, 114b, 119b, 061b, 078a,
085a, 090b. Keep all six spent launch dates out. Hold 103a (12 April
2016) aside for one transfer after freezing code. It was used by other
studies. One extra date cannot establish generality. No cross-date fits.

- Anchor t at TsTo of a non-focal mark on B's tag. Use published Focal
  assignments, established retrospectively. Reject a first mark within
  2 ms of another row's already arrived mark, or within 1 s after
  any earlier start on that tag. Sort by t then CSV row. Predict at
  the first arrival without using later clicks or waiting for the end.
  The tag records reception, with unknown path and possible echoes.
  This cannot prove hearing, identify A or demonstrate a motor response.
- At 10 Hz let k be the last sample strictly before t (sample 0 at
  tag-on). Require finite pitch and depth from k−169 through k+44
  before the T-37 cutoff. Use degrees. Fit the last 120 pitch samples
  ending at k to a line plus sine and cosine at each 0.20, 0.21, …,
  0.40 Hz. Choose least squared error, lower frequency on ties.
  Require ≥50% reduction from line-only residual sum of squares and
  fitted sinusoidal amplitude ≥1°. Keep the first qualifying t then
  require ≥50 samples from the previous kept k. Report exclusions.
- Extrapolate just the sinusoid at k+5…k+44 and compare to evaluating
  it three samples earlier. Score each by Pearson correlation after
  removing a least-squares line separately from trajectory and template.
  Flat target scores zero. Higher means closer timing and shape. This
  target is pitch variation over four seconds, not a fluke stroke label.

## Rival forecasts and decision

For each retained event match one reference k on a five-second grid
(multiples of 50 from tag-on), 20–120 s away on that tag, with no
annotated start within 5 s either side. Match without replacement in
time order. Same coverage and rhythm gates. Require depth within 30 m,
frequency within .05 Hz and amplitude ratio within [0.5, 2]. Minimize
the sum of absolute differences in depth / 30 m, frequency / .05 Hz,
log2 amplitude, vertical speed over 5 s in m/s, fit fraction and phase
at k (shortest angle / π using cosine convention), then time distance,
then earlier k. Select before comparing outcomes. Later references are
retrospective controls. No mark does not establish silence.

- Primary gain = delayed minus ordinary correlation on all kept events,
  average first by date then equally across dates. Count wins, misses,
  abstentions, dates, distinct recordings, and give every row. Report
  each date deletion and the fraction of all date sign flips reaching
  the observed gain including ties, descriptive only. Report unmatched
  events and paired difference in gains (actual minus reference).
- Does the same delay help **before** the signal? Refit at k−50 and
  score the corresponding four seconds wholly before t, no second
  rhythm gate. Check the reverse (0.3 s advance). Show all lags
  −0.5 to +0.5 s by sample with the same model. Only +0.3 s is primary.
  As a sensitivity exclude interleaving by other rows in the first
  0.5 s and any focal start within 5 s either side. As a source check
  require ≥3 valid within-click pulse intervals (0 < IPI < 10 ms)
  in A and ≥10 focal calls with such medians on the tag. Require A's
  median to differ by >0.10 ms from the median of those focal medians.
  These are retrospective subsets only. Also omit 119b for role disputes.
- Check sensitivity to a known delay by scoring the same template
  against measured samples k+2…k+41 (target shifted by 0.3 s). Compare
  delayed vs ordinary on that target. No animal signal is simulated.
- Require ≥40 events across ≥4 development dates and ≥5 on transfer
  to assess both stages. A nonpositive primary gain on a supported
  stage defeats the delay there. A candidate needs ≥.03 gain on each
  stage, positive gain deleting any date, development flip tail ≤.05,
  ≥20 matched development pairs with positive excess, larger gain than
  before and than advancing, positive source and isolation gains and
  a successful delay check. Otherwise inconclusive. Keep every failure.
  Independently verify the score. Next seek synchronized raw tag audio
  and continuous independent movement tracks on new dates.

Run from the root with NumPy and SciPy, original CSV as calls.csv
and sensor files in an external directory D.

```sh
python3 -I experiments/pitch_delay.py "$D" --details
python3 -I experiments/pitch_delay.py "$D" --transfer --details
```
