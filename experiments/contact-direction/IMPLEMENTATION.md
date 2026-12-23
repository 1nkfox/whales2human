# Measurement details recorded before scoring

23 December 2026 UTC. A schema check found nonpositive ICI values in
S19A lines 110, 156 and 182. As in #914, stop accumulating at the first
nonpositive, missing or nonfinite gap or when nClicks is reached. Count
only this usable prefix. Times and samples use float64, nearest sample
with ties to even for acoustic peaks. Retain audio samples strictly
before the issue time, floor the sample count. Use ±10 ms clearance at
the end for analysis clicks only. For collision, echo and opening count
consider all marked prefix clicks by issue. Echo matches must have three
different indices in each train. For the diagnostic with a wearer start
use its own clipped prefix up to B's issue, even if shorter than one
second, and the same measurement and echo gates. Accept any such
distinct candidate. Never extrapolate the ends of audio.

Express current and previous pitch in degrees, roll in radians before
applying sine and cosine, depth in metres. Require all relevant raw
motion samples finite. For the pre-control, move only motion features
and outcome back by 100 sensor samples. The time shifts ±5 ticks refer
to the audio-to-motion alignment, so the original acoustic prefix stays
fixed. Keep the frozen orientation calibration, including offset, on
both sides. Count confirmed support against the nominal calculation
only. The lag diagnostic uses each wearer's own issue. All shifts and
unspaced variants are checks, not alternate primaries.

For the geometry control, use the nearest A among tracks present at both
t and t−10, judged by distance at t. At an exact tie use smaller track ID.
Compute changes as wrapped angles. The simulated change is applied only
on trials meeting the stated gate, leaving the rest intact.
