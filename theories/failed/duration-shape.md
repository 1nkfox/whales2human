# T02 · Is coda duration a reliable clue to caller identity?

2026-12-22 · @Nafarion with OpenAI Codex · [#1360](https://github.com/DenisSergeevitch/whales2human/pull/1360) · [Plan and later diagnostic](../../experiments/duration-shape/plan.md)

**The 5R1 duration result reproduces but depends on the calls available for testing.** The planned robustness check failed. Too few peers share dates for a decision on matched recording conditions. On longer calls, the advantage of the last five clicks failed to survive removal of average log pace.

These are retrospective catalogue matches conditional on a known completed type and roster. We already knew the [#1275](../current/caller-by-type.md) review scores, the [#1287](rhythm-roles.md) raw window scores and the [#1304](https://github.com/DenisSergeevitch/whales2human/pull/1304) 7i checks. This extends those analyses on the same observations. No biological replication, recipient or recognition claim.

## Duration among peers

Reused [Sharma et al. 2024, S01](../../SOURCES.md#s01-dominica-dialogues), with fieldwork and original annotation by Gero and DSWP. Use the [original screen](../current/caller-by-type.md) through duplicate removal (1,508 calls from 2005–10). Keep 5R1 names on at least two dates, then require a competitor of the same unit and historical age class. This leaves 171 of 248 roster calls. [#27 labels](../../experiments/role_from_voice.py) from [Gero](../../SOURCES.md#s27g-gero-thesis) and [Konrad](../../SOURCES.md#s27k-konrad-thesis) are broad era labels. Age on each recording day is uncertain.

For each candidate average features within training date then equally across dates. Hold out the entire test date for both candidates. Choose the nearest Euclidean template, splitting ties within 1e−10. Full uses log intervals, duration uses the log of their sum and shape subtracts each call's mean log interval. Average hits within ID-day, then days per ID, IDs per pair and pairs equally. Each pair has a 50% guessing baseline.

| IDs | Calls | Common dates | Full | Duration | Shape |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5560 / 5563 | 59 | 0 | 46.02% | 60.91% | 41.55% |
| 5979 / 5987 | 56 | 1 | 38.46% | 59.27% | 45.59% |
| 6035 / 6058 | 56 | 2 | 49.20% | 51.06% | 45.73% |
| Balanced | 171 | | 44.56% | 57.08% | 44.29% |

Duration got 109/171 unweighted. Deleting each pair left 55.16–60.09%. Rebuilding after removing each date left 49.77–63.49% across 24 screens. Removing 2010-02-11 left two pairs and 86 calls, below the required positive gain over guessing. This changes the roster too. It does not prove any single day caused the advantage.

| Reference restriction | Calls / pairs | Full | Duration | Shape |
| --- | ---: | ---: | ---: | ---: |
| Both test and reference dates shared | 36 / 1 | 57.20% | 53.33% | 65.45% |
| Only reference dates shared | 87 / 2 | 62.00% | 59.36% | 61.21% |
| Test year excluded | 112 / 2 | 40.78% | 57.59% | 39.27% |
| Only earlier dates | 83 / 3 | 51.38% | 43.49% | 46.77% |

Only 6035 and 6058 share two dates (2010-02-01 and 11). Using each date to predict the other gave 18/36 duration hits vs 22/36 shape hits. CSV row 3454 (header 1) was assigned to 6035 by duration and correctly to 6058 by shape. We required 20 calls, two pairs and at least 55% balanced duration with gains over shape and guessing in each pair. **Insufficient pairs.** The middle pair shared only 2008-05-03. The year comparison excludes 45 calls for a pair with just one test ID. The initial diagnostic count included those 45 while its score excluded them. Both now use the same 112 calls.

**Same targets after scoring.** Recalculate the original duration score on each eligible subset. On the same 83 calls the reference change went from 42.70% to 43.49%. The drop from 57.08% is largely selection. Matching references moved 62.95% to 53.33% on 36 calls and 54.12% to 59.36% on 87. Neither comparison isolates an intrinsic individual tempo.

## Does the closing advantage survive centering?

Reuse [#1287](rhythm-roles.md)'s 138 calls from nine IDs across 20 dates. Use each four-gap window's own center and duration. Balance IDs within type then types equally. [#859](six-edges.md) compared similarity to earlier five-click calls, a different target. The two windows overlap for 6i through 8i.

| Type | Calls | Raw opening → closing | Duration opening → closing | Centered opening → closing |
| --- | ---: | ---: | ---: | ---: |
| 6i | 44 | 56.45 → 55.06 | 46.03 → 54.37 | 54.65 → 44.17 |
| 7i | 37 | 38.79 → 72.73 | 76.29 → 47.95 | 32.25 → 26.97 |
| 8i | 32 | 43.33 → 52.72 | 40.00 → 62.50 | 9.33 → 35.28 |
| 9i | 25 | 48.02 → 49.60 | 45.63 → 44.84 | 40.48 → 12.30 |
| Balanced % | 138 | 46.65 → 57.53 | 51.99 → 52.42 | 34.18 → 29.68 |

The centered difference was −4.50 points, positive for one type. We required +5 and three types. Excluding 7i gave 34.82% → 30.58%. Restricting to unit peers gave 49.05% → 48.17% on 122 calls. Across 23 input-date omissions retaining all four types the difference ranged from −11.97 to +2.96 points. Only 20 dates contributed scored calls. Centering removes a scale component and changes the distance measure. Duration by itself did not reproduce the raw closing advantage.

Next collect independently localized peers across multiple shared dates. Freeze the test roster, require balanced reference coverage and compare duration and shape on identical future calls. Treat 8i as an exploratory exception.

## Replay

Python 3.12 standard library and curl. The scripts check the [pinned hash](../../experiments/inputs.sha256). No manual assignments or redistributed data. Separate catalogue reuse terms unclear.

```sh
D=$(mktemp -d)
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/DominicaCodas.csv"
python3 -I experiments/duration-shape/run.py "$D/DominicaCodas.csv" > "$D/scores"
python3 -I experiments/duration-shape/check.py "$D/DominicaCodas.csv" "$D/scores"
```

[Scorer](../../experiments/duration-shape/run.py) prints case label, source row, date, true ID and choices in full, duration, shape order (opening then closing for long calls). The 171-call result starts .445604 .570783 .442874. Codex wrote both scripts. The [separate recount](../../experiments/duration-shape/check.py) rebuilds the specified pairs, dates and predictions using Decimal logs and independent weighting. Expect 794 case rows including repeated comparisons, agreement on all choices, then subset scores. Date deletions are sensitivity checks in the main script only.
