# Can the 2018 vertical array name callers by position?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings · evidence gap

**Not with this release. Three evidence gaps, one exploratory signal.**
[Caller from audio](https://github.com/DenisSergeevitch/whales2human/pull/PR-AUDIT)
and [two-tag arrival labels](https://github.com/DenisSergeevitch/whales2human/pull/PR-TWOTAG)
need caller labels that do not come from loudness or annotators. The
[S06](../../SOURCES.md#s06-depth-and-posture) v2 vertical array
(deployment 1, 13 April 2018, 30 five-channel WAVs) was the candidate.
What we found:

1. **No tag overlaps the array.** All 27 `prh` files in the v2 release
   are 2014–2016 DTAG records (`sw14_*`, `sw15_*`, `sw16_*`). The tagged
   whale cannot be identified by matching localized depth to a tag
   depth track on this release. This was known before any scoring.
2. **The nominal geometry does not fit the delays.** No assignment of
   channels 1, 3, 4, 5 to a vertical line at 10/30/50/70/90 m fits more
   than **1.4 %** of well-matched clicks (6/529 development, 4/296
   evaluation; the same assignment wins on both). Three constant clock
   offsets fitted on development fit **none** (median RMS 0.41 and
   0.42 ms against a 0.05 ms tolerance). Two interleaved development
   sources that agree within 1 ms on channels 1 and 5 differ by
   **10.20 ms** on channel 4. Four development source pairs agree
   within 0.82 ms on channels 1 and 5 and differ by 3.6–10.2 ms on
   channel 4, where a straight array allows at most about 0.5 ms. Three
   more pairs differ by 3.5–6.2 ms on channel 1, whose 60 m baseline lets
   a straight array stretch the other channels' differences threefold;
   two of these (6.2 and 4.5 ms) still exceed that and one (3.5 ms) is
   marginal. Channel 4 is therefore the decisive case and channel 1 the
   weaker one. On a straight array, vertical or tilted, equal lags on two
   channels leave the third lag fixed (exactly so for distant sources;
   for a distant source a single lag already fixes the others), and
   constant clock offsets cancel in the comparison. Either the
   hydrophones were **not collinear** in this deployment, channel 4 was
   not on the line, or channel 4 consistently matched a different
   arrival for some sources (a surface reflection or another click; its
   lead of up to 15.5 ms over a nominal 20 m also exceeds the
   direct-path bound), which the closure check does not exclude. The
   pairwise-bound violations in the table below cannot come from bending
   alone. Depth and range cannot be computed from the published
   description; the tilt and depth sensor logs that would fix the shape
   are not in the release.
3. **Per-click IPI is too sparse for the frozen identity test.** The
   geometry-free fallback (frozen before evaluation) separates sources
   by their three-channel delay vector. Evaluation gave 10 sources and
   one simultaneous pair, with 4 and 4 valid channel-invariant IPIs:
   no pair reached the 10 needed. **Inconclusive by the frozen rule.**

The signal, found after evaluation and therefore exploratory:
direction signatures and IPI agree better than level does on the
evaluation minutes. A source with IPI ≈ 2.40 ms travels with others at
≈ 2.87–2.91 ms. For four simultaneous position-defined pairs (tracks
from channels 3–5) the per-click IPI separates the two sources with
symmetric AUC 0.96–0.97 and the pooled IPIs differ by 0.47–0.50 ms
(label permutation p = 0.001 within 10 s bins and unrestricted,
uncorrected for choosing these four pairs), while
received level reaches 0.51–0.76 (0.5 = no separation). A close pair
only 0.8 ms apart in delay (development, 488–599 s) has IPIs 2.43 and
2.99 ms and level AUC 0.50. Two limits keep this from being a result:

- **The split reverses.** Across all eligible pairs, IPI beats level
  on evaluation (symmetric AUC 0.82 vs 0.65, IPI higher in 31 of 36)
  but level beats IPI on development (0.80 vs 0.74). Both splits were
  seen before this comparison was chosen, and there is one date.
- **The search floor.** Every pair that met the frozen IPI rule in the
  channel 3–5 rerun (4 development, 1 evaluation) involves a source read at 1.59–1.72 ms. The second
  implementation puts those clicks at the 1.5 ms lower edge of the IPI
  search (or flips them to about 2.8 ms), so that support is withdrawn.

[Plan and revisions](../../experiments/array-identity-plan.md) ·
[Script](../../experiments/array_identity.py) ·
[Second implementation](../../experiments/array_identity_check.py) ·
[Replay](../../experiments/README.md#array-identity)

## Data

The 30 WAVs are the files the [W03 array test](../failed/vertical-order.md)
and the T-85 [pulse-lag check](../../experiments/README.md#pulse-lag-in-synchronized-audio)
used, and match [vertical.sha256](../../experiments/vertical.sha256):
288 kHz, 16 bit, five channels, channel 2 zero. The Mendeley per-file
links sit behind a browser challenge; the files were read by HTTP
range requests from the v2 archive (3,033,204,681 bytes, 57 members)
and hashed. Jacobs et al. (2024, methods, p. 3 of the
[author copy](https://marinebioacoustics.wordpress.com/wp-content/uploads/2024/02/jacobsetal2024.pdf#page=3))
describe five SoundTraps 20 m apart from 10 to 90 m, synchronized by
cable pulses, with a weight to keep the line vertical and tilt and depth
sensors at the top and bottom hydrophones "to calculate the linearity
and tilt angle of the array". Their results (p. 5) report twelve coda
bouts on the array, of which "five deployments allowed for full
synchronization". The release does not say whether deployment 1 was one
of them, and the tilt and depth logs are not in it.

Development: files 001–010. Evaluation: 011–030, scored once. One
date only; minutes are dependent. Clicking with matched arrivals
thins out after file 018 (files 019–030: 8 quality clicks in total).

## Frozen method and result

Candidates are channel-3 envelope peaks at least 20× the local median.
Each is matched on channels 1, 4 and 5 by a whole-click envelope
(−2 to +10 ms, so the first and later pulses match as one pattern),
then refined on the waveform, with a closure check between the other
channels (0.10 ms).

| | Development | Evaluation |
| --- | ---: | ---: |
| Candidates → quality clicks | 4,616 → 529 | 6,474 → 296 |
| Best depth assignment (ch 1, 3, 4, 5) | 10, 70, 90, 50 m | same |
| Clicks fitting a straight-ray source (RMS ≤ 0.05 ms) | 6 (1.1 %) | 4 (1.4 %) |
| Pairwise bound exceeded at 1,545 m/s + 0.1 ms | 315 | 266 |
| Fitting after three constant offsets | 0 | 0 |

The arrival order (4, then 3, 5, 1) matches sources below an array
with channel 4 deepest and channel 1 at the top, but the magnitudes do
not: channel 4 leads channel 3 by up to 15.5 ms over a nominal 20 m
(13.0 ms at 1,540 m/s), and its delay varies independently of the
other two channels.

## Revision R1: identity from the delay vector

Frozen after development, before evaluation. Lags of channels 1, 4
and 5 relative to 3 encode direction and range whatever the array
shape. Tracks link clicks ≤ 15 s apart whose lags stay within 0.6 ms;
sources have ≥ 10 clicks; a simultaneous pair overlaps ≥ 10 s and is
≥ 2 ms apart on some channel.

| | Development | Evaluation |
| --- | ---: | ---: |
| Sources (clicks held) | 15 (339) | 10 (139) |
| Simultaneous pairs, echo-suspect | 9, 0 | 1, 0 |
| Pairs with ≥ 10 valid IPIs on both sides | 0 | 0 |
| Pairs equal on two channels, ≥ 3 ms apart on the third | 7 (ch 1: 3, ch 4: 4) | 0 |
| RL AUC between simultaneous sources (symmetric) | 0.57–0.88 | 0.81 |

A second implementation (288 kHz, FIR filter, squared-signal envelope,
time-domain dot products; written separately by the same agent, so it
checks the measurement code, not the choices) re-measured all 478
source clicks: lags
agree with a median difference of 0.001 ms, 4 clicks differ by more
than 0.1 ms; 115 of 125 IPIs valid in both agree within 0.1 ms. The
10.2 ms channel-4 contrast (development sources at 254–361 s and
316–336 s) is reproduced.

## After evaluation (exploratory)

- **Pooled IPI per source.** Averaging the envelope autocorrelation of
  all clicks of a source (channels 3–5) gives stable values: 90 %
  bootstrap intervals within ±0.06 ms for 21 of 25 sources (four have no
  stable peak). Classes near 2.0, 2.4 and 2.8–3.0 ms recur. The ≈ 2.43 ms source keeps its IPI (2.35–2.45 ms)
  over six consecutive tracks from 488 to 942 s while its delay vector
  drifts smoothly from 45.2/−12.0/15.6 to 39.3/−8.4/13.6 ms.
- **Close pairs (0.5–2 ms apart).** Development 80/81: IPI 2.43 vs
  2.99 ms, symmetric RL AUC 0.50. Evaluation 2/3: 2.95 vs 2.42 ms,
  RL 0.77. Evaluation 9/10: 2.45 vs 2.96 ms, RL 0.59.
- **R2, channels 3–5 only.** Dropping the noisy top channel raises
  quality clicks to 2,259 and 2,419. Two-channel tracks mix whales
  (within-source IPI IQR up to 1 ms), so 50 and 36 pairs become
  eligible but most fail the 0.15 ms IQR condition. The frozen rule
  is met by 4 development pairs and 1 evaluation pair, all involving a
  source whose IPI reads 1.59–1.72 ms, each confined to one or two
  files. The second implementation puts those values at the 1.5 ms
  search floor (or flips them to 2.8 ms), so **this support does not
  survive the recount**. Across evaluation pairs the symmetric AUC is
  0.82 for IPI and 0.65 for level (IPI higher in 31 of 36); in
  development level is higher (0.80 vs 0.74).
- Recounted evaluation pairs ≈ 2.40 vs ≈ 2.88 ms (R2 sources 0/7,
  0/17, 10/17, 7/10): |Δ| 0.47–0.50 ms, 16–22 mixed 10 s bins,
  permutation p = 0.001 within bins and unrestricted (uncorrected for
  choosing these four pairs); per-click IPI
  agreement between implementations 40/47 to 61/71 within 0.1 ms.

## What this does and does not show

- Position on this array, as a delay signature, can separate
  simultaneous callers without loudness or annotators. It does not give
  depth, range or bearing, so it cannot be joined to a tag, and a source
  that pauses longer than 15 s starts a new track.
- Received level is a weak caller label even at a fixed receiver:
  for the four recounted evaluation pairs it separates the sources
  with symmetric AUC 0.51–0.76 where IPI reaches 0.96–0.97; across
  all R1 simultaneous pairs level ranges 0.57–0.88.
  This supports the wave-0 warning that loudness is not identity; it
  does not test the tag labels themselves.
- The channel-invariant rule matters. The top hydrophone (channel 1,
  nominally 10 m deep) often reads 4–6 ms. That is where its surface reflection falls for
  arrivals about 17–27° below horizontal (delay ≈ 2 × 10 m × sin θ / c,
  0–13 ms at this depth). This was not checked click by click, but a single-channel IPI on a near-surface receiver
  can report an echo instead of a pulse interval. This is one concrete
  mechanism behind the earlier finding on the same recording that one
  click can favour
  [different intervals at different microphones](../../discoveries/pulse-views.md#two-possible-delays-in-one-click).
- All post hoc numbers come from one date, after the evaluation files
  were seen. They motivate a test; they are not one.

## Relation to the earlier array test

The [W03 array test](../failed/vertical-order.md) found waveform matches
whose spans exceed any direct path on an 80 m line (1,432 of 2,699 with
no feasible assignment at 1,536 m/s plus 1 ms slack) and left open which assumption
failed: assignment, timing or direct paths. With a different matcher
(whole-click envelope, closure check, all 120 channel orders) the same
impossible spans recur here, and the channel-4 contrast above shows the published line does not hold,
which no reassignment of pulses within a click or constant offset removes.
Bending the line cannot lengthen a direct-path span, so the impossible
spans themselves still need a reflected or mismatched arrival, an
unsynchronized channel clock or wider spacing than published. A mismatched pulse can still explain individual spans (W03
showed one full-rate rematch move a span from 77.47 to 56.52 ms). The
W03 discovery itself ([Two voices change together](../../discoveries/paired-starts.md))
rests on tag and dialogue recordings, not on this array, and is
unchanged.

## Next test

- Array shape: the DST tilt and depth logs, or a calibration from
  surface-reflected arrivals (image sources give the missing
  geometry), would allow depth and range. Ask the authors whether
  deployment 1 was among the five fully synchronized ones.
- Tag link: a DSWP DTAG record from 13 April 2018, if one exists, or
  any array deployment that overlaps a tag.
- IPI: freeze the pooled-IPI comparison above on a second array date,
  with a lower search bound that excludes the 1.5 ms floor.
