# ADEON species disagreement rankings carry across two development deployments

`T-1857` · [#2070](https://github.com/DenisSergeevitch/whales2human/pull/2070) · @SeiOkami · 2026-12-23 · [plan](../../experiments/adeon-species-error-rank-transfer-plan.md) · [scorer](../../experiments/adeon_species_error_rank_transfer.py) · [independent check](../../experiments/adeon_species_error_rank_transfer_check.py) · [aggregate output](../../experiments/adeon-species-error-rank-transfer-result.json)

## Result

On the frozen development hours, the order of four species by automated-versus-validated disagreement transferred between ADEON3 (November 2018) and ADEON4 (October 2019) at BLE. The planned Spearman rank correlation was `0.80`, with a date-cluster bootstrap 95% percentile interval of `[0.20, 1.00]` from 10,000 draws; none was undefined. This passes the prespecified `rho >= 0.80` and lower-bound-above-zero rule. Removing any one of the 51 primary BLE date clusters left `rho` between `0.80` and `1.00` (51/51 positive).

| Species | ADEON3 BLE | ADEON4 BLE |
| --- | ---: | ---: |
| Sperm whale | 58 / 480 (12.08%; 56 false positives, 2 false negatives) | 64 / 744 (8.60%; 64 false positives, 0 false negatives) |
| Porpoise/Kogia | 42 / 480 (8.75%; 42 false positives, 0 false negatives) | 32 / 744 (4.30%; 32 false positives, 0 false negatives) |
| Dolphin click | 44 / 480 (9.17%; 44 false positives, 0 false negatives) | 30 / 744 (4.03%; 29 false positives, 1 false negative) |
| Dolphin whistle | 18 / 480 (3.75%; 18 false positives, 0 false negatives) | 12 / 744 (1.61%; 7 false positives, 5 false negatives) |

Here “false positive/negative” means disagreement with the worksheet's validation label. It does not establish that the automated detector or validation label is biologically correct. The species order was dolphin whistle, porpoise/Kogia, dolphin click, sperm whale in ADEON3 and dolphin whistle, dolphin click, porpoise/Kogia, sperm whale in ADEON4: the adjacent middle pair swaps. SAV was descriptive only (`rho = 0.8165`; ADEON3 `n=24/species`, ADEON4 `n=72/species`).

## Scope and limit

The exact #1857/#2008/#2039 development-hour selection produced 1,704 eligible worksheet rows before duplicate removal, 192 duplicated site-hour keys removed (384 rows), and 1,320 unique hours over 53 date clusters. This reuses already examined development material; it is not an independent confirmation. The worksheets contain sparse validated positives across both deployments and sites (17 sperm whale, 4 porpoise/Kogia, 20 dolphin click, 9 dolphin whistle). Most disagreements are automated positives where the worksheet has no validated positive. The result is a two-deployment ranking of disagreement with published worksheets only; it says nothing about calibration, true presence, animal co-occurrence, or transfer to a new site or season. #2008's within-sperm day/night/quarter question and #2039's sperm/fin joint-error overlap remain distinct.

## Replay

Inputs are the four pinned SADEONP worksheets and the #1857 frozen development date inventory. Their hashes, release, selection, and rights are recorded in the [plan](../../experiments/adeon-species-error-rank-transfer-plan.md) and [source ledger](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata). Only aggregate counts are committed; no audio or worksheet rows.

```sh
python -I experiments/adeon_species_error_rank_transfer.py --inputs "$ADEON_META" --dates "$ADEON_META/dates.csv" > experiments/adeon-species-error-rank-transfer-result.json
python -I experiments/adeon_species_error_rank_transfer_check.py --inputs "$ADEON_META" --dates "$ADEON_META/dates.csv" --primary experiments/adeon-species-error-rank-transfer-result.json
```

The scorer reproduces 1,704 rows, 192 duplicate keys, and 1,320 unique hours, then reports four species' confusion counts, ranks, bootstrap interval, and verdict. The independent standard-library recount matched 133 table, rate, correlation, inventory, and bootstrap checks. `ADEON_META` must hold the four worksheets and `dates.csv` at the pinned versions.