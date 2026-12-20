# Do late clicks on a second path predict a delayed return?

2026-12-20 UTC · @vezmenov · [T02](../theories/current/array-pace.md).
Follow [#285](https://github.com/DenisSergeevitch/whales2human/pull/285)
and [#279](https://github.com/DenisSergeevitch/whales2human/pull/279)
with two simultaneous stereo recorders. Check if another path
clicking just before the expected return of a regular train
forecasts a delay. A whale might space its clicks away from
a companion. A detector could also miss a nearby return, the
two arrivals could be an echo pair, or the paths could represent
unrelated animals too far apart to hear each other in time.
Forecast at the hydrophone. Unknown propagation and clock
offsets preclude interpreting the lag as a reaction time.

## Sample before listening

Use NOAA SWFSC [PASCAL](https://doi.org/10.25921/nbme-wn64),
Keating et al. (2018) and the [Adrift compendium](https://github.com/SAEL-SWFSC/Adrift/tree/b2a26508f8e19e3606fb503770e9b51c05ca07d9)
from #285. I have seen station separation summaries, names, file
sizes, time and marker counts. I already examined other files on
these dates in #285. I have not examined the new audio or matched
individual clicks across these drifters.

Take all pairs within each group of drifts 23–25 and 26–28,
distinct drifters, nominal 120 s files overlapping ≥30 s with
at least one Pm marker at each station in the intersection.
Exclude files in the #285 manifest. Counted 18 intersections
across 31 new files on 25 and 28 September 2016, 17 intersections
on the first day. Recheck using actual lengths. Keep the nominal
sample even if no marks remain, truncate to common time.
Do not treat neighboring files, views, markers or deployments as
independent replicates. Use 25 September for development and
hold out the 28th (one intersection). No tuning for the last day.

## Forecast

Use the stereo detector and regularity and echo screens in #285
with frozen thresholds. A history needs four clicks, 0.30–1.30 s
gaps with max/min ≤1.5, stable correlation sign and no competing
attachment. Call the path with the latest completed history B.
Let h be the median of B's last three gaps. At .8h after the
last B mark, include cases with no B return observed by then.
Allow 20 ms for processing each detection. Require another regular
history A ending in the preceding h, separate as in #285.
Warn if its last arrival is within the final .25h before the
cutoff. Forecast the first subsequent return in B's lag gate
by 1.5 s after its last arrival. Abstain on no follow-up,
competition or polarity change. Count all such cases.

Predict B's next interval by h, by repeating the latest,
and by halfway from h toward the latest (Own). Shared adds
one quarter of the difference of the penultimate A gap from
its three-gap median, excluding the timing of the latest A
arrival from that trend by using only earlier gaps for its
reference. Add 20 ms to Shared when warned. Compare the opposite
change, a constant addition and an adjustment triggered by
the first quarter instead. Score mean absolute error in ms,
by date then equally across dates. Report warned misses,
per-file support, dropping one file, earlier changes already
visible, and rotations of warnings within file. Count each B
once per file. Never pool viewpoints as independent behavior.

## Guard

First forecast separately in each file within the union of
paired coverage. Then ask which histories can be recovered
on the other recorder without reusing any mark. Compare the
last four arrival times after an unknown common shift, enforce
consistent local lags within each recorder, and require a unique
match. Compare to deliberately time-distorted history and
shared-echo controls. Freeze timing tolerance, multiplicity,
and all details of the score before inspecting audio.
A retrospective filing or second receiver check never enters
a real-time forecast. No species or identity from Pm alone.

A lead requires ten warned and ten unwarned cases per date
with both trains verified on the other recorder, ≥2 ms saved
against Shared, beating Own, median and latest on each date,
and better than 95% of rotations. Retire on adequate support
and no gain. Otherwise inconclusive. Require new independent
encounters for confirmation. Independently reselect the files
from timestamps, recheck lag assignments and count all losses.
Keep all raw data, positions and intermediate detections external.
