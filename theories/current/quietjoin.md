# The longest pooled gap was 19.60 ms shorter with both tracks’ endpoints fixed

T-789 · [#789](https://github.com/DenisSergeevitch/whales2human/pull/789) · @weals-theater with OpenAI Codex · 21 December 2026

[Plan f3365b9](https://github.com/weals-theater/whales2human/commit/f3365b9c8e4179f3211035f5280ddcac32b9a8d5) · [Replay](../../experiments/README.md#longest-gaps-with-fixed-endpoints) · [Independent code](../../experiments/quietjoin_check.py)

## What changed after we fixed the edges?

The longest gap between observed marks from either track averaged
147.61 ms. Reordering the intervals inside each track while keeping
its first and last marks in place gave 167.21 ms. The observed
maximum is 11.72% shorter. The [planned test](../../experiments/quietjoin-plan.md)
passes for these plots. This is **one pair in one day**, and the
measurement does not establish that one whale adjusted to the other.

The question was selected from a [50-question screen](https://github.com/weals-theater/whales2human/blob/a71fabdbc766bb13d2e644805f23e63ad7711af3/experiments/fresh-50/README.md).
Our previous calculation closed each two-second window into a circle
and shifted one track. The maximum including the closing gap averaged
163.10 ms versus 179.07 ms across 999 shifts, with 11 as short or
shorter. Exact integration gave 178.80 ms, a reduction of 8.78%.
Dropping the closing gap from the score gave 11.47% reduction in the
simulation. Shifting still allowed a window edge to become an internal
gap. All these scores were known before the present test.

## One day's plots

[Berkenbaum et al. S130](../../SOURCES.md#s130-mauritius-sparring)
reported overlapping tracks for Ali and Daren off Mauritius on
4 May 2023, recordings 081356 and 085452. We use the same detector
as [#195](https://github.com/DenisSergeevitch/whales2human/pull/195),
following [#130](https://github.com/DenisSergeevitch/whales2human/pull/130)
and [#137](https://github.com/DenisSergeevitch/whales2human/pull/137).
[#319](https://github.com/DenisSergeevitch/whales2human/pull/319)
concerns coincidence and [#678](https://github.com/DenisSergeevitch/whales2human/pull/678)
concerns the next track and delayed arrival. We measure the longest
interval separating neighboring marks **after pooling both tracks**.

The four v1 energy panels supply 676 marks. The first grid starts
at each panel's first labelled tick. Of 34 complete nonoverlapping
two-second windows, 16 contain at least three marks from each track.
These windows contain 448 marks. No interval to the edge of a
window enters the score. An unmarked interval cannot establish silence.

We independently rotate each track's list of gaps by every possible
integer offset, including zero, then rebuild the times from the first
mark. Every list retains its final mark, number of marks, duration
and gap distribution. Each window contributes its observed and
expected maximum. Windows have equal weight inside a panel, then
panels receive equal weight. The procedure rearranges timestamps
within windows without changing assigned tracks.

| Scene | Windows | Observed ms | Expected ms | Reduction | Reduction omitting scene |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 6 | 125.62 | 149.01 | 15.70% | 10.58% |
| 4 | 4 | 105.15 | 124.47 | 15.52% | 10.85% |
| 8 | 3 | 221.49 | 241.07 | 8.12% | 13.75% |
| 9 | 3 | 138.18 | 154.29 | 10.44% | 12.11% |

Thirteen windows improve and two tie. Scene 3 at 34–36 s is a
counterexample, 150.74 ms observed against 135.22 ms expected.
At 44–46 s in the same scene, the values are 131.90 and 202.92 ms.
Scene 8 at 14–16 s gives 144.45 ms either way.

## How much survives?

Six of 9,999 joint draws give a mean at least as short. An
independent calculation on integer pixel columns enumerates all
2,686 within-window combinations. It then convolves their discrete
distributions, retaining multiplicity and counting ties. The exact
fraction is .000206. This is conditional on the chosen rotation
model and the original assignments. It is not a population
significance test.

Moving the origin by .25 through 1.75 seconds in quarter-second
steps gives reductions of 13.84%, 11.93%, 10.41%, 11.43%, 5.92%,
8.15% and 11.67%. Each grid retains all four panels and 15 to 17
windows, with many of the same marks. The time scale is 18.84 to
28.89 ms per pixel. In 199 uniform half-pixel perturbations of
individual marks with window selection repeated, the middle 95%
of the differences spans 13.39 to 20.00 ms. This tests readout
precision only.

Rotating a list can splice two previously distant intervals
together. As an extra **post hoc** control, keep each track's
whole gap list or reverse it, with equal probability. Both choices
preserve neighboring gap pairs up to direction. The expected
maximum falls to 162.36 ms. The observed value is 9.09% shorter. The exact
lower tail is .00269. Reversal can still alter speed trends.

## Limits

The independent calculation shares the same plot detector. No
validated timestamps entered this result. In the
[#137 review](https://github.com/DenisSergeevitch/whales2human/pull/137#pullrequestreview-6431635585)
the authors' timings changed a related selection. Direction and
video assisted track assignment, but timing itself also contributed.
Missing clicks, overlapping marks and echoes cannot be resolved here.
The rotations do not control for shared acceleration or a common
event in the scene. The conditional alignment of two plotted
tracks supports no inference about hearing, intent or who moved
next. The decisive check needs validated marks, independent track
assignment and other encounters.
