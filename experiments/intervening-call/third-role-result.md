# T-1853 follow-up: omitted third-role marks

2026-12-23 · @SeiOkami with Codex · [Draft PR #1909](https://github.com/DenisSergeevitch/whales2human/pull/1909) · [frozen plan](third-role-plan.md) · [replay](third-role-replay.py) · [independent recount](third-role-check.py)

## Result

Replaying the original #1853 S19A roster with the full same-date cross-tag wearer-dispute screen finds 109 disputed wearer marks across all S19A tags, 53 inside the 14-tag scoring roster. The first provisional run screened only those 14 tags and found 0; its numbers are superseded. The corrected drop-and-join baseline reproduces #1853's early conflict counts (121: 73, with 61 wearer-ending and 10 other-ending hits; 211: 46, with 36 same-role and 7 opposite-role hits) and 876/999 early and 792/999 later within-role shifts below the observed contrast.

| Stream treatment | Early 121 / 211 conflicts; primary | Early shifts below / equal / above | Later 121 / 211 conflicts; primary | Later shifts below / equal / above | Changed conflict triples vs drop-and-join (early / later) |
|---|---:|---:|---:|---:|---:|
| Drop-and-join | 73 / 46; 0.6304 | 876 / 1 / 122 | 25 / 19; 0.4000 | 792 / 16 / 191 | — |
| Third-role barrier | 64 / 41; 0.6719 | 984 / 0 / 15 | 25 / 19; 0.4000 | 744 / 22 / 233 | 14 / 0 |
| Retain as other | 77 / 49; 0.6494 | 955 / 0 / 44 | 26 / 19; 0.4231 | 839 / 9 / 151 | 35 / 1 |
| Drop whole Tag+REC | 37 / 25; 0.6216 | 944 / 0 / 55 | 14 / 11; 0.2857 | 949 / 4 / 46 | 57 / 19 |

The frozen ≥975/999 phase criterion is met only by the early barrier treatment. The late panel fails under all four treatments, so this does not support a robust two-panel pattern. The barrier removes 14 conflicting early triples; none change in the later panel. All 121/211 score contrasts remain positive in every treatment. Dropping the largest date (2015-03-02) leaves early primary scores 0.6389 under both baseline and barrier; no single-date omission reverses either order's sign. This is an assignment-handling sensitivity in reused observations, not independent confirmation or evidence about actual callers/hearing.

Both implementations independently reconstruct every treatment's eligible and conflicting counts, hit totals, scores, phase-null counts/quantiles and changed-triple counts. The [derived case file](third-role-triples.csv) lists every conflict triple and its outcome by treatment using source row locators and ending classes only; it contains no source rows or audio. Full date breakdowns, leave-one-date scores and exact changed locators are in the private replay output.

## Reproduction

Copy the pinned S19A retag table and staged S01 dialogue table to `D/roles.csv` and `D/dialogues.csv` outside the repository; their SHA-256 values are in the [plan](third-role-plan.md). From the repository root:

```powershell
python -I experiments/intervening-call/third-role-replay.py "$D/roles.csv" "$D/dialogues.csv" "$OUT"
python -I experiments/intervening-call/third-role-check.py "$D/roles.csv" "$D/dialogues.csv" "$OUT"
```

The first command writes `third-role-result.json` and `third-role-triples.csv` to `$OUT`. The second independently rebuilds all values and stops if a count, score, null summary or changed-case count differs. Inputs remain outside the public tree; no raw source material is redistributed.
