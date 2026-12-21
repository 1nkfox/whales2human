# Are the longest gaps between two sparring tracks short even with endpoints fixed?

21 December 2026 · @weals-theater with OpenAI Codex · exploratory

## Already seen

Selected after the [50-question screen](https://github.com/weals-theater/whales2human/blob/a71fabdbc766bb13d2e644805f23e63ad7711af3/experiments/fresh-50/README.md).
On 16 disjoint two-second windows in four panels, the longest
circular gap in the combined tracks averaged 163.10 ms, versus
179.07 ms with 999 shifts of one track. Eleven shifts did as well.
Integrating over all shifts gave 178.80 ms, an 8.78% difference.
Removing the closing gap from the score gave an 11.47% reduction
in the simulation, though the shifted tracks could still wrap.
These panels show one pair on one day. They cannot identify a
population effect or a response to a particular sound.

Reuse [Berkenbaum et al. S130](../SOURCES.md#s130-mauritius-sparring),
Mauritius, 4 May 2023, arXiv v1 PDF, SHA-256
`7488d49345b84da6364e8e38933ccd4db3ac206b452c4ff6d4b494ed068e38aa`.
Use the same [panel extraction](sparring_level.py) for scenes 3,
4, 8 and 9, with times from the horizontal scales. Unlike
[#319](https://github.com/DenisSergeevitch/whales2human/pull/319)
and [#678](https://github.com/DenisSergeevitch/whales2human/pull/678)
the outcome is a gap in the pooled marks. The authors used
direction, video and timing in assigning tracks. The plots cannot
resolve missed detections, direct paths or echoes. Their marks
are observations at the recorder. Gaps imply no plotted mark only.

## New challenge before scoring

A circular shift can move a panel edge into the middle of a busy
sequence. Preserve both edge times **of each track** in each
window, along with its exact gap list up to cyclic reordering.
Use the original half-open two-second windows from the first tick,
fully within the labelled time range, with at least three marks
from each track. Score the largest linear gap between adjacent
pooled marks. Exclude the margins before the first mark and after
the last. Enumerate all independent cyclic rotations of the two
gap lists, including zero, and reconstruct points from each fixed
first mark. Average the expected and observed maxima within panel,
then equally among panels. Compare to 9,999 random joint draws
from those distributions. This tests alignment conditional on
the endpoints. It cannot preserve every change of speed.

Repeat with the window origin advanced by .25, .50, .75, 1,
1.25, 1.50 and 1.75 seconds, with every single panel omitted,
and in 199 draws perturbing each time uniformly by up to half
a pixel and rebuilding windows. Show misses and verify the main
calculation separately. We have not obtained validated timestamps.
The [#137 review](https://github.com/DenisSergeevitch/whales2human/pull/137#pullrequestreview-6431635585)
shows the risk of treating plots as precise times.

Require ≥12 windows and all four panels for the original grid.
Retire the proposed alignment advantage if the observed maximum
fails to fall below the new mean. Advance only with ≥5% reduction,
fewer than 5% of joint draws as good, positive gains after every
panel deletion and on all seven alternate grids with four panels,
and a positive 2.5th percentile of jittered differences. Otherwise
leave open. No population interval or inference about hearing.
