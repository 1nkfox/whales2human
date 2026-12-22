# T02 · Does one role follow a change in the other's period?

**No reliable attraction, delay or leader emerged.** Across 443 histories,
the next interval moved in the same direction 227 times. Circular shifts
within recordings expect 227.03. This agreement count is descriptive.
Overlapping intervals and labels are dependent.

@Nafarion with OpenAI Codex · 2026-12-22 · [Plan and audit notes](../../experiments/period-change/plan.md).
Following [#1759](https://github.com/DenisSergeevitch/whales2human/pull/1759),
a local study suggested the other role's recent onset interval might
help. Here the baseline already knows that interval, the age of its
last start and the wearer's last two intervals. Does adding the change
between the other role's two latest intervals help at the wearer's start?
With the latest interval held fixed, this linear test is equivalent to
adding the older interval. A gain alone cannot isolate acceleration.

## Data and selection

Assayag, Gero, Paradise and Diamant [S19A](../../SOURCES.md#s19a-retagged-deployment)
provide labels and starts, with [S01](../../SOURCES.md#s01-dominica-dialogues)
sections from Sharma et al. on overlapping Gero and DSWP recordings.
All 14 previously examined date groups screened. Fits omit the target
and calendar neighbors. [S04](../../SOURCES.md#s04-may-recordings) from
Gubnitsky, Mevorach, Gero, Gruber and Diamant supplies May 20 and 23,
2018. These two dates are outside training, previously used in this
project. Apply all-date S19A fits without tuning. Eight of 27 worksheets
had incomplete role labels (sw140b 7, 8, 28, 30, 31, 33, 36, 38).
No joining of simultaneous recordings or attribution by timing.

Predict only where three subsequent wearer intervals were marked and
each lasted 1–15 seconds. After faster other starts, 201/332 S19A and
39/56 May histories met that requirement. After slower starts, 185/281
and 26/44 met it. Requiring two cases per block left 378 and 65.
The samples select continuing activity. Unmarked intervals cannot be
read as silence. Times are on one recorder. Pooled other voices, echoes,
unresolved propagation, common activity and surface omissions preclude
a claim about hearing, intent or two particular individuals.

## 1 and 2 · Direction and delay

Mean squared error of log period change, lower is better. Each date has
equal weight. Step counts subsequent target periods from the same anchor.
Shift moves the change cue forward one eligible row in the same block.
Ranges give baseline minus augmented loss after deleting a single test
date with predictions fixed.

| Source | Step | History | + change | Shift | No change | Wins | Deletion range |
|---|---:|---:|---:|---:|---:|---:|---|
| S19A |1|.077516|.077256|.077589|.119177|7/12|−.000158 to +.000989|
| S19A |2|.103425|.105794|.104490|.149478|4/12|−.003085 to −.001531|
| S19A |3|.094681|.096494|.095219|.129366|7/12|−.002180 to −.000667|
| May |1|.231809|.233808|.236081|.268251|0/2|−.003392 to −.000604|
| May |2|.246710|.248856|.248323|.381301|0/2|−.002756 to −.001537|
| May |3|.195805|.195148|.196307|.208473|1/2|−.001971 to +.003285|

All twelve step-one slopes were positive, as was the transfer slope
(.08665). Step one had the largest S19A gain, but failed deletion and
transfer. May step three improved on only one date. At sw140a_Coda_2
row 7 the observed first change was −.640. Adding the cue moved −.427
to −.410, further from the observed change.

Step-one gain after acceleration / slowing was +.000850 / −.001770
on S19A and −.006434 / +.004311 in May (equal dates with that sign).
Post-score, 100/198 faster and 92/180 slower starts matched direction
on S19A vs 96 and 88 shifted once. May had 22/39 and 13/26 vs 20 and
11 shifted once. Averaging **all** circular shifts, including identity,
gives 193.49 expected matches vs 192 observed and 33.54 vs 35 in May.
One shift alone can mislead with alternating changes.

All one-step cases lost (.08330 to .08379 on 512 and .21481 to .21608
on 87 in May). Two-label blocks lost (.06867 to .06917 on 170 and
.23414 to .23592 on 65). Requiring a cue at least one second old lost
on 234 S19A cases (.09796 to .09865) yet helped 39 May cases
(.25465 to .25286). No stable positive result across sources.

## 3 · Reciprocal forecasts

Keep only blocks with both histories. Predicting the wearer (358 cases)
cost .085526 to .085539 vs .100138 to .100416 predicting the other
role (347 cases). Both lost overall. In May, 56 in each direction,
the wearer improved .210644 to .209005 and the other lost .209097
to .210026. The mean difference of date-relative gains favored the
wearer by 1.06 percentage points on ten S19A dates (deletion .42–1.62)
and 1.80 points in May. The stronger direction still failed its S19A
loss gate. Weighting blocks equally across S19A dates gave absolute
gains −.000235 vs −.000102, reversing the ranking. A pooled stream and
a tag wearer have different observation processes.

| Date | Cases | Step 1 gain | Step 2 | Step 3 | Reciprocal difference (pp) |
|---|---:|---:|---:|---:|---:|
| 2014-04-16 | 20 | -0.000305 | -0.005119 | -0.004680 | +0.58 |
| 2014-04-24 | 6 | +0.001362 | +0.001223 | +0.002075 | +3.19 |
| 2014-04-29 | 5 | +0.004857 | +0.005515 | -0.014420 | — |
| 2015-03-02 | 176 | -0.001413 | -0.001897 | -0.000479 | -1.65 |
| 2015-03-19 | 22 | -0.001594 | -0.004709 | -0.011261 | +0.08 |
| 2015-03-26 | 57 | +0.001719 | +0.002019 | -0.000816 | +0.97 |
| 2015-03-31 | 24 | +0.003698 | -0.011584 | +0.001261 | +0.45 |
| 2015-04-01 | 22 | -0.001527 | -0.006775 | +0.000854 | -1.68 |
| 2015-04-10 | 34 | -0.007755 | -0.002644 | +0.001916 | -3.94 |
| 2016-04-24 | 2 | +0.001439 | -0.003692 | +0.001476 | — |
| 2016-05-12 | 7 | +0.000452 | +0.001350 | +0.000099 | +6.82 |
| 2016-05-13 | 3 | +0.002191 | -0.002109 | +0.002216 | +5.81 |
| 2018-05-20 | 46 | -0.000604 | -0.002756 | +0.003285 | +1.72 |
| 2018-05-23 | 19 | -0.003392 | -0.001537 | -0.001971 | +1.88 |

Next freeze a test on synchronized independently localized pairs,
including nonreturns. Track persistent identities in both directions
across days and separate cue arrival from production at each tag.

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
python3 -I experiments/period-change/run.py "$D" > "$D/out"
python3 -I experiments/period-change/check.py "$D" "$D/out"
```

Row lines give variant, date, block, header-inclusive row, intercept,
two target logs, latest other log, age, cue, rotated cue, outcomes and
four predictions per step in table order. Codex wrote both paths.
Decimal clocks, independently reconstructed sections and normal equations
checked all primary and reciprocal forecasts (443, 414 and 403 including
May). The three sensitivity screens use the main implementation only.
