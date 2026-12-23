# T02 · Is there a shared activity switch?

**Two separate histories forecast the next activity pattern better than
one shared low/high mode.** A change was partly predictable eight seconds
ahead. Five clicks did not reliably signal a simultaneous change.

2026-12-23 · @Nafarion with OpenAI Codex · [Plan and dated challenges](../../experiments/shared-activity/plan.md).
[#1828](https://github.com/DenisSergeevitch/whales2human/pull/1828) and
[#1830](https://github.com/DenisSergeevitch/whales2human/pull/1830)
motivated a common process as an alternative to direct period copying.
[#1810](https://github.com/DenisSergeevitch/whales2human/pull/1810)
examines prior wearer state and [#135](type-switch.md) type copying.
Here the outcome is joint annotation activity at a fixed horizon.

## What is observed

A role is high when it has at least two series starts in eight seconds.
The pair of flags gives four observable patterns. At each boundary after
two bins, predict the pattern in the next bin using only earlier bins.
A hidden state is a statistical summary, with no assigned social meaning.

Assayag, Gero, Paradise and Diamant [S19A](../../SOURCES.md#s19a-retagged-deployment)
supply wearer and other starts. Sharma et al. [S01](../../SOURCES.md#s01-dominica-dialogues)
restore recording sections on overlapping Gero and DSWP encounters.
All 14 previously examined date groups scored, excluding the test date
and calendar neighbors from training. Apply all-date fits unchanged to
May 20 and 23, 2018 in Gubnitsky, Mevorach, Gero, Gruber and Diamant
[S04](../../SOURCES.md#s04-may-recordings). These two previously used
dates were outside fitting. Eight launch sheets had incomplete roles
(sw140b 7, 8, 28, 30, 31, 33, 36, 38), leaving 19 before bin screens.

The tag clock measures marks. Non-wearer labels can pool callers.
No independent localization or arrival reconstruction. Segment selection
requires later marks and excludes long gaps. Missing surface annotations,
recording boundaries and shared effort can affect both streams. Empty
bins imply no marked start only. These forecasts concern continuing
annotated stretches, without evidence of perception or true silence.

## 1 · One shared state lost

Joint log loss in nats, lower is better. Dates have equal weight.
The independent model multiplies two separately filtered forecasts.
Markov uses only the last observed code. Shift rotates the other
history one bin with wraparound and is a diagnostic only.

| Source | Bins forecast | Shared | Separate | Markov | Shift | Static joint |
|---|---:|---:|---:|---:|---:|---:|
| S19A |822|1.24043|1.20064|1.26600|1.23971|1.37090|
| May |155|1.35742|1.25283|1.27664|1.35761|1.31802|

Shared beat separate on 4/14 and 0/2 dates. Its S19A gain after dropping
one evaluation date ranged from −.05844 to −.02800, holding fits fixed.
The two fitted states mostly separated the wearer. In the all-date
fit the probability of high wearer activity rose from .036 to .701
while other activity went from .494 to .447. No fold showed both
increasing. Marginal Brier losses for wearer / other were .18055 /
.25353 vs separate .18051 / .23556 on S19A and .24700 / .23617 vs
.24818 / .18576 in May.

Moving the grid four seconds kept the loss (1.23960 vs 1.18890 and
1.31869 vs 1.25513). Excluding blocks with additional S19A labels
gave 1.35157 vs 1.28147, with corresponding May transfer 1.30769 vs
1.18847. Post-score, reversing the initialization also lost (1.24080
and 1.35524). A four-state coupled model initialized from the product
of separate chains lost on S19A (1.20909, worse on 9/14 dates) and
slightly improved on both May dates (1.24977). This leaves more
complex coupling unresolved. Model performance cannot establish
biological independence.

### Where does the small May gain come from?

[@abarsegov’s independent decomposition](https://github.com/DenisSergeevitch/whales2human/pull/1837#issuecomment-7974846405)
predicted that the May gain would survive hiding earlier partner
flags. The [external analysis](https://github.com/abarsegov/whales2human/blob/f053f4e1db9a37442b4745099d830f7d3d428411/experiments/activity-geometry.md)
came first. We reproduced its main comparison and then separated
the lags. This is post-score, with the same segments and fitted
parameters. For each target, filter the four states with its own past,
integrating out the other emissions. Reveal the other history backwards
from the last bin. These are changes in loss summed across both roles,
in nats per bin, equal dates, positive for improvement.

| Panel | Change fit, own only | Reveal last 8 s | Add preceding 8 s | Add older flags | Score jointly | Total |
|---|---:|---:|---:|---:|---:|---:|
| S19A |−.004665|−.002814|−.001959|−.002980|+.003962|−.008456|
| May |+.009249|−.007345|−.001918|+.002684|+.000386|+.003055|

For the wearer alone the entire partner history gave −.000314 on
S19A and −.006156 in May (+.004400 and −.016712). The largest May
loss in the summed comparison came from revealing the latest bin.
Earlier flags added after the last two helped on both May days but
only 4/14 S19A days. No transferable lag inference. Decomposition
depends on revelation order. Both histories still inform selection
of ongoing segments.

## 2 · Some transitions are predictable

464/822 and 87/155 patterns changed. Entries into both-high numbered
86 and 13, departures 93 and 16. Brier losses for any transition:

| Source | Shared | Separate | Markov | Shift | Constant change rate |
|---|---:|---:|---:|---:|---:|
| S19A |.25290|.23671|.25155|.25240|.24687|
| May |.24428|.23261|.23264|.24424|.24408|

Shared lost to separate on 10/14 and both May dates. Deletion gains
ranged from −.01986 to −.01295 on S19A. The offset and two-label
checks also favored separate filters. Their *post-score* advantage
over constant rate held on 8/14 and both May dates (S19A deletion
range +.00593 to +.01542). The largest date, March 2, contributed
331 cases and favored the constant .24452 over .24545. A running
histogram gave .24094 and .25118. Four coupled states gave .24281
and .23468. Separate barely tied Markov on average in May, losing
on May 23 (.23166 vs .22568).

| Separate forecast | Cases | Mean probability | Observed changes |
|---|---:|---:|---:|
| S19A below .5 |268|.427|117/268|
| S19A at least .5 |554|.624|347/554|
| May below .5 |46|.433|17/46|
| May at least .5 |109|.619|70/109|

This descriptive grouping pools cases. It does not show the cause
of an upcoming transition or establish useful precision on new animals.

## 3 · A possible signal failed the controls

Require a completed latest wearer train in the current bin. Both
flags flipped in 72/407 S19A cases (54 same direction and 18 swaps)
and 16/97 May cases (10 and 6). There were 65 flips in 344 five-click cases
compared with
7/63 for other lengths. In May these were 9/48 vs 7/49.

After recent counts, flags and timing, adding five clicks worsened
Brier loss from .15130 to .15415 (rotated .15363, constant .15833).
Six date wins, deletion gain −.00328 to −.00082. May gave .16363
to .16355 but lost to rotated .15747 and constant .14257. Excluding
singleton cue segments still lost in S19A (.16870 to .17095).
Restricting to same-direction opportunities after scoring gave
.16915 to .17272 on 240 and .18782 to .18949 on 57.

The common S19A labels were 1+1+3 (264), 5R1 (62) and 4R2 (19).
Adding the first two jointly to the length model cost .15818 vs
.15415 (rotated .15353). Post-score, the wider type panel cost
.15702 vs .15415 (rotated .15058). No equivalent type transfer.
Failure of these models does not exclude signals in rare types.

## Date audit

Gains are separate minus shared loss in the first two columns of
gains and history minus five-click model in the last. Positive favors
the planned candidate. Dates are dependent through recurring individuals.

| Date | Bins | Joint gain | Transition gain | Both flip / cues | Cue gain |
|---|---:|---:|---:|---:|---:|
| 2014-04-16 | 39 | -0.09178 | -0.01984 | 0/27 | -0.00924 |
| 2014-04-24 | 7 | -0.17867 | -0.05583 | 0/7 | -0.00190 |
| 2014-04-29 | 32 | -0.19308 | -0.05831 | 0/25 | -0.00146 |
| 2015-03-02 | 331 | -0.01781 | -0.00534 | 29/144 | +0.00079 |
| 2015-03-19 | 37 | -0.08741 | -0.03125 | 3/25 | -0.00189 |
| 2015-03-26 | 83 | -0.03372 | +0.00630 | 12/53 | -0.00214 |
| 2015-03-31 | 121 | -0.06607 | -0.01276 | 11/56 | +0.00062 |
| 2015-04-01 | 33 | +0.02215 | +0.01283 | 6/23 | -0.00037 |
| 2015-04-07 | 8 | -0.09241 | -0.03796 | 1/3 | +0.00162 |
| 2015-04-10 | 46 | +0.02651 | -0.00289 | 3/23 | -0.00137 |
| 2016-04-12 | 32 | -0.11162 | -0.05493 | 4/10 | +0.00284 |
| 2016-04-24 | 11 | +0.09200 | +0.02680 | 1/3 | -0.02918 |
| 2016-05-12 | 38 | -0.02781 | -0.02495 | 1/4 | +0.00050 |
| 2016-05-13 | 4 | +0.20261 | +0.03142 | 1/4 | +0.00140 |
| 2018-05-20 | 104 | -0.10072 | -0.01823 | 8/58 | -0.00101 |
| 2018-05-23 | 51 | -0.10847 | -0.00511 | 8/39 | +0.00117 |

Next test the frozen separate-filter forecast against a running activity
baseline and Markov on continuously annotated, localized pairs with
recorded movement and coverage through nonreturns. A common behavioral
interpretation would also need an independent outcome such as a shared
dive change. Do not tune a threshold on these dates.

## Replay

Python 3.12, NumPy 2.3.5, xlrd 2.0.2, Bash and curl. External terms
unclear. No source rows, worksheets or audio distributed. If download
links change, obtain the 27 named S04 files from the source ledger and
verify against experiments/inputs.sha256. Run at repository root.

```bash
set -eu
D=$(mktemp -d)
mkdir -p "$D/S04"
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/dialogues.csv"
curl -fsSL --retry 2 https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/roles.csv"
tr -d '\r' < experiments/audio-caller-check-files.tsv |
while IFS=$'\t' read -r path id; do
  if [[ $path == S04/*.xls ]] && grep -Fq "  $path" experiments/inputs.sha256; then
    curl -fLsS --retry 2 "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" -o "$D/$path"
  fi
done
export OPENBLAS_NUM_THREADS=1
python3 -I experiments/shared-activity/run.py "$D" > "$D/out"
python3 -I experiments/shared-activity/check.py "$D" "$D/out"
python3 -I experiments/shared-activity/review.py "$D"
```

Expected 977 cases and 504 eligible cues with 88 flips. Case lines
give date, segment (block and first source row), zero-based bin, current
and next codes, five distributions in table order, then rate. Cue lines
give variant, date, segment, bin, wearer row, outcome, code, candidate,
baseline, shifted and constant probabilities, then features. Codex
wrote both paths. Independent decimal clocks, backward smoothing from
filtered probabilities and augmented least squares reproduced the
shared and separate forecasts and primary cue comparisons within 1e-8.
Rotations, sensitivities and exploratory models use the primary path.

The review script reuses the original fits. Columns after date and
count give separate and four-state joint losses, five increments in
the table order, then full-history marginal gains for wearer and other.
The average rows omit counts.
