# T-1505 · Reproduce the stroke forecasts

[Plan](plan.md) · [Result](../../theories/failed/stroke-spread.md)
· [PR #1505](https://github.com/DenisSergeevitch/whales2human/pull/1505)
· @storozhukkk with OpenAI Codex

## Inputs

Keep both files and all case outputs in a directory D outside the
checkout. Use the original minute summaries and R row names. Both
programs check the [pinned hashes](../buzz-interval-plan.md#freeze-the-recordings)
before using each source. The linked inventory gives recording times.
No manual event selection or R execution.

* [Manuscript_mtab_etab.Rd](https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd)
  from [S148M](../../SOURCES.md#s148m-norwegian-minute-records),
  Isojunno (2020), 2005 and 3S field and annotation teams, CC BY 4.0.
  Use mtab Tag_ID, Start_UTC, Session, depth_first, fl_rate and nBUZZ
  (positive counts mark minutes with at least one buzz start).
* [Supplementary_data.Rdata](https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata)
  from [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags),
  Wensveen et al. (2025) and 3S-2019-OPS crews. Use mtab ind, datetime,
  depth_first, fluken, BUZZ_pres and fitBool_baseline. See
  [Table 2 and methods](https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/31812/Wensveen_2025_MPB_Distance-matters-to-sperm-whales_CC.pdf?sequence=1).
  No separate data license confirmed. Link only.
* Reuse [field assignments](../../theories/failed/repeated-buzz.md)
  via [S95T](../../SOURCES.md#s95t-norway-deployment-clocks),
  [S101T](../../SOURCES.md#s101t-paired-tag-times) and
  [S164F](../../SOURCES.md#s164f-double-deployments). Only the separate
  device check uses 248a (Sep 5 05:35–15:46) and 248b (Sep 5 06:24
  to Sep 6 06:49, 2019, UTC minutes). Include all phases because
  248a is outside the mask. Of 562 minutes with both boundaries shared, 122 start
  too shallow on at least one device, leaving 440 with both counts.

## Run

From the repository root with D set to the external folder, in an
isolated environment, run these commands with Python 3.11.1.

```sh
python3 -m pip install numpy==2.2.6 pandas==2.3.3 rdata==1.1.0
python3 -I experiments/stroke-spread/score.py "$D" --details > "$D/cases.csv"
python3 -I experiments/stroke-spread/check.py "$D" --compare "$D/cases.csv"
```

The scorer prints the report on stderr. Expect 1,745 training
windows and 2,703 test windows. In 910 of those forecasts A's minute
has at least one marked buzz start. Expect equal-pair H/C/F/always
scores 1.075558603 / 1.163293827 / 1.160465196 / 1.151799158,
`Retire the forecast` and 103/440 on 248. The checker should print
`matched 2703` with maximum difference below 1e−9. POSIXct/POSIXt
warnings are expected. Both readers use numeric Unix seconds, check
tenths of seconds and require consecutive 60-second bins.

In the CSV, ar and br locate A's cue minute and B's target minute.
X is the start flag, Y the stroke count. pre, prior and change are
absolute differences ending before the cue minute, at forecast time
and at the end of follow-up. H, C, F and always are losses. Filter
`gain < 0` for all 476 cases where F lost to C or `miss = 1` for all
544 observations outside C's inclusive bounds (sorted counts 4 and
36 of 40). These are different errors. saving is C minus always.

## Selection

Read left to right. Counts are B boundaries. Lost columns show
follow-up exclusions by flag, after issuing the forecast.

| Group | Total | B history or period | Shallow | A clock or history | Lost X=1 | Lost X=0 | Scored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fit 199 | 3,110 | 498 | 1,357 | 193 | 0 | 1 | 1,061 |
| Fit 182 | 1,951 | 1,398 | 271 | 1 | 0 | 0 | 281 |
| Fit 186 | 1,834 | 1,023 | 198 | 208 | 0 | 2 | 403 |
| Test 241 | 2,660 | 628 | 751 | 65 | 3 | 4 | 1,209 |
| Test 244/245 | 2,848 | 535 | 781 | 1,098 | 0 | 4 | 430 |
| Test 255 | 1,551 | 249 | 429 | 178 | 0 | 1 | 694 |
| Test 259 | 1,715 | 384 | 398 | 562 | 0 | 1 | 370 |

Reuse [1266's time and mask reader](../stroke-depth-order/score.py)
and [179's histories](../repeated_buzz.py). Both tags contribute
boundary depth, last vertical step, its magnitude and sign, previous
step, five-minute depth change, latest and mean stroke counts and
their five-minute population SD. B adds its latest mark and five-minute
mark fraction. A adds its preceding four-minute mark fraction. C adds
the absolute depth gap and lag. Truncating both histories at issue time
leaves every input unchanged. Later counts enter the loss only.

## Why the bound is exact

For one forecast let P be the original cumulative distribution, D
the fully spread version minus P, and O the step at the observation.
The squared error of P + fD integrated over count thresholds gives a
saving relative to P of `a f − b f²`, where a integrates 2(O−P)D and
b integrates D². The scorer sums over the intervals between successive
distinct values. Average these coefficients using the same pair weights
as the score. For separate choices sum each class's contributions
without renormalizing the weights.

| A flag | a | b | Best fraction on its own |
| --- | ---: | ---: | ---: |
| Zero | .053456633 | .075169925 | .355572 |
| Start | .020728095 | .037654278 | .275242 |

Each optimum is a/(2b) clipped to [0,1]. The best separate fractions
violate the proposed ordering. By concavity the constrained optimum
is on the equality line, the same as using a single fraction.
The best common choice uses the sums of the two rows. This is a
hindsight bound on this family of forecasts, with neighbours fixed.

## Decision record

1. [8eff2cb](https://github.com/storozhukkk/whales2human/commit/8eff2cb27ed959cb9b15089bbdd0e5fc1e665614)
   froze the plan before scoring. All dates had previous uses.
2. `3480ea2` gave +.002829 against C, with three pair wins.
   F lost to both H and always. Its rotation tail was .451
   (2,533 minutes in blocks with both marks). The ordered advantage
   over the best common fraction was zero.
3. `d526d3d` implements a separate Codex agent's calculation from
   the plan. It works forward from A's clock, computes CRPS by
   absolute distances and recovers the quadratic from three scores.
   All 2,703 nominal keys and 15 fields matched within 1.8 × 10⁻¹⁵.
   It also recounted 248. It does not replay shifts or rotations.
4. `731b7d4` asked whether the pooled bound hid an advantage on 241.
   Repeating the bound separately by pair gave zero on 241, 244/245
   and 255 and +.00000604 on 259. This was post hoc. The case CSV
   remained byte-identical. No forecast or decision criterion changed.
5. Review of `e43742439` found that the published clock examples
   depend on alignment. Show both examples under both offsets and
   count strict gain reversals. Review also tried two post hoc checks.
   Split the hourly rotations at gaps in scored minutes and separately
   rescore the original forecasts before each tag's first session
   marker. Both checks use previously inspected cases. Keep the
   original plan, forecasts, primary rotations and verdict fixed.
