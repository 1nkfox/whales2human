# Does a parabolic lag survive a change of sample rate?

@alitsvin with Codex. Exploratory after #1430 on S07 and the published
S04 checks. [#615](../theories/failed/raw-ipi.md) tested worksheet
agreement, [#748](../theories/current/audio-ipi.md) refined envelope
lags, #1119 interpolated spectral peaks and #1140 planted stereo paths.
Here test the strongest raw autocorrelation delay against a dense reading
of the same band-limited sound. A wrong local maximum can dominate a
small rounding gain. This is a measurement check only. No known emitter,
recipient, behavior, propagation delay or biological IPI is assumed.

## Frozen material

Use [S04](../SOURCES.md#s04-may-recordings), Gubnitsky et al., 60 kHz
mono FLACs and Sheet1, verified against inputs.sha256, may-audio.sha256
and sensor-shape.sha256. Use all locally paired files below. No fit or
reserved dates. Treat each date as one encounter.

- May 20 2018: sw140a 2, 3, 15, 16 and sw140b 11, 12, 13, 14, 25.
- May 23 2018: sw143a 1 through 7 and 9.
- Only for a channel diagnostic use sw140b 19 and 21, simultaneous
  with a15 and a16 respectively. No May 23 second tag is available.

Use the first four strictly increasing marked arrivals per row, regardless
of role and worksheet IPI. Round cues to native samples. Exclude another
mark within 10 ms of any chosen cue, incomplete windows, constant windows
and any absolute signed 16-bit value ≥32735 in the padded windows.
Count exclusions by file. Never select by proximity to a reference.

## Measurement

For each cue take [−2,8) ms plus 10 ms padding on each side.
Low-pass the padded signal once at 18 kHz with a 121-tap symmetric
Hann FIR, centered convolution. From this common native signal generate
44.1 kHz (147/200) and 1.2 MHz (20/1) using SciPy resample_poly defaults.
Crop the central 10 ms on each grid, also at native rate. At window end
subtract each click mean and average four absolute linear autocorrelations,
each divided by its zero-lag value. Search 2–5 ms inclusive on each grid.
Take the earliest maximum. Reference is the dense integer maximum.
At both lower rates compare integer and three-point parabolic maxima
on the same peak, offset capped at half a sample, zero at boundaries
or flat curvature. No refinement of the dense reference.

Report absolute errors in microseconds per row, means and medians per
file and date and counts above 50 µs and 100 µs as proxies for selecting
another peak. These thresholds cannot establish a full physical cycle.
Primary criterion at 44.1 kHz: reduce mean absolute error by ≥1 µs on
each date with equal file weights, maintain positive gain after deleting
each file in turn within its date, and do not increase the pooled count
above 100 µs on either date. Otherwise retire. Require ≥20 rows across
≥2 nonempty files per date or call inconclusive. Include all gross errors.
Report native results as a control, plus 44.1 kHz with the parabolic
offset sign reversed to test whether its direction matters.

## Checks

Generate a 60 kHz analytic pulse cos(2π·8000t) exp(−0.5(t/0.00006)²)
centered at the cue and a 0.6-scale replica delayed by 3100 + 5j µs
for j=0..19, with each polarity. Repeat four times per case. Compare
all grids to the known delay. Require smaller 44.1 kHz mean error after
interpolation and dense mean error below 1 µs before interpreting audio.

For the overlapping pairs require unique reciprocal worksheet matches
within the file pair with the first three inter-click gaps each within
2 ms and both rows eligible. Only if ≥20 pairs total and ≥5 per window,
compare 44.1 kHz integer and refined lags to the other receiver's dense
lag in both directions. Report otherwise only support. This one-date
diagnostic mixes channel, noise and path effects. A positive primary
result still needs independent instruments and calibrated known pulses.

Replay with `python3 -IB experiments/id_grid.py ../inputs`.
