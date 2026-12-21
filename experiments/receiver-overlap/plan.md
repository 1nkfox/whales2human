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
