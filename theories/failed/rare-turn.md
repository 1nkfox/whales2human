# T-369 · A rare coda did not predict that the listener turns

**Knowing that another whale's coda had an unusual number of clicks did not improve the forecast of how much the tag wearer turned in the next 20 seconds.** On 37 cases from three later dates, adding click-count rarity to the wearer's own recent turning and posture changed forecast error by almost nothing. The MSE gain was **+0.00057**: 0.34349 versus 0.34406 in ln(1 + degrees). Rarity did no better than shuffled cues: the 95th percentile of 200 within-tag permutations was +0.0158, and the real gain beat 69.5% of them. The prediction fails one of its four frozen criteria (placebo). *Earlier version: with rarity counted only on dates that had a retained case, the gain was −0.00806 (see [Review corrections](#review-corrections)).* Rarity marked the turning on development dates, but that did not transfer.

Owner @Takexito · [PR [#369](https://github.com/DenisSergeevitch/whales2human/pull/369)](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [Frozen plan](../../experiments/rare-turn-plan.md) · [Scorer](../../experiments/rare_turn.py) · [Independent check](../../experiments/rare_turn_check.py) · Exploratory: these recordings were scored before for other cues and outcomes.

## What was tested

Many animals turn toward an unexpected sound. If a sperm whale hears a coda with an unusual click count, does it turn more than its own behaviour already predicts?

- **Cue:** rarity `r = −ln((n_k + 1)/(N + 40))` of the coda's click count among non-wearer codas in [S01](../../SOURCES.md#s01-dominica-dialogues) on the **training** dates only: all 1,897 non-wearer codas of the seven development dates, whether or not their tag has a sensor file. Five-click codas score 0.35. Eight-click codas score 4.10. *Earlier version: 771 codas from dates with a retained case, 0.30 and 3.56.*
- **Caller:** any local role ≥ 2 on a tag. **Recipient:** the tag wearer. The coda reached the tag. That does not prove the wearer attended to it.
- **Prediction time:** the cue's last click, on the tag clock. Every feature uses samples with index `floor(t·fs)` at or before that time. Only annotated codas that had ended by then count.
- **Outcome:** the total absolute heading change over the next 20 s, at 1 s steps, from the [S06](../../SOURCES.md#s06-depth-and-posture) `head` channel.
- **Baseline:** the wearer's turning over the previous 20 s and over the 40 s before that, depth, vertical speed, mean |pitch| over 5 s, and the number of annotated wearer and other codas in the last 60 s. These counts are of annotated codas only. An empty window is not silence.
- **Fit:** ridge regression on standardized features, `mean((y − Xb)²) + 0.01‖b‖²`, with an unpenalized intercept. Trained on development dates and scored on the three later dates (2015-04-01, 2015-04-10, 2016-05-12). Every date comes from the `Date` column of `DominicaCodas.csv`, joined to the dialogue rows by `codaNUM2018` through [S19A](../../SOURCES.md#s19a-retagged-deployment).

## Every candidate counted

All 2,446 non-wearer codas in S01 are accounted for. Every check uses only marks and samples available at the prediction time.

| Reason | Cases |
| --- | ---: |
| No local sensor file (061b, 085a, 114a, 114b, 097a, 115b, 134a; download refused) | 1,218 |
| No joined date (133a) | 21 |
| Sensor coverage or tag release within the window | 34 |
| Cross-view duplicate (see below) | 509 |
| Another annotated click within 2 ms of a cue click, at or before t0 ([reading](#review-corrections)) | 84 |
| \|pitch\| > 70° in the previous 20 s (unstable heading) | 214 |
| Within 20 s of the previous retained case on the tag | 257 |
| **Retained** | **109** |
| Total | 2,446 |

**Duplicates.** Before selection, I flagged role-1 (wearer) codas that recur on another tag of the same date (equal click count, every gap within 2 ms) on both tags. That flagged 445 rows, 275 of them role-1. A case was blocked if the cue was a flagged row or if any click of a flagged row fell in the 60 s history window. **This removed 509 cases.** The frozen plan blocked only flagged rows that *ended* in the window. That version removes 504 and leaves 111 cases. Its verdict is the same (below). Six pairs of retained cases on different tags share one cue: a third whale heard on both tags. They stay in their date group.

## Results

Cases and the median 20 s turn, by date and tag. `y = ln(1 + degrees)`.

| Date | Split | Tag: cases (median turn °) | Click counts |
| --- | --- | --- | --- |
| 2014-04-16 | dev | 106a: 1 (133.7), 106b: 8 (136.5) | 4×5, 5, 6, 9, 10 |
| 2014-04-29 | dev | 119a: 1 (26.4), 119b: 2 (115.4) | 5×3 |
| 2015-03-19 | dev | 078a: 19 (34.0), 078b: 2 (14.8), 078c: 1 (58.3) | 5×19, 6, 7, 21 |
| 2015-03-31 | dev | 090a: 21 (62.8), 090b: 17 (67.1) | 5×27, 6×3, 7×2, 9, 14×2, 15, 18, 20 |
| 2015-04-01 | later | 091a: 6 (44.6), 091b: 3 (45.6) | 5×4, 7, 8, 20, 23×2 |
| 2015-04-10 | later | 100a: 1 (99.5), 100b: 13 (45.0) | 4, 5×11, 8×2 |
| 2016-05-12 | later | 133b: 14 (83.5) | 5×10, 6, 8×3 |

Gain = MSE(baseline) − MSE(baseline + rarity). A positive gain means rarity helped.

| Test | Cases | Gain |
| --- | ---: | ---: |
| Test | Cases | Gain | Earlier version |
| --- | ---: | ---: | ---: |
| **Later dates, pooled (primary)** | 37 | **+0.00057** | −0.00806 |
| 2015-04-01 | 9 | +0.00569 | +0.00674 |
| 2015-04-10 | 14 | +0.02046 | +0.01960 |
| 2016-05-12 | 14 | −0.02261 | −0.04524 |
| Placebo: within-tag permutation of click counts, 200 runs | 37 | median −0.00349, 95th +0.01585 | median −0.00581, 95th +0.01571 |

Frozen criteria: pooled gain > 0 passed (+0.00057). Rarity coefficient > 0 passed (+0.114 per SD; earlier +0.150). Gain > 0 on at least 2 of 3 dates passed. Beating the placebo 95th percentile **failed**: the real gain exceeds 69.5% of placebo runs (earlier 46%). **Verdict: not supported.**

On the development dates (leave one date out), rarity helped on three of four dates: +0.069 (n = 9), −0.241 (n = 3), +0.029 (n = 22), +0.143 (n = 38) (earlier +0.165, −0.229, +0.046, +0.794). The largest of these is not a cue effect. Without 2015-03-31, training depths reach at most 74.6 m, but three test cases sit at 174–286 m. The linear depth term then predicts far too little turning (baseline MSE 3.16), and the rarity term partly offsets it.

## Rivals and sensitivity

- **Length, not rarity.** Adding ln(click count) instead of rarity gave a small positive gain on all three later dates: +0.0068 pooled (+0.0109, +0.0045, +0.0065). Rarity added on top of length made the forecast worse (−0.027; earlier −0.040). This is consistent with a weak link between long codas and turning. It does not identify one: this rival was not a frozen hypothesis, and its gain is below the placebo spread of the primary test.
- **Dominant development date dropped from training and refitted.** Later-date gains were +0.0161 without 2014-04-16, −0.0076 without 2014-04-29, −0.0155 without 2015-03-19, and +0.069 without 2015-03-31 (earlier +0.0135, −0.0150, −0.0303, +0.870). The last is the depth extrapolation above: baseline MSE rose to 4.28. Rarity offset a broken baseline rather than predicting turns.
- **Later date dropped from the test average.** −0.0011 without 2015-04-01, −0.0115 without 2015-04-10, +0.0147 without 2016-05-12 (earlier −0.0128, −0.0249, +0.0146). The pooled sign depends on 133b.
- **Collision rule, whole-mark reading** (`--collision mark`, sensitivity; see [Review corrections](#review-corrections)): 47 collisions, 112 retained, 38 later. Later gain +0.01469 (+0.0070, +0.0247, +0.0099), coefficient +0.111, real gain beats 93.0% of placebo runs (95th +0.01759). Three of four criteria pass and the placebo fails. With the first-published rarity it gives +0.01187 and 93.5%: also a placebo failure under the frozen seed.
- **Post hoc: 133a dated from S19A** (`--s19a-dates`): the plan dates a tag only through the `DominicaCodas.csv` join, which gives 133a no date. [S19A](../../SOURCES.md#s19a-retagged-deployment)'s own `Date` column gives 133a a single date, 2016-05-12, the date of 133b. Dating it that way flags 463 duplicate rows instead of 445 and adds six later cases on 133a. Later: 43 cases, gain +0.00801 (+0.0057, +0.0205, +0.0003), placebo 95th +0.0318, real beats 80.0%. Not supported. With the whole-mark collision reading: 44 later, +0.02021, 86.5%. Not supported.
- **Frozen duplicate rule** (`--by-end`, 111 cases): later gain −0.00064 (earlier −0.00922). Not supported.
- **Post hoc: ln(1 + depth) in the baseline** (`--log-depth`): later gain +0.00478, placebo 95th +0.0292 (earlier −0.00208 and +0.0317). Not supported.

## Counterexamples

On 133b (2016-05-12), rows 3770 and 3775 were 8- and 6-click codas, with rarity 4.10 and 3.54. The wearer turned only 21° and 12° in the next 20 s. The cue model raised both forecasts and missed by more than the baseline. Row 3664 on the same tag was an ordinary five-click coda at 286 m. It was followed by the largest turn among the later cases, 1,217°, which neither model foresaw.

## Limitations

- 37 later cases on three dates and one tag per date dominate the test (100b, 133b). A small effect cannot be excluded.
- Half of the annotated non-wearer codas sit on tags whose sensor files were not available here and which this scorer does not read: 061b and 085a on development dates. A replay with those files would change the development fit.
- Heading tells us nothing about where the caller was. A turn *toward* the sound cannot be distinguished from any other turn.
- Missing annotation is not silence. Unannotated codas from other whales may precede some "rare" cues.

## Deviations from the plan

1. Duplicate blocking was widened after the first run from "flagged row ends in the history" to "any flagged click in the history", to follow the maintainer's cohort rule. Both are reported.
2. The log-depth run is post hoc and labelled as such.
3. Code fix after review, no change to any number: the scorer used to fit before its fewer-than-20-cases check. An empty later cohort, for example with every later sensor file missing, crashed it instead of reporting `INCONCLUSIVE`. It now skips scoring and reports `INCONCLUSIVE` when either split is empty. `rare_turn.py --selftest` covers that path on synthetic data. All published outputs were re-run and are byte-identical.
4. Code fix after review, no change to any number: as first published, `rare_turn_check.py` did not verify its inputs, although this page said both scripts do. It now checks the SHA-256 of every CSV and MAT file against the scorer's three manifests before parsing, and it refuses modified copies. Its output on the pinned inputs is byte-identical.
5. The plan links S19A with a wrong anchor (`#s19a-dominica-retagged-ipis`). The correct entry is [S19A](../../SOURCES.md#s19a-retagged-deployment). The frozen plan is unchanged.

## Review corrections

Changes after the independent recount by @siriusfreak in [#369](https://github.com/DenisSergeevitch/whales2human/pull/369). Earlier numbers stay visible above.

1. **Rarity now follows the plan.** The plan counts non-wearer codas "in the whole S01 dialogue file on the **training dates only**". As first published, the scorer counted only dates that had a retained training case. That dropped 2014-04-24, 2015-03-02 and 2015-03-26, whose tags had no sensor file, and left 771 of 1,897 codas. Rarity now counts every development date used for training (all seven for the primary fit, six in leave-one-out and drop-one refits). The pooled later gain moved from −0.00806 to +0.00057. The placebo criterion still fails. `--rarity as-scored` reproduces the first version exactly. This is a correction to the plan, not a new choice.
2. **Collision rule: the reading is now stated.** Plan step 5 says "another annotated mark on the same tag (any row, any role) falls within 2 ms of one of the cue's clicks. Only marks at or before t0 count." I keep the reading used from the start: a *mark* is one annotated click, so any click of another row at or before t0 vetoes the cue, even if that row ends after t0. Reasons, from the plan text alone: (a) a mark "falls within 2 ms of one of the cue's clicks", which describes a point in time, not a coda lasting a second or more; (b) "(any row, any role)" says which rows a mark may belong to, so a mark is a part of a row; (c) where the plan means whole codas it says so: line 12 makes "annotated codas whose last click is at or before t0" available *for features*, and step 4 speaks of a flagged "row" that "ends" in the window; (d) the plan's self-test is "a mark after t0 cannot veto selection", which is a statement about times of clicks. The other reading is defensible because line 12 ties availability of a coda to its last click. It is reported as a sensitivity (`--collision mark`, above). It does not change the verdict under the frozen placebo seed: it beats 93.0% of the placebo runs, short of 95%. The reviewer's run put it at or above 95% with a different random draw, so this criterion is close and seed-dependent there. The reading was not chosen by its result. The click reading is also the less favourable one. Both scripts give 84 collisions under the click reading. The reviewer counted 85, and I could not reproduce that.
3. **133a's date (post hoc sensitivity).** The plan's date rule ("each tag's date is the unanimous `Date` of its joined codas. A tag without a joined date is excluded") still leaves 133a out of the primary. Its S19A date is a labelled sensitivity (above). It does not change the verdict.

## Reproduce

See [experiments/README.md](../../experiments/README.md#rare-coda-and-turning). Both scripts check SHA-256 and print the same counts. Predictions agree to nine decimals (maximum difference 0.0).

[Failed theories](README.md) · [Experiment log](../../LOG.md) · [Sources](../../SOURCES.md)
