# T02 follow-up: omitted third-role marks

2026-12-23 · @SeiOkami with Codex · [Draft PR #1909](https://github.com/DenisSergeevitch/whales2human/pull/1909) · [frozen plan](third-role-plan.md) · [replay](third-role-replay.py) · [independent recount](third-role-check.py)

## Result

Replaying the original #1853 S19A roster with the full same-date cross-tag wearer-dispute screen finds 109 disputed wearer marks across all S19A tags, 53 inside the 14-tag scoring roster. The first provisional run screened only those 14 tags and found 0; its numbers are superseded. The corrected drop-and-join baseline reproduces #1853's early conflict counts (121: 73, with 61 wearer-ending and 10 other-ending hits; 211: 46, with 36 same-role and 7 opposite-role hits) and 876/999 early and 792/999 later within-role shifts below the observed contrast.

| Stream treatment | Early 121 / 211 conflicts; primary | Early shifts below / equal / above | Later 121 / 211 conflicts; primary | Later shifts below / equal / above | Changed conflict triples vs drop-and-join (early / later) |
|---|---:|---:|---:|---:|---:|
| Drop-and-join | 73 / 46; 0.6304 | 876 / 1 / 122 | 25 / 19; 0.4000 | 792 / 16 / 191 | — |
| Third-role barrier | 64 / 41; 0.6719 | 984 / 0 / 15 | 25 / 19; 0.4000 | 744 / 22 / 233 | 14 / 0 |
| Retain as other | 77 / 49; 0.6494 | 955 / 0 / 44 | 26 / 19; 0.4231 | 839 / 9 / 151 | 35 / 1 |
| Drop whole Tag+REC | 37 / 25; 0.6216 | 944 / 0 / 55 | 14 / 11; 0.2857 | 949 / 4 / 46 | 57 / 19 |

The frozen ≥975/999 phase criterion is met only by the early barrier treatment. All 14 early conflict triples removed by the barrier are from 2015-03-02: the date's combined 121/211 conflict count falls from 67 to 53. No later conflict triple changes. The early 984/999 phase standing is therefore concentrated in one encounter; omitting 2015-03-02 leaves early primary scores 0.6389 under both baseline and barrier. The late panel fails under all four treatments, so the result does not support a robust two-panel pattern. All 121/211 score contrasts remain positive in every treatment. This is an assignment-handling sensitivity in reused observations, not independent confirmation or evidence about actual callers/hearing.

| Panel date | Baseline 121 score numerator / conflicts | Barrier 121 numerator / conflicts | Baseline 211 numerator / conflicts | Barrier 211 numerator / conflicts |
|---|---:|---:|---:|---:|
| Early · 2014-04-16 | 3/6 | 3/6 | 4/4 | 4/4 |
| Early · 2014-04-24 | −1/1 | −1/1 | 0/0 | 0/0 |
| Early · 2014-04-29 | 1/1 | 1/1 | 0/0 | 0/0 |
| Early · 2015-03-02 | 28/37 | 20/28 | 16/30 | 15/25 |
| Early · 2015-03-19 | 2/4 | 2/4 | 0/2 | 0/2 |
| Early · 2015-03-26 | 11/17 | 11/17 | 5/6 | 5/6 |
| Early · 2015-03-31 | 7/7 | 7/7 | 4/4 | 4/4 |
| Late · 2015-04-01 | 0/4 | 0/4 | 3/7 | 3/7 |
| Late · 2015-04-07 | 0/4 | 0/4 | 0/0 | 0/0 |
| Late · 2015-04-10 | 5/12 | 5/12 | 8/8 | 8/8 |
| Late · 2016-04-12 | 1/1 | 1/1 | 0/0 | 0/0 |
| Late · 2016-05-12 | 1/1 | 1/1 | 1/1 | 1/1 |
| Late · 2016-05-13 | 3/3 | 3/3 | 1/3 | 1/3 |

The frozen plan initially admitted phase-null streams with no timing-eligible triple. Their superseded shifts below/equal/above were early baseline 884/2/113, barrier 985/0/14, retain-as-other 951/0/48 and whole-block drop 931/1/67; later baseline 808/21/170, barrier 762/23/214, retain-as-other 830/8/161 and whole-block drop 940/9/50. Restricting the null to streams with at least one common-clock-eligible candidate (as #1853 does) gives the final table above. Observed scores and conflict counts did not change. Both sets are retained here to make the scoring correction auditable.

Both implementations independently reconstruct every treatment's eligible and conflicting counts, hit totals, scores, phase-null counts/quantiles and changed-triple counts. The [derived case file](third-role-triples.csv) lists every conflict triple and its outcome by treatment using source row locators and ending classes only; it contains no source rows or audio. Exact changed locators and remaining treatment date summaries are in the private replay output.

## Reproduction

Copy the pinned S19A retag table and staged S01 dialogue table to `D/roles.csv` and `D/dialogues.csv` outside the repository; their SHA-256 values are in the [plan](third-role-plan.md). From the repository root:

```powershell
python -I experiments/intervening-call/third-role-replay.py "$D/roles.csv" "$D/dialogues.csv" "$OUT"
python -I experiments/intervening-call/third-role-check.py "$D/roles.csv" "$D/dialogues.csv" "$OUT"
```

The first command writes `third-role-result.json` and `third-role-triples.csv` to `$OUT`. The second independently rebuilds all values and stops if a count, score, null summary or changed-case count differs. Inputs remain outside the public tree; no raw source material is redistributed.
