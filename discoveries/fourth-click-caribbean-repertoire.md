# W04 · Broad repertoire groups do not change the Caribbean transfer

**Status:** exploratory sensitivity analysis · [T-86](https://github.com/DenisSergeevitch/whales2human/pull/86) · owner @siriusfreak.

The [Caribbean W04 transfer](https://github.com/DenisSergeevitch/whales2human/pull/28) previously passed on unseen encounters and was independently reproduced. This analysis asks whether its mild controls already share the source's broad repertoire-group labels. It is not a new encounter test and does not replace the frozen verdict.

## Result

| Mild-peer restriction | Matched sharp reaching seven | Exact expectation | Changed peer lists |
| --- | ---: | ---: | ---: |
| Ordinary PR #28 rule | **7/19** | **1/3** | — |
| Same `FVgrp` | **7/19** | **1/3** | **0/24** |
| Same `FVgvOLD` | **7/19** | **1/3** | **0/24** |

All 19 ordinarily matched cases retain identical peers under both restrictions. Five unmatched sharp cases remain unmatched. Every date-key score is therefore unchanged. The implementation check reproduces 18,063 rows → 9,438 untouched → 9,424 after checks, with 24 sharp and 712 mild openings, 11 duplicate views and three bad interval counts.

**Interpretation:** these broad group labels do not explain the Caribbean transfer. They also add little discriminating power here: the original same-date/location matching already selected peers with the same labels.

## What remains unresolved

S14 has no per-coda type field comparable to Dominica's `guy_coda_type` or `decision_tree_coda_type`. This analysis cannot test the exact repertoire explanation that removed nearly all testable W04 advantage in the [retagged S01 development encounters](fourth-click-dominica.md). It would be wrong to generalize either the Dominica attenuation or this unchanged broad-group result across the two annotation systems.

The original outcome was already public before this analysis. This is a sensitivity check, not independent biological replication, recipient evidence or a new W04 decision.

## Reproduce

Use [S14](../SOURCES.md#s14-eastern-caribbean-codas), CC BY 4.0. Standard library only:

```sh
python3 -I experiments/caribbean_w04_repertoire.py \
  "$D/S14-original/rsos211737_si_002.xlsx" \
  --csv experiments/caribbean-w04-repertoire-cases.csv
```

The script verifies SHA-256 `0fbb7f496d866284b99a27c052cfd535a8c3b37e035f9a6851c63679c4ff63c8` and must print all three scores as **7/19 versus 1/3**, followed by zero changed peer lists for both restrictions. The [manifest](../experiments/caribbean-w04-repertoire-cases.csv) publishes all 24 sharp cases, outcomes, group labels and every ordinary/controlled peer list. The analysis plan is preserved at `experiments/caribbean-w04-repertoire-plan.md`.

A second independent implementation reproduced all source counts and scores, then agreed on **24/24 sharp cases**, both group labels, outcomes and every ordinary/group-restricted ordered peer list, peer outcome and reduced expectation, with zero differences.

[Original W04](fourth-click.md) · [Retagged Dominica type controls](fourth-click-dominica.md) · [Source credit](../SOURCES.md#s14-eastern-caribbean-codas) · [PR #86](https://github.com/DenisSergeevitch/whales2human/pull/86)
