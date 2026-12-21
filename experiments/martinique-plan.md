# Does an annotated companion's change of pace predict the next interval off Martinique?

[T02](../theories/current/array-pace.md) · @vezmenov · 21 December 2026 UTC.

Test the actual timing rule from [#29](https://github.com/DenisSergeevitch/whales2human/pull/29)
on a different team, region and method of separating sources.
If A accelerates or slows, B should change in the same direction.
Alternatives include each continuing its own rhythm, shared activity,
and an annotator assigning clicks to tracks using regularity itself.
Compare [#279](https://github.com/DenisSergeevitch/whales2human/pull/279)
and the within-click check in [#423](https://github.com/DenisSergeevitch/whales2human/pull/423).

## New material and prior inspection

Séréna Laurent, Marion Poupard, Célia Ortolé, Céline Valin
and Benjamin de Montgolfier (2025), [PeerJ 13 e19614](https://doi.org/10.7717/peerj.19614),
[workbook](https://doi.org/10.7717/peerj.19614/supp-11) SHA-256
`c9c05d45a5942838c5317c60002eb5a9da7392ccb6b1b793a41e412d2c286fd2`.
I saw the methods, sheet headers, initial two rows per sheet,
counts of populated and repeated cells, block start rows,
labels, durations and IPI fields. Also the ten supplementary
WAV file dates, formats, durations and checksums. No pairing,
waveform inspection or scores yet.

Use the ICI sheet in order. Each nonempty IPI_ind starts a
new candidate train. Use Time_clics within the block, keeping
row numbers. No interpolation or filling empty train names.
Require a unique match of nonempty file name, date, reported
duration, observation and cluster size **across tracks** before
pairing. Work within these keys. Don’t conflate the 315 and
120 s versions of 20240424_11. Flag ambiguous metadata and
suspect IPI values. Check IPI sheet correspondence separately.
Never identify animals across files. The authors used click
shape, ICI and IPI for assignment. IPI_ind may summarize the
whole recording. Treat the block labels as retrospective
assignments rather than real-time accessible measurements.
No use of IPI magnitude to predict timing. The clips are
shorter than the source material. Check a date and a unique
clock alignment before using them to verify a forecast.

## Fixed timing rule

Keep all files on each recording date together. Use February
and March for development, April for transfer. No fitting.
Take each click on B once. Require its last three intervals
in [350,1300] ms and within 20% of their own median. For each
other track A, require the same for its three intervals before
its latest completed gap. Require that last gap also in
[350,1300] ms. A's last click through B must be ≥10 ms and
less than A's earlier median before B. Prefer the most recent
eligible A. Avoid ties and reject histories with a shared
mark within 2 ms or three A–B offsets within 5 ms, the copy
check of #29. No cross-buoy witness here. Do not select by
direction, size of change or future completeness.

At B plus 10 ms predict the gap to the very next annotated B
through 1.5 s. Require room in the file. Count earlier returns,
absent annotations, disputed marks and losses. No inference
of silence, direct arrival, identity, reception or intent.

Multiply B's three-gap median by one plus one tenth of the
fractional change of A's latest gap from its previous median,
clipping the change to ±.20 before multiplication. Compare
the unadjusted median, opposite sign, same update from B's
latest gap vs its median, and repetition of B's latest gap.
Report adjusting repetition too as a secondary comparison.
Score mean absolute error in ms, averaging equally by date.
Rotate A changes in order within recordings, 999 draws seed
23, count equality and the observed statistic. Show every
date and recording, leave-one-out scores and missing return
bounds using the maximum absolute difference in forecasts.

Require ≥20 scores on each of three transfer dates (all April
dates available), ≥.1 ms saved over the median, positive on
each date, beating repetition and both rivals, and rotation
tail ≤.05. Loss with coverage retires this transfer. Otherwise
insufficient support or mixed controls leave it inconclusive.
Recount separately. Repeat excluding disputed file names and
using only pairs with both IPI values ≥2 ms separated ≥.5 ms.
Keep all outcomes, including any clock and assignment failures.
