# T-1815 · Coda types are not prefix-free; ordered templates lean toward prefix nesting

**The frozen hypothesis fails.** Shorter coda-type templates are not kept apart from the openings of longer types in the same clan. In the Pacific primary panel, ordered real rhythms produce **more** prefix collisions than repertoires with the same interval multisets randomly reordered. Dominica also exceeds its decoy median, but less strongly and with overlap in the decoy distribution. This opposite pattern is a post hoc structural lead, not confirmation of a new prefix-nesting hypothesis and not evidence that whales use nested prefixes.

2026-12-23 · exploratory · @siriusfreak with Kimi · [#1815](https://github.com/DenisSergeevitch/whales2human/pull/1815) · [plan](../../experiments/prefix-code-plan.md) · [scores and replay](../../experiments/prefix-code-results.md)

## Why ask

A prefix-free repertoire would make boundaries less ambiguous: a complete short coda would not also look like the beginning of a longer one. The idea resembles a comma-free code, but this test covers only type prefixes, not decoding concatenated calls.

The strongest alternative is that click count, duration and the multiset of gaps already determine the collisions; ordering should add nothing. The decoys therefore preserve each type's gap multiset, total duration and clan/type membership while permuting its order.

## Frozen method

For every clan × type, take the elementwise median rhythm, requiring at least five calls on two recording dates. Groups with mixed click counts are excluded explicitly. For each shorter A and longer B in one clan, fit one scale equal to the **upper median** of `B_i/A_i` over A's gaps. A collision requires `0.5 ≤ s ≤ 2` and every scaled gap of B's opening within 10% of A.

Generate 200 repertoires that independently permute every template's gaps, seed 20261224. The rule, coverage and thresholds preceded collision scoring.

## Plan-correct result

| Archive | Clans | Templates | Ordered pairs | Real collisions | Real rate | Decoy median | Decoy 5th percentile | Decoys ≤ real |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S02 Pacific | 7 | 326 | 6,983 | **561** | **8.034%** | **6.172%** | 5.757% | **200/200** |
| S01 Dominica | 2 | 45 | 482 | **70** | **14.523%** | **12.448%** | 10.996% | **194/200** |

Real rates exceed, rather than fall below, the decoy medians by 30.2% and 16.7% relatively. Every S02 clan omission leaves the real rate above the decoy 5th percentile, the opposite of G3. S02's clan rates range from 1.998% (PALI) to 24.051% (REG), so the overall excess is not one clan alone. In S01, EC1 has 39/389 collisions and EC2 31/93.

Examples include S02 REG type 512 against the openings of longer REG types 62, 71 and 86, and S01 EC2 type 9R against 10R. The full scorer output lists all 561 and 70 collisions with scales.

Sensitivities:

| Panel | Real | Decoy median | Decoys ≤ real |
|---|---:|---:|---:|
| S02, 5% tolerance | 3.909% | 2.678% | 200/200 |
| S02, 15% tolerance | 12.230% | 9.552% | 200/200 |
| S02, type templates with ≥10 calls | 9.569% | 7.139% | 200/200 |
| S01, 5% tolerance | **6.017%** | **7.054%** | 18/200 |
| S01, 15% tolerance | 19.710% | 17.012% | 200/200 |
| S01, type templates with ≥10 calls | 9.969% | 8.411% | 184/200 |

S01's stricter 5% comparison goes in the opposite direction and does not support a general prefix-rich account. It is a sensitivity, not grounds to rescue either hypothesis.

## Interpretation

The data reject the frozen prefix-free prediction. The Pacific primary panel instead suggests **prefix nesting** in annotated type templates: longer calls retain ordered openings that resemble shorter types more than interval-permuted controls do. Dominica is less decisive and tolerance-sensitive. Shared rhythm construction, slow endings, tempo drift, catalogue clustering and annotator boundaries can all contribute. This test cannot distinguish them.

No individual coda, caller or recipient was identified. No whale is shown to recognise a prefix, predict an ending or use a code. The opposite direction was found only after scoring, so confirming prefix nesting requires a new frozen test on independently segmented repertoires, not a relabelling of this result.

## Frozen Mediterranean transfer of prefix richness

After the opposite direction was seen, a [second plan](../../experiments/prefix-rich-transfer-plan.md) froze prefix-rich and applied the same rule to S782M dialect/type templates not used to choose the lead. Coverage was 56 templates on three dialects and 479 ordered pairs.

**The lead failed transfer.** Only 10 collisions occurred: real **2.0877%**, decoy median **2.5052%**, decoy 95th percentile **3.5491%**. Real was 16.7% below the median and 150/200 decoys scored at least as high. All three support gates failed. Both informative dialect omissions also failed.

At 5% tolerance real was 0.4175% against 1.0438% for decoys. At 15%, real was 5.0104% against 4.1754%, but 44/200 decoys scored at least as high, so this sensitivity does not rescue the transfer. The ≥10-call type-template panel gave real and decoy median both 3.4749%.

Prefix richness is therefore **not a general cross-catalogue property**. It remains a Pacific template lead with weaker, tolerance-dependent Dominica support; Mediterranean gives no confirmation. Shared annotation and type-construction methods remain plausible reasons for differences among catalogues.

## Verification and corrections

Two implementation issues were corrected openly before publication:

1. The first decoy routine accidentally reused original pair gaps, making every null replicate identical to real. Correcting template lookup changed only the decoy distribution.
2. Independent review found that the scorer averaged the two middle scale ratios instead of using the frozen upper median, silently truncated mixed-click-count groups, omitted an eligible two-click type and reused full-repertoire permutations for clan omissions. These were corrected to the plan; mixed groups are now named and omitted decoys are regenerated from retained templates only.

The original sensitivity phrase “individual call templates” was imprecise. The implemented sensitivity uses **clan-type median templates from groups with at least ten calls**, not every call as a template. This wording correction is post hoc and does not enter any gate.

A second implementation independently rebuilt the templates, collisions and permutation distribution; see [independent arithmetic](../../experiments/prefix-code-results.md#independent-check).
