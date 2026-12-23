# T02 · Does a personal cycle travel across settings?

**None of three planned forecasts passed.** Personal intervals did not
consistently travel across depth bands. Individual pull toward the other
role lost to a common weight. Matching depth did not beat pooling one's
own history. A small conditional timing gain emerged after scoring.
It needs a frozen test on independent encounters.

2026-12-22 · @Nafarion with OpenAI Codex · [Plan and dated changes](../../experiments/personal-cycle/plan.md).
[#1759](https://github.com/DenisSergeevitch/whales2human/pull/1759)
lost its personal advantage without 5151. Here we make setting compete
with identity and test individual weights on another role's earlier period.
All fourteen S19A development and spent date groups were screened. Assayag, Gero, Paradise and Diamant [S19A](../../SOURCES.md#s19a-retagged-deployment) provide starts, roles and intervals. Jacobs et al. [S06](../../SOURCES.md#s06-depth-and-posture) derived context screens wearer marks. Sharma et al. [S01](../../SOURCES.md#s01-dominica-dialogues) restore sections of sw061b00. These reuse Gero and DSWP encounters. Different tags can capture the same event. Previously examined data, no new holdout.

We forecast time between consecutive wearer starts at the end of the
first series, conditional on a qualifying next one within 15 seconds.
All 1,068 pairs are reused. Keep each date and adjacent calendar days
out of training. Average losses by ID-date, then date within ID, then ID.
This prevents 5151 (130/209 returns) dominating evaluation. Dates in
both directions enter training unless marked forward. Errors are
absolute log seconds for cells and squared log errors for returns.
Smaller wins. Repeated IDs, tags and bouts make case counts dependent.

## 1 · Autonomy

For 26 type × ID × date × depth cells across four IDs and ten dates,
predict the cell median from other dates. At the 20 m split, using
the same ID across depths cost .18585 against .10614 for other IDs
in the same band and .13747 for other IDs across bands. All four IDs
lost against both. Forward only, 12 cells gave .15600 vs .05830.
Without 5151, 12 cells gave .17216 vs .10328.

**The group advantage was fragile.** Requiring three pairs per cell
left seven cells, with personal .07603 vs .08541 (two of three IDs won).
Post-score, giving each forecast one reference interval and averaging
over all draws gave .25886 vs .25755, two wins in four. This changes
both target and reference precision. Unequal sample sizes and selection
can account for an apparent effect. Depth dominance is unproven.

Secondary settings gave .09940 vs .08454 for presence of a recent
second-role mark (40 cells) and .23497 vs .14109 for vertical speed
(19 cells). E.g. for 5151, 1+1+3 below 20 m numerical depth on March 19,
2015, personal prediction 1.51416 missed 1.49106 vs group 1.48970.

## 2 · Individual plasticity

Of 698 opportunities with a prior wearer period and a recent second-role
period, 603 had an eligible next mark. Without that cue 302/370 did.
The same-ID training requirement left 209 forecasts on ten dates.
A fitted personal weight on the second period improved on repeating
the last wearer period (.07430 vs .08428) but lost to pooled weight
(.06966). Rotating the second period within date gave .07518. Only
5981 beat all three. All 209 windows had shift partners.
Omitting sw106a gave pooled .06958. Without 5151 personal still lost
(.04673 vs .04269, 79 cases). Forward only, personal beat pooled
(.06480 vs .06712, 155 cases), with wins on only two of four IDs.

| ID | Autonomy other / own | Return last / personal / pooled | Memory pooled own / matched |
|---|---|---|---|
|5151|.14115 / .22690|.18308 / .15702 / .15403|.12716 / .21869|
|5759|.08581 / .12146|.03657 / .03741 / .03709|.09432 / .12773|
|5981|.17426 / .30600|.01347 / .01292 / .01721|.30600 / .35832|
|5987|.02336 / .08902|.10400 / .08985 / .07033|.01135 / .06632|

## 3 · Context memory

On 23 cells across nine dates, own same-depth history cost .19277 vs
.19829 across bands and .13471 pooling both. None beat pooling by ID.
Without 5151 matched lost to opposite (.18412 vs .17216, 10 cells).
Requiring both depths on the same reference date gave .19331 vs .18748
(21 cells). Forward only, matching still lost to pooling (.17996 vs
.14881 on 13 cells). Dense cells gave .07909 vs .06342 (seven cells).
Single draws reversed this slightly (.24216 vs .25024, two ID wins).
Matched recent role activity (.08859 vs .07703, 36 cells) and vertical
speed (.24299 vs .17757, 19 cells) also lost to pooling.

## Influence

Fixed-fit gain ranges after dropping one ID / one date are
[−.09438,−.06236] / [−.10244,−.05697] for autonomy vs other same depth,
[−.00761,+.00032] / [−.01146,+.00218] for personal vs pooled pull and
[−.06627,−.04690] / [−.06719,−.04476] for memory vs pooled own.
These ranges express sensitivity, not sampling confidence.

## Post-score challenges, in order

Moving the last period toward a training mean beat moving toward the
other role (.05613 vs .06966, rotated .07000). A linear model with just
the last wearer period scored .05646. Simple reversion is a strong rival.

We then let the second role's period enter separately. In the adjusted
model we include last wearer period, duration, depth, absolute vertical
speed and age of the last other start. The longer history check adds
another prior wearer period and rotates cues within tag and recording.
Each row compares identical cases. Forward requires earlier training
dates outside the one-day buffer. These are overlapping diagnostics.

| Model | Cases / dates | Without other period | With | Rotated |
|---|---:|---:|---:|---:|
| Adjusted |209 / 10|.058845|.057604|.060026|
| Last period only |209 / 10|.056464|.055570|—|
| Adjusted forward |155 / 6|.051352|.049663|—|
| Last period forward |155 / 6|.054459|.052519|—|
| Longer history |185 / 10|.058452|.057998|.059568|
| Longer history forward |133 / 6|.053369|.052459|.053702|

Adjusted slopes were positive in all ten fits (.057–.104). The adjusted
gain held on nine dates and all four IDs. On April 29, 2014 the error
rose .05304 to .05491. Gain after dropping any one date ranged from
.00091 to .00149. Adding an interaction worsened loss to .05997.
Longer history and non-singleton blocks retained 525 windows before
training support. Both longer-history comparisons favored the cue over
both controls on all four IDs, with a 1.7% forward error reduction.

| ID | Date | Returns | Adjusted without / with | Longer history without / with |
|---|---|---:|---|---|
| 5151 | 2015-03-19 | 29 | 0.22477 / 0.22410 | 0.22081 / 0.22216 |
| 5151 | 2015-03-26 | 89 | 0.10810 / 0.10773 | 0.09801 / 0.09862 |
| 5151 | 2015-03-31 | 12 | 0.05530 / 0.05075 | 0.06650 / 0.06348 |
| 5759 | 2014-04-29 | 7 | 0.05304 / 0.05491 | 0.05634 / 0.05713 |
| 5759 | 2015-04-01 | 28 | 0.04340 / 0.04306 | 0.05102 / 0.05058 |
| 5759 | 2015-04-07 | 7 | 0.04231 / 0.04054 | 0.04960 / 0.04895 |
| 5981 | 2015-04-10 | 8 | 0.00657 / 0.00556 | 0.00876 / 0.00836 |
| 5981 | 2016-05-13 | 10 | 0.02067 / 0.01905 | 0.02054 / 0.01947 |
| 5987 | 2014-04-24 | 10 | 0.03079 / 0.02879 | 0.01317 / 0.01271 |
| 5987 | 2016-05-12 | 9 | 0.06146 / 0.06003 | 0.06363 / 0.06282 |

The signal is small and selected after examining multiple models.
Local activity can move both clocks. Rotation disrupts activity too.
The label may pool several callers. Timing on one recorder cannot
establish travel time, audibility, reaction or intent. Surface marks
may be missing. No claim about actual silence or social composition.
Freeze the longer-history comparison on new synchronized, localized
pairs with balanced dates per confirmed ID and continuous follow-up.
Test forward with the same within-record rotation and external coverage
of nonreturns before interpreting any gain.

## Replay

Python 3.12.14, NumPy 2.3.5 and curl. Pinned originals and repository context. Separate redistribution terms unclear. No raw files included or manual steps.

```sh
D=$(mktemp -d)
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/dialogues.csv"
curl -fsSL --retry 2 https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/roles.csv"
OPENBLAS_NUM_THREADS=1 python3 -I experiments/personal-cycle/run.py "$D" > "$D/out"
OPENBLAS_NUM_THREADS=1 python3 -I experiments/personal-cycle/check.py "$D" "$D/out"
```

Source lines include S19A header-inclusive rows and setting flags.
Cell and fit lines give forecasts and outcomes. Date and ID lines give
losses. For free, columns are other same, own opposite, other opposite.
For memory, own opposite, own same, own pooled. Pull uses last, personal,
pooled, rotated personal. Codex wrote both paths. Decimal reconstruction
checked source pairs, primary depth predictions and refitted individual,
pooled and rotated weights by least squares. Normal equations verified
the conditional gain. Secondary and longer-history checks are single-path
diagnostics. Expected counts are 26, 209, 23 and 133 forward longer returns.

The independent checker now verifies and prints all three SHA-256 digests before parsing. Missing or changed inputs stop the check.
