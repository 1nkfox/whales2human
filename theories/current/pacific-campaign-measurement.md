# S02 timing precision varies by location-year

T-2077 · [#2077](https://github.com/DenisSergeevitch/whales2human/pull/2077) · @SeiOkami with OpenAI Codex · 23 December 2026 · exploratory, reused S02

[Plan](../../experiments/pacific-campaign-measurement-plan.md) · [Scorer and independent recount](../../experiments/README.md#s02-campaign-measurement-audit) · [S02](../../SOURCES.md#s02-pacific-codas)

**The catalogue has a location-year precision fingerprint within matched coda forms.** In 177 matched clan/type/click-count cells, 98 had larger between-block than within-block differences in the share of intervals exactly on a 1 ms grid, 50 tied and 29 were smaller. At 0.1 ms and 0.01 ms, the counts were 106 larger, 40 tied and 31 smaller at each grid.

Within each cell, we average the absolute differences across pairs of location-year means and pool absolute date-pair differences within location-years for the comparison. The planned ratio takes the median of the resulting cell ratios after excluding zero within-block denominators. The median difference uses all 177 cells. The initial report instead divided the median between-block difference by the median within-block difference. [Review](https://github.com/DenisSergeevitch/whales2human/pull/2077#pullrequestreview-6478897247)

| Grid | Median cell difference (between minus within) | Median cell ratio (nonzero within) | Median between / median within | Ratio of medians, originally reported |
| --- | ---: | ---: | ---: | ---: |
| 1 ms | 0.2388 | 5.40× (103 cells) | 0.3750 / 0.01314 | 28.53× |
| 0.1 ms | 0.2222 | 4.20× (125 cells) | 0.3593 / 0.05682 | 6.32× |
| 0.01 ms | 0.1238 | 2.30× (126 cells) | 0.2963 / 0.07500 | 3.95× |

In leave-one-location-out comparisons, the median cell ratios range from 4.33–13.96, 3.00–17.50 and 2.03–12.36 across all 16 omissions. The ratio of medians is defined for 15 omissions at each grid. Omitting `GAL` makes the median within-block difference zero, though individual denominators remain nonzero in 15, 17 and 24 cells, respectively. The first implementation used the upper middle value for even-sized sets. Averaging the two middle values gives ratio-of-medians ranges of 7.20–35.89, 3.38–7.17 and 3.17–4.34, compared with the original 6.75–35.89, 3.48–7.16 and 3.17–4.34. Omitting `CHL_N` produces the minima at 1 ms and 0.1 ms under both conventions.

The table has 24,237 rows. After excluding 1,408 rows with missing required metadata or calls outside 3–10 clicks, 22,829 calls remain across 196 dates and 42 location-year blocks. The frozen match needs at least two dates in each of at least two blocks and yields 177 cells, 26 blocks and 574 cell-blocks. The `duration` field equals the exact Decimal sum of `ICI1..ICI(nclicks-1)` in all 22,829 eligible rows; none lacked a finite required numeric token. This verifies internal arithmetic, not an independent duration measurement.

The block is only a location-year proxy. Its precision pattern may reflect research team, annotation practice, source instrument, year, location, or a combination. The catalogue cannot distinguish these causes or recover the native audio clock. All S02 groups were already examined; this is not an independent replication. The source ledger reports no separate dataset license. We publish code and aggregate results only. The decisive next test is a blinded re-marking of source audio from multiple locations and years with the same annotators and clock calibration.

From the repository root, with the pinned S02 v2 CSV outside the checkout at `$D/S02/pacific_coda_data.csv`, Python 3.11+ standard library:

```sh
python3 -I experiments/pacific_campaign_measurement.py --input "$D/S02/pacific_coda_data.csv"
python3 -I experiments/pacific_campaign_measurement_check.py "$D/S02/pacific_coda_data.csv"
```

Both programs verify SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. The independent Decimal recount agrees on the 22,829 eligible calls, 177 matched cells, 26 blocks, 574 cell-blocks, zero duration-sum residual, and every reported full-sample and leave-one-location-out comparison.
