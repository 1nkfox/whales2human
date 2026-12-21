# Can the 2018 vertical array name callers by position?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings

**Not with this release. Three evidence gaps, one usable signal.**
[Caller from audio](caller-audio.md) needs caller labels that do not
come from loudness or annotators. The [S06](../../SOURCES.md#s06-depth-and-posture)
v2 vertical array (deployment 1, 13 April 2018, 30 five-channel WAVs)
was the candidate. What we found:

1. **No tag overlaps the array.** All 27 `prh` files in the v2 release
   are 2014–2016 DTAG records (`sw14_*`, `sw15_*`, `sw16_*`). The tagged
   whale cannot be identified by matching localized depth to a tag
   depth track on this release. This was known before any scoring.
2. **The nominal geometry does not fit the delays.** No assignment of
   channels 1, 3, 4, 5 to a vertical line at 10/30/50/70/90 m fits more
   than **1.4 %** of well-matched clicks (6/529 development, 4/296
   evaluation; the same assignment wins on both). Three constant clock
   offsets fitted on development fit **none** (median RMS 0.41 and
   0.42 ms against a 0.05 ms tolerance). Sources that agree within
   1 ms on channels 1 and 5 can differ by **10.2 ms** on channel 4.
   That is impossible for any straight array, vertical or tilted, and
   constant offsets cancel in the comparison. So depth and range cannot
   be computed from the published description; the tilt and depth
   sensor logs that would fix the shape are not in the release.
3. **Per-click IPI is too sparse for the frozen identity test.** The
   geometry-free fallback (frozen before evaluation) separates sources
   by their three-channel delay vector. Evaluation gave 10 sources and
   one simultaneous pair, with 4 and 4 valid channel-invariant IPIs:
   no pair reached the 10 needed. **Inconclusive by the frozen rule.**

The usable signal, found after evaluation and therefore exploratory:
direction signatures and IPI agree better than level does. On the
evaluation minutes a source with IPI ≈ 2.40 ms travels with others at
≈ 2.87–2.91 ms. For four simultaneous position-defined pairs (tracks
from channels 3–5) the per-click IPI separates the two sources with
symmetric AUC 0.96–0.97 and the pooled IPIs differ by 0.47–0.50 ms
(label permutation p = 0.001 within 10 s bins and unrestricted), while
received level reaches 0.51–0.76 (0.5 = no separation). A close pair
only 0.8 ms apart in delay (development, 488–599 s) has IPIs 2.43 and
2.99 ms and level AUC 0.50.

[Plan and revisions](../../experiments/array-identity-plan.md) ·
[Script](../../experiments/array_identity.py) ·
[Second implementation](../../experiments/array_identity_check.py) ·
[Replay](../../experiments/README.md#array-identity)

## Data

The 30 WAVs match [vertical.sha256](../../experiments/vertical.sha256):
288 kHz, 16 bit, five channels, channel 2 zero. The Mendeley per-file
links sit behind a browser challenge; the files were read by HTTP
range requests from the v2 archive (3,033,204,681 bytes, 57 members)
and hashed. Jacobs et al. (2024, p. 3) describe five SoundTraps 20 m
apart from 10 to 90 m, synchronized by cable pulses, and say that five
of twelve deployments "allowed for full synchronization". The release
does not say whether deployment 1 was one of them.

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
time-domain dot products) re-measured all 478 source clicks: lags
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
  permutation p = 0.001 within bins and unrestricted; per-click IPI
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
- The channel-invariant rule matters. The top hydrophone (channel 1)
  often reads 4–6 ms, where its own surface reflection falls; single
  channel IPIs on array or near-surface recordings can report echoes.
- All post hoc numbers come from one date, after the evaluation files
  were seen. They motivate a test; they are not one.

## Next test

- Array shape: the DST tilt and depth logs, or a calibration from
  surface-reflected arrivals (image sources give the missing
  geometry), would allow depth and range. Ask the authors whether
  deployment 1 was among the five fully synchronized ones.
- Tag link: a DSWP DTAG record from 13 April 2018, if one exists, or
  any array deployment that overlaps a tag.
- IPI: freeze the pooled-IPI comparison above on a second array date,
  with a lower search bound that excludes the 1.5 ms floor.
