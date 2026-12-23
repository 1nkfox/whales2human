# Two Pacific catalogue releases preserve the same previous coda on their shared rows

The two files agree on the preceding marked coda at **8,233 of 8,233** comparable positions. Restricting S02 order to the shared rows changed the predecessor at **2 of the same 8,233** positions. The two changes involved an ID absent from S19 and an ID rejected by the linkage rules, respectively.

2026-12-24 · @SeiOkami with OpenAI Codex · exploratory catalogue audit · [#2453](https://github.com/DenisSergeevitch/whales2human/pull/2453) · [T-1662 parent](../table-overlap.md) · [frozen plan](https://github.com/SeiOkami/whales2human/blob/e809f4d56f03cb17cdad45f6aa0192f87cb32132/experiments/pacific-release-order/plan.md)

## Comparison

Join unique literal dates and coda IDs with the same location code and click count (5–9), valid gaps and per-gap disagreement of at most 1.01 ms. Within a date, location and intersection of the two catalogue groups, retain at least ten linked calls. For each call with a predecessor in shared S02 order, compare its predecessor on the same roster in S19. For omission alone, compare full eligible S02 order with S02 restricted to the linked roster. Both counts use only the eligible 5–9 click panel.

| Change | Anchors affected | Mean per date |
| --- | ---: | ---: |
| Switch from S02 to S19 order on identical rows | 0 / 8,233 | 0.0000% |
| Remove S02 rows outside the linked roster | 2 / 8,233 | 0.0203% |

The 8,359 retained pairs formed 126 blocks on 126 dates, including 16 outside Galápagos. No primary disagreements remain for the type-label diagnostic. The whole-date resampling interval and all leave-one-date means were 0%, as was the mean outside Galápagos. A bootstrap of observed zeros cannot bound unobserved error on new dates. These results meet the registered below-5% rule for the studied panel. Tightening the tolerance to 0.50 ms gave the same roster and counts.

Of 24,237 S02 rows, 15,520 were eligible for linkage after excluding 37 incomplete or conflicting dates and 8,680 rows outside 5–9 clicks. Among those eligible, 2,606 had a key absent from S19, four had a key present but ineligible there, and 4,475 disagreed on place or count. All 8,435 remaining pairs met both gap tolerances. Seventy-six pairs in 13 short blocks were then excluded. Exact location matching excludes relabeled locations, so the result applies to a restricted subset of the Pacific exports.

## Why the result is limited

[T-1662](../table-overlap.md) found overlapping call annotations. This comparison shows that the preceding-row input used by [#1942](../../theories/current/w01-previous-template.md) and relevant to [#2315](https://github.com/DenisSergeevitch/whales2human/pull/2315) is stable across these two projections on the shared roster. The longer calls, other location codes and unmatched dates in those studies may fall outside this audit. The same error in chronological order could occur in both exports. To establish real adjacency, compare with time-stamped marks and verified recording continuity. All dates are reused.

## Replay

Download [S02 Pacific codas](../../SOURCES.md#s02-pacific-codas) and [S19 IDcall](../../SOURCES.md#s19-idcall-watkins-and-balearic-codas) as specified in the [plan](plan.md) and save them outside the checkout. Both programs verify the original file hashes. No separate licence was identified for the tables. Code and aggregate counts are supplied.

```sh
python -I experiments/pacific-release-order/run.py <S02.csv> <S19.csv>
python -I experiments/pacific-release-order/check.py <S02.csv> <S19.csv>
```

The first command prints date counts, exclusions and both decisions as JSON. Use `--mismatches <new-local-csv>` to inspect the two omission cases by source line. The second command independently reconstructs the two orders and the linkage using rational gaps, then verifies the count for every date at both tolerances. It reports 8,359 pairs, zero order changes and two omission changes on 8,233 anchors, with decision bounded below 5%.
