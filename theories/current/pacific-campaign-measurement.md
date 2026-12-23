# S02 timing precision varies by location-year

T-2077 · [#2077](https://github.com/DenisSergeevitch/whales2human/pull/2077) · @SeiOkami with OpenAI Codex · 23 December 2026 · exploratory, reused S02

[Plan](../../experiments/pacific-campaign-measurement-plan.md) · [Scorer and independent recount](../../experiments/README.md#s02-campaign-measurement-audit) · [S02](../../SOURCES.md#s02-pacific-codas)

**The catalogue has a strong location-year precision fingerprint within matched coda forms.** In 177 matched clan/type/click-count cells, 98 had larger between-block than within-block differences in the share of intervals exactly on a 1 ms grid, 50 tied and 29 were smaller. The median between-block difference was 0.375 of intervals, versus 0.0131 for date-to-date variation within blocks (28.53 times as large). Results were similar at finer grids: 0.359 versus 0.0568 at 0.1 ms and 0.296 versus 0.075 at 0.01 ms. The ratio stayed above one in every usable leave-one-location-out comparison (15 exclusions: 6.75–35.89, 3.48–7.16 and 3.17–4.34, respectively).

The table has 24,237 rows. After excluding 1,408 rows with missing required metadata or calls outside 3–10 clicks, 22,829 calls remain across 196 dates and 42 location-year blocks. The frozen match needs at least two dates in each of at least two blocks and yields 177 cells, 26 blocks and 574 cell-blocks. The `duration` field equals the exact Decimal sum of `ICI1..ICI(nclicks-1)` in all 22,829 eligible rows; none lacked a finite required numeric token. This verifies internal arithmetic, not an independent duration measurement.

The block is only a location-year proxy. Its precision pattern may reflect research team, annotation practice, source instrument, year, location, or a combination. The catalogue cannot distinguish these causes or recover the native audio clock. All S02 groups were already examined; this is not an independent replication. The source ledger reports no separate dataset license. We publish code and aggregate results only. The decisive next test is a blinded re-marking of source audio from multiple locations and years with the same annotators and clock calibration.

From the repository root, with the pinned S02 v2 CSV outside the checkout at `$D/S02/pacific_coda_data.csv`, Python 3.11+ standard library:

```sh
python3 -I experiments/pacific_campaign_measurement.py --input "$D/S02/pacific_coda_data.csv"
python3 -I experiments/pacific_campaign_measurement_check.py "$D/S02/pacific_coda_data.csv"
```

The scorer verifies SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. The independent Decimal recount agrees on the 22,829 eligible calls, 177 matched cells, 26 blocks, 574 cell-blocks, zero duration-sum residual, and all three median between/within comparisons.
