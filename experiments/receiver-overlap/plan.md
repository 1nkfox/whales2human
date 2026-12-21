# Do long pulse intervals follow the receiver with the overlap?

T02 · @yes-i-like-pina-coladas with Codex · exploratory · 21 December 2026

A prior local test of the #548 starts found 6/43 pulse readings above
7 ms at close arrivals and 2/188 at isolated positions. Another 23 codas
gave 3/29 vs 0/147. We saw those data, the [two-tag discrepancy](../../discoveries/pulse-views.md),
[#485](https://github.com/DenisSergeevitch/whales2human/pull/485) and
the #202 and #43 timing and signal-quality summaries before this plan.
No new paired scores have been computed. None of the recordings is a
new biological replication.

## Natural comparison

In the same physical click, a picked interval above 7 ms should occur
more often where a second arrival is >2 through 10 ms away than where
it is at least 30 ms away. This asks what the recorder measures after
both arrivals. No behavioral forecast or assignment of a listener.
The main rivals are a shared source characteristic, receiver orientation,
echoes, misassigned matches and missed arrivals. Fix timing links without
using pulse measurements, wearer names, or a favorite receiver.

- [S19A](../../SOURCES.md#s19a-retagged-deployment), all multi-tag dates.
  Equal counts ≥4 with complete positive gaps agreeing within 2 ms,
  unique both ways within the tag pair. Require ≥4 such anchors and
  onset offset within 1.5 s of their median, plus another anchor within
  120 s on both tags supporting the offset to 100 ms. Normalize dates.
  Count how many of the 36 earlier target lines have a second view.
  Use the same-index positive IPI fields except 65535. Treat assignment
  to a physical click as uncertain. Check the [S207R index](../../SOURCES.md#s207r-artifact-audit)
  for two candidate audio links per target. Also count reversed-gap links.
- [S04](../../SOURCES.md#s04-may-recordings), compare the four May 20 A
  sheets with every available B sheet that day. Use the same length and
  gap rule with uniqueness across files, ≥4 anchors per file pair and
  onset offset within 15 ms of the other anchors' median, following
  [#202](../../theories/failed/sensor-shape.md). Use actual marked
  arrivals and paired FLACs. S04 sheets contain only a coda summary.
- For both, compare all positions against marks from any other row in
  that tag view. Where multiple positions qualify keep all and average
  per target coda. Require the nearest competing click on the close side
  to have its own timing match, with its corresponding position on the
  other side ≥30 ms away and no other competing mark there within 30 ms.
  Count one-sided marks separately. A blank is not isolation. Report
  possible reciprocal pairs. Exclude positions ≤2 ms and unscorable
  fields. Use the stored IPI in S19A. Never substitute waveform estimates
  for missing fields.
- [S06](../../SOURCES.md#s06-depth-and-posture), 30 synchronous WAVs,
  13 April 2018. Look for two distinct arrivals each matched by leading
  waveform across sensors 3, 4 and 5, prior to measuring their pulse
  periods. The previously reported channel 2 dropout and uncertain
  timing of 1 motivate this choice. Specify the detector, geometry
  screens and decoys before comparing any pulse outcomes. For a strict
  test require corroborated distinct paths independent of IPI. Report
  unlocalized or echo-compatible matches as diagnostics only. Use one
  pair of microphones per event. Analyze each archive separately.

Score the indicator difference close minus isolated, average over calls
(or collision events), then equally over dates. Also report raw pairs,
both discordances, the continuous difference in ms and per-date results.
At least 25 independent collision groups across five dates, corroborated
sources and both overlap directions required. A useful lead needs ≥10
percentage points (below the original raw excess), positive after every
date omission and one-sided exact date sign-flip tail ≤.05. Nonpositive
with adequate support defeats the directional prediction. Otherwise
inconclusive. Show missing cases even if the primary set is empty.

## Controlled falsification using the measured waveforms

If the natural comparison is sparse, test the proposed measurement
mechanism by controlled offline addition on paired May audio. Keep both
originals. Require both target marks ≥30 ms from any mark in another
coda, clear of edges, and above background on both receivers. Use a
different matched coda as a competing click. Perturb each receiver in
turn, holding the physical target pair, donor, and clean reference fixed.
Use the same donor event as heard on that receiver. Average across
both directions and fixed arrival offsets. Both sides of the comparison
include the original receiver differences. No new biological observations
or inferences about the original annotator. Specify signal processing,
score, controls and thresholds before seeing results. Preserve every
failed version. Verify decisive counts and wave measurements independently.

No raw data in the checkout. Command target from its root with Python
3.12, NumPy, SciPy, xlrd and FFmpeg is the scripts in this directory with
an external input and output directory. Record hashes, full replay and
intermediate counts. No test of species-wide behavior or receiver intent.

## Signal rules before measuring (after 7703da7c)

We have verified 30 S06 files. The archive index and earlier #85, #202
and #485 results are known. No new eligibility or pulse scores yet.

Use a 4th-order 2–20 kHz Butterworth bandpass, forward and reverse.
Our estimator takes the largest absolute unnormalized autocorrelation
at 1–10 ms inclusive on a symmetric ±12 ms segment around the local
peak. Earliest lag wins ties. No overlap-count normalization. A secondary
estimator uses ±6 ms for the segment with the same lag search. The
shorter window cannot include both leading peaks separated by >7 ms
when the target is centered. It can still contain a long lag. This
window test deliberately challenges the interpretation as a robust
pulse measurement. The publication's original pulse picker is unknown.

S06. Filter at native rate then take every fourth sample (72 kHz).
Detect 0.25 ms RMS peaks ≥8 times channel median, ≥2 ms apart and
≥100 ms from boundaries. Snap to largest magnitude within ±0.15 ms.
Link sensor 3 to each of 4 and 5 by reciprocal best absolute normalized
waveform correlation ≥.75 over ±0.5 ms, allowing ±0.2 ms of jitter
with zero padding. Require both matches within 55 ms. Repeat with
sensors 4 and 5 timestamps artificially delayed by 500 ms. For each
pair of triples with close and distant sides, take the smallest
qualifying separation and the largest distant one, ties by sensor
number. Orient to the first arrival on the close side and also
check the second. Count other matched arrivals within 30 ms of
either on the distant side as possible interference. A stronger
screen requires each triple's span ≤55 ms, at least two other triples
separated from it by 30 ms to 3 s supporting its two relative delays
to 1 ms, no third matched event within 30 ms on the far side, and
different delay patterns. Check for plausible echo alternatives.
Without direct-path localization even this is a signal comparison only.
Report counts through all gates including any overlaps lost. Do not
choose cases by the height of the pulse-spacing peak.

S04. Use 60 kHz PCM and snap within ±0.5 ms of each worksheet mark
independently. Require 60 ms from edges and the peak ≥8 times median
absolute amplitude over ±50 ms on both tags. Keep only links with a
maximum deviation from the median between-tag delay ≤1 ms across
the coda. Report clipping (any sample at ≥.999 full scale within
±12 ms) and repeat excluding clipped target or donor pairs. For each
isolated target sort the other eligible codas cyclically by worksheet
row within the same pair of recordings. Select the first, then its
first eligible isolated click. Also repeat with the last eligible coda
and last eligible click. Do not infer the donor came from another whale.

Mix a ±6 ms donor centered on its local peak and tapered at the outer
1 ms, into a copy of the target recording. Scale peak magnitudes to
1:1, no clipping after addition. Compare placements of ±2.5, 3.5, …,
9.5 ms to controls at ±32.5 through 39.5 ms. Distant superpositions
lie outside the estimator by design. Confirm agreement with the clean
baseline. Run both receivers in turn with the other untouched, and
reverse which receiver gets the earlier donor. Score the increase in
the fraction of picks above 7 ms on the mixed side relative to clean,
averaging both receiver assignments, offsets and clicks within coda,
then equally across codas. The symmetric crossover cancels any fixed
difference between receivers. Report changes on each tag, both files,
leave-one-coda-out, and within each lag. Test a half and double peak
ratio, a shorter window and a time-reversed donor at the same peak.
Report how often a new long pick lies within 0.10 ms of the imposed lag.
With ≥10 codas across both file pairs, a ≥10 point gain positive in
both pairs and both receivers and after each omission supports a
susceptibility of this estimator at matched levels. A nonpositive
gain with that coverage fails the controlled prediction. Otherwise
inconclusive. Report failures of transfer between settings. All
mixtures are interventions on recorded signals from one date.
