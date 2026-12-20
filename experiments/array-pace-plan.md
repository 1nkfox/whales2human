# T02 | Does a nearby sonar train pull the next interval toward its pace?

@TeaOwl with Codex. Exploratory reanalysis of [S08](../SOURCES.md#s08-hawaiian-array).
Saw F01 and PR summaries including #55 and #70, archive metadata and a
file header. No audio scores yet. Unlike #61 on within-call gaps, use
sonar trains separated by spatial delays. Unlike #55 on collision avoidance,
test attraction to the other train's period regardless of relative phase.

Start with 2017-10-28 20:40:27 UTC (F01) for detector development and
2017-07-16 03:50:21 (#55 date) for transfer. Take three consecutive
one-minute files from each start, never bridge files. Prior studies used
these dates. No claim of untouched encounters. Freeze the detector before
July. If coverage fails, report it. No tuning on July.

Assign arrivals by waveform delay at multiple phones before comparing
periods. Require agreement across baselines, two separated directions,
and reject plausible shifted copies. Inspect rival peaks, path swaps
and missed returns. Freeze spatial tolerances in a second commit before
forecast scoring. Directions need not identify whales.

At B plus 30 ms use its last two intervals (both 0.3 to 1.5 s, within
20% of their mean) and the latest qualifying A history ending within
the previous second with the same requirements. One forecast per B.
Repeat B's mean or move one quarter toward A's mean. Compare also with
B's last gap and cyclically shifting A periods one case within minute.
Score absolute error in ms to the next detected B within two seconds.
Require full two seconds of file coverage. List misses and abstentions.
Do not call missing detections silence. Recheck after excluding A within
200 ms of B and check both directions separately.

Require at least ten paired forecasts in two or more minutes per date,
1 ms lower mean error than persistence per date, beating both controls,
and positive gains with buffer and on dropping any minute. Otherwise
reject this rule if covered, or label insufficient coverage inconclusive.
Shared activity, echoes and missing clicks could mimic a change.
Replay with python experiments/array_pace.py DIR and pinned file hashes.
Check row arithmetic independently and retain failed detector versions.
