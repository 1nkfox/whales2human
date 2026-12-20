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
