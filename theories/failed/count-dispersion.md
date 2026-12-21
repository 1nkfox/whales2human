# T-744 · Click count dispersion

@weals-theater with OpenAI Codex · 21 December 2026 · [#744](https://github.com/DenisSergeevitch/whales2human/pull/744)

[Plan](../../experiments/count-dispersion-plan.md) · [Replay](../../experiments/README.md#click-count-dispersion)

**The gain disappeared when the test stopped requiring movement
measurements.** Predicting the size of a change in click count is an
acoustic task. Unlike [depth](https://github.com/DenisSergeevitch/whales2human/pull/682),
it needs no position estimate. Units with movement data can already
differ in click rate [in this release](https://github.com/DenisSergeevitch/whales2human/pull/704).

## Why retest a gain of less than a thousandth?

We selected this predictor after 50 exploratory questions. Among
12 questions on motion and foraging it alone passed the initial
slope, gain, shift and omission screens. The initial complete-case
sample required acoustic *and* motion measurements through the
following buzz. That future availability filter can select which
predictions get scored. The challenge plan reports this first
result and fixes the wider test before its calculation.

Use [Zaffina et al.](../../SOURCES.md#s744c-buzz-counts) on consecutive
triples within a tag and dive. At the second buzz end estimate the
absolute natural log ratio of third to second click count. Compare the
log of peak divided by median rate in the second buzz against the
history in the plan. No later motion or duration enters the wider
sample. The next count still has to be annotated. This is a single
animal target with no independent prey label.

## Train DSWP and test CETI 2024

Numbers are absolute errors averaged within test unit, then equally
across units. Rotation moves the cue by half a dive among eligible
rows and can use later information. It is a diagnostic. Constant
means the median change in the training sample.

| Panel | Train | Test | Units | History | With peak | Rotated | Repeat | Constant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Original screen | 2,986 | 194 | 9 | .334564 | .333719 | .334214 | .425140 | .346522 |
| Acoustic | 3,146 | 289 | 12 | .330895 | .331913 | .330445 | .419117 | .343137 |
| No movement data, subset of acoustic | 3,146 | 95 | 3 | .321193 | .328287 | .321344 | .401048 | .333113 |
| Disjoint | 1,133 | 104 | 12 | .357009 | .358171 | .355924 | .411914 | .359376 |

Positive slopes (+.02342, +.02019, +.02111 per training SD) were
insufficient. The gain was +.000845 in the original screen but
−.001018 in the acoustic sample and −.001163 for disjoint triples.
The wider model helped U005 (.190312 to .184944) but hurt U003
(.338548 to .350593). Its 95% paired test-unit bootstrap interval
for gain was [−.003657,+.001327]. On the three added units the gain
was −.007093 [−.012045,−.003459]. These intervals are conditional on
the fits and selection. Three units are too few to infer a mechanism.
Training rows also changed. The comparison cannot isolate a cause.

An ordered-window reconstruction checked keys and log-ratio outcomes.
Augmented least squares reproduced all predicted values. These checks
use the same files. The wider comparison fails the planned improvement
rule. A new test would need independent acoustic sampling with click
detection quality recorded before selecting tags for movement analysis.
