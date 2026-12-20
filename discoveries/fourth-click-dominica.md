# T-86 · W04 reproduced across Dominica annotations, but repertoire explained the testable advantage

**Correction:** S19A contains retagged versions of the same seven S01 development encounters, not new biological encounters. The earlier “new-encounter transfer” wording was wrong. **The numeric cross-annotation result remains 29 of 62 sharp openings reaching seven clicks versus 7.67 expected from matched mild openings.** The planned repertoire challenge found **13 observed versus exactly 13.00 expected** among 45 cases with same-repertoire controls. This is annotation reproduction, not independent biological transfer, and the testable advantage does not exceed coda-type composition.

## Frozen numeric comparison

The [plan](../experiments/retagged-w04-plan.md), commit `ecc1ba61d8a2d5704a034fc38f38156b4309434a`, was committed before reading seven-click outcomes and preserved PR #28's opening, peer matching and decision thresholds. Its independence statement was incorrect: the S19A rows reuse the seven S01 development deployments under a different annotation release. The score checks reproducibility across annotations of the same encounters; it cannot add biological replication.

Opening-only screening found **62 sharp and 364 mild openings on six dates**. Every sharp case had a same-date mild control. The filters excluded 262 duplicate views, 12 rows with nonpositive internal gaps and one row with a missing required ICI field from 2,950 rows with at least four clicks.

| Result | Sharp reaching seven | Comparison |
| --- | ---: | ---: |
| Matched primary | **29 / 62** | **7.6667 expected** |
| Raw sharp | **29 / 62** | — |
| Raw mild | **20 / 364** | — |
| Equal-date fractions | **55.25%** | **19.11% expected** |
| Same-`guy_coda_type` secondary, exploratory | **13 / 45** | **13.0000 expected** |
| Same-decision-tree-type secondary, exploratory | **23 / 56** | **21.5000 expected** |

The primary O−E was **+21.3333**. It exceeded the frozen `O >= 2E` and `O-E >= 3` thresholds. Five dates were positive, one was zero and none was negative. Exact whole-date sign flips gave **p=0.03125**; the 10,000-resample whole-date bootstrap interval was **+4.8333 to +45.6667**.

| Date | Sharp hits | Expected | O−E | Leave-date-out O−E |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 1/2 | 0.8333 | +0.1667 | +21.1667 |
| 2014-04-29 | 0/1 | 0 | 0 | +21.3333 |
| 2015-03-02 | 17/44 | 3.8333 | +13.1667 | +8.1667 |
| 2015-03-19 | 4/4 | 1.6667 | +2.3333 | +19.0000 |
| 2015-03-26 | 3/7 | 1.0000 | +2.0000 | +19.3333 |
| 2015-03-31 | 4/4 | 0.3333 | +3.6667 | +17.6667 |

Removing the 44-case dominant date leaves **12/18 versus 3.8333 expected**, O−E = **+8.1667**. Thus the script's frozen numeric verdict is **reproduces**, not a result driven by that one date alone. That label applies only to reproduction across annotations; it is not evidence of new encounters.

## The competing explanation: repertoire

The source's `guy_coda_type` makes the composition visible:

| Repertoire | Sharp cases | Reached seven | Matched mild expectation |
| --- | ---: | ---: | ---: |
| 1+1+3 | 22 | 0 | 2.5000 |
| 6i | 11 | 0 | 0.6667 |
| 7D1 | 2 | 2 | 0.3333 |
| 7D2 | 10 | 10 | 1.0000 |
| 8D | 1 | 1 | 0 |
| 8R | 7 | 7 | 1.6667 |
| 9R | 7 | 7 | 1.1667 |
| 10R | 2 | 2 | 0.3333 |

All 22 `1+1+3` and all 11 `6i` sharp cases miss seven; all 29 hits come from types whose annotated forms reach at least seven. The sharp opening therefore separates known short and long repertoire forms as well as predicting their lengths.

The planned secondary comparison repeated the same date and gap matching while also requiring the same `guy_coda_type`. **45 of 62** sharp cases had such a peer. Their observed and expected counts were both **13**, leaving no measurable incremental advantage. Seventeen cases had no same-repertoire peer and cannot contribute to this comparison.

This secondary analysis is exploratory and does not change the frozen primary verdict. Also, `guy_coda_type` is assigned from the complete coda and is not available at click four, so it is an explanatory decomposition, not a fair real-time forecasting alternative. It directly challenges an interpretation that the early rhythm adds predictive information beyond repertoire membership.

The source's second `decision_tree_coda_type` field gives the same direction of caution without an exact null: **56 of 62** sharp cases had same-type peers, with **23 observed versus 21.50 expected**. Thus the alternative type system reduces O−E from +21.33 to +1.50 rather than eliminating it. Neither secondary result supports a strong type-independent claim.

## Reproduce

Python 3.11+ standard library:

```sh
D="$HOME/whales2human-inputs"
python3.11 -I experiments/retagged_w04.py \
  "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" \
  --csv experiments/retagged-w04-cases.csv --details
```

Expected lines:

```text
Matched sharp: 29/62 vs 7.6667 expected; O-E=+21.3333; sign-flip p=0.031250; verdict=reproduces
Exploratory same-repertoire matches: 45/62; observed=13; expected=13.0000
Exploratory same-decision-tree-type matches: 56/62; observed=23; expected=21.5000
```

Opening-only coverage on the six other Dominica dates is reproducible without reading their length outcomes:

```sh
python3.11 -I experiments/retagged_w04.py \
  "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" --coverage
```

It finds only **one sharp and two mild openings**, with no ordinary or same-type match. These dates cannot supply the next within-repertoire test. The 129 rows with at least four clicks comprise 119 from `sw091a` and ten from `sw078b`. The source labels `sw078b` as 2015-03-19 while the launch recorder map assigns 2015-03-20; coverage preserves the frozen launch map, records the discrepancy and scores no endings.

The six genuinely later dates are checked with `--later-coverage`. Additional tags `sw078c` and `sw091b` are excluded because they view already covered dates. Canonical recorder-date mapping groups `sw133a/b` into one 2016-05-12 encounter despite different source date languages. Among **680 rows** with at least four clicks, one nonpositive-ICI row and **11 duplicate views** are excluded, leaving **7 sharp and 43 mild openings**. Three sharp cases on 2015-04-10 have ordinary peers; four on 2016-05-12 have none. **No sharp case has a same-type peer under either label system.** Seven cases on two dates and three ordinary matches are below the frozen ten-case, four-date support floor, so no ending outcomes are scored.

The [manifest](../experiments/retagged-w04-cases.csv) publishes every sharp source row, both type labels, opening, outcome, ordered mild peers and exact expectation. All 33 misses remain visible.

## Independent check

A second standard-library implementation reproduced all primary counts, date values, the 45-case same-repertoire null and the frozen verdict. It then agreed on **all 62/62 sharp rows**, outcomes, ordered peers and reduced expectations. Its first descriptive table used `decision_tree_coda_type` rather than `guy_coda_type`; separating the fields gave the repertoire table above without changing the primary score. Its initial bootstrap used the 95th rather than 97.5th percentile upper index; the frozen interval calculation then matched **+4.8333 to +45.6667** exactly. The follow-up independently confirmed **56 cases, 23 observed and 21.50 expected** for decision-tree controls, all 62 rows including both labels, and the **129-row, 1-sharp, 2-mild, zero-match** coverage result. It separately confirmed the `sw078b` source/launch date-label discrepancy. A second coverage check independently reproduced **680 rows, 11 duplicates, 7 sharp, 43 mild, three ordinary matches and no same-type match** on the genuinely later dates, including canonical `sw133a/b` grouping and exclusion of additional same-date views.

## Claim limit and next test

This is a cross-annotation result on reused Caribbean encounters, not a new population or new biological encounters. It predicts an annotated seven-click boundary, not a recipient response, hearing, intention or biological silence. Repertoire and annotation convention remain the strongest explanations for the matched advantage.

The next decisive test should freeze a **within-repertoire or type-blind comparison on new encounters** before treating the fourth-click rhythm as more than a marker of known coda forms. The present data cannot support that stronger claim for the 17 cases without same-`guy_coda_type` controls, and none of the remaining dates supplies a sufficiently powered type-controlled sample.

[Original W04](fourth-click.md) · [Source credit](../SOURCES.md#s19a-retagged-deployment) · [PR #86](https://github.com/DenisSergeevitch/whales2human/pull/86)
