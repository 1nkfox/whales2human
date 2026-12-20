# Can raw audio distinguish a shared change from a recording effect?

[T-85](https://github.com/DenisSergeevitch/whales2human/pull/85), @khakhulin with OpenAI Codex.
The [turn forecast](../theories/failed/pulse-turn-5s.md) is retired.
The [two-tag discrepancy](../discoveries/pulse-views.md) is known. I have seen
archive inventories, sizes and formats, the role cautions in #71 and #77,
and #83's overlap counts. I have not looked at waveforms or measured
their pulse lags. This is a measurement test. It cannot rescue the forecast.

## Can we locate the original audio?

Search [S07](../SOURCES.md#s07-wham-clips) version
`a2e5d6dd02fc60343e1288c33314e14e8b7aa5be` for the two selected openings
(S-IPI 3554/3555 and 3648/3649). Search stereo 120 kHz clips at least 1 s
long, a possible tag format. Use metadata to include all files large
enough for that PCM format. Look for all five prominent clicks fitting
the first view's cumulative times, each within 1 ms after alignment on the
first. Check reversed gaps and a conservative 2 ms search too. Require
both distinct calls and corroborating deployment information to assign a
pair. Unknown dates and overlapping clips preclude counting independent
observations. A miss says only that this search cannot identify the audio.

## Can two microphones disagree in a different recording?

[Jacobs et al. S06 v2](../SOURCES.md#s06-depth-and-posture) also supplies
the five-channel, synchronized 80 m array from 13 April 2018. Independent
of the 2014 and 2015 measurements, it offers a direct signal check.
Use minutes 001–010 for method development. Freeze inclusion, estimator,
decoys, sensitivity and decision rules before measuring minutes 011–030.
These are adjacent parts of one deployment, never independent encounters.

Test the strong assumption that a stable apparent pulse lag within an
opening means a change between openings should be visible across receivers.
Use synchronized waveforms and repeated click spacing to establish matches
independently of the lag. Require multiple clean pulses, a separate nearby
receiver control and a time-displaced decoy. Look for the same buffered
contradiction as before (≤0.15 vs ≥0.25 ms). Compare waveform support at
both candidate lags. Show all misses, support and coverage. A single
well-resolved example can contradict receiver invariance for the estimator.
Insufficient matched or unambiguous signals are inconclusive. A new lag
estimator cannot establish how earlier human annotations were made.

Keep files outside the checkout. Report only original analyses, locators,
checksums and summaries. Do not assign identity, hearing or intent.

## Pilot decisions, before scoring any six-click blocks

S07 search yielded no complete fit at 1 or 2 ms. In the first ten S06
minutes channel 2 was mostly zero, channel 1 sometimes noisy. The strong
clicks around 0.321 s of minute 006 showed multiple autocorrelation peaks
around 2.6–3.0 ms. Apparent changes could reflect which peak wins.
Clicks in this deployment include approximately half-second trains. Do not
call them social codas. Use two successive groups of three on a continuous
track as a controlled way to test the measurement, regardless of behavior.

Start with channels 3 (reference), 4 (comparison) and 5 (corroboration),
3–20 kHz third-order Butterworth filtering, peaks at least 8 times median
quarter-ms RMS separated by 10 ms. Independently match the leading sound
within 55 ms to both other channels (absolute normalized correlation ≥0.7).
Require coherent delays within 0.5 ms through six successive detections,
30–750 ms apart, with no reuse in another block. In each −1 to +8 ms
window take the strongest absolute autocorrelation in 1–7 ms, normalized
by total window energy. Require peaks ≥0.10 and within-triple range ≤0.30 ms.
Count a buffered disagreement between channels 3 and 4 if one absolute
median change is ≤0.15 ms and the other ≥0.25 ms. Check the third channel
separately. Score a time-displaced control, then freeze final details.
