# S02 same-date near-collisions

T-2020 · [#2020](https://github.com/DenisSergeevitch/whales2human/pull/2020) · @SeiOkami with OpenAI Codex · 2026-12-23

## Question

Do same-date S02 codas share near-identical interval vectors more often than expected from the catalogue's observed vectors, forms, lengths and durations? A near-collision means every corresponding ICI is within 2 ms. It does not establish that either entry is a copy, a false mark or an annotation error.

## Exploratory result

The frozen plan conditions on clan, supplied `coda_type`, click count and a 0.01 s bin of summed ICI duration. In S02 v2, 3,529 near-collision pairs among 62,268 within-date eligible pairs gave a rate of 5.667%. Across 9,999 panel-wise date-label permutations that preserve every vector and each panel's date counts, the mean was 3.554% (exact expectation 3.554%; null range 3.305% to 3.830%, seed 5601). The excess was 2.114 percentage points, and none of 9,999 randomized rates reached the observed rate (`p = 0.0001`, the minimum reportable value).

There were 1,225 supported conditioning panels over 184 dates. The excess remained positive after omitting every date; exact leave-one-date-out excesses ranged from 1.626 to 4.703 percentage points. One date, 1992-09-11, contained 884 of the 3,529 near-collision pairs (25.1%) among 1,305 eligible pairs; omitting it left an excess of 1.626 points. This is exploratory and date-composition sensitive.

After the primary score, a precision sensitivity added the maximum printed decimal places across each row's used ICIs to the panel key as `<=3` or `>3` (trailing zeros count), retaining the 2 ms threshold. The low-precision class gave 3,433/56,801 = 6.044% vs a 4.488% Monte Carlo mean (exact expectation 4.487%) (`p = 0.0001`); the high-precision class gave 45/2,989 = 1.506% vs 0.954% (`p = 0.0008`). Mixed-precision pairs are omitted by this added key, so these class denominators do not sum to the primary denominator. This post-hoc split shows the primary rate depends strongly on printed precision class, though both classes remain above their own date-shuffle means.

The source has 1–7 and 9 decimal places among admitted ICI strings. Across 195 dates with valid labels and intervals, modal precision is 3 digits on 106, 7 on 51, 6 on 17, 5 on 14 and 9 on 7 dates. On 1992-09-11, the largest collision date, 94 admitted rows have 2 digits and 168 have 3. At 3 digits, a 2 ms tolerance spans about two 1 ms rounding steps; for 5–9 digits it spans 200 to 2,000,000 steps. `loc` is not part of the primary key: one qualifying panel on 2000-08-24 spans two `loc` values. The permutations preserve the date label and panel date counts, not `loc` composition, so this is not a location-adjusted test.

## Limits and next test

The result is a within-catalogue concentration of similar vectors, not evidence that the rows are true duplicates or that a low-precision observer created them. Printed precision varies by date and the primary excess is much larger in the `<=3` class. S02 has no observer field or independent source truth, so the sensitivity cannot tell whether coarser printed timing, real repeated performances or another date-linked catalogue process explains the pattern. The date key ignores `loc`, and the test does not establish location-adjusted excess. The 2 ms candidate-pair count is not directly comparable with #1844's count of later rows flagged by a first-retained screen.

The next decisive test needs the original annotations or recordings with independent row-to-source provenance, ideally including annotation precision and observer identity. Until then, use the result only as a warning that same-date S02 near-matches exceed a form- and duration-conditioned date-shuffle baseline.

## Reproduction

Plan: [frozen selection and comparison](../../experiments/s02-duplicate-collision-plan.md). Replay and independent checker: [experiment commands](../../experiments/README.md#t-2020--s02-same-date-near-collisions-conditional-on-form-and-duration). Closest work: [T-1844 corpus hygiene](../../tools/corpus-hygiene.md) and [T-1662 table overlap](../../experiments/table-overlap.md). Source: [S02 Pacific codas](../../SOURCES.md#s02-pacific-codas).\n