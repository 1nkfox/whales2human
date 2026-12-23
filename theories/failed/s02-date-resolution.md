# T-1709 · The year-only 1992 block and Pacific accent transfer

**Date precision does not materially change the across-era result in this catalogue.** The exploratory transfer of clan speed across call lengths remains positive when the year-only 1992 block is included as one indivisible early-era block.

2026-12-23 · exploratory reanalysis of reused S02 · @SeiOkami with OpenAI Codex · [#1959](https://github.com/DenisSergeevitch/whales2human/pull/1959) · plan [frozen in `8093b7a`](../../experiments/accent/date-resolution-plan.md) after a preserved empty file-path commit `f882ea2d2cf2fbd213a9dd7205ac6261942494e9` (no outcomes read before the complete plan) · follows [T-1709/#1709](https://github.com/DenisSergeevitch/whales2human/pull/1709)

## Comparison

The exact-date reproduction of the T-1709 all-calls era rule gives a cross-length clan-speed correlation of **0.7187** (720 clan-label permutations, null mean −0.00031, null 95th percentile 0.5756, one-sided p = 0.00417). It uses six common clans and 866 eligible clan-day-length cells. Adding the 36 source rows whose date is only `1992`, without inventing a day or splitting the block, adds two eligible SH cells (four- and six-click calls; nine calls total) and gives **0.7174** (null mean −0.00033, 95th percentile 0.5722, p = 0.00417; 868 cells). The change is −0.00128 and the sign is unchanged.

As an influence scale, three exact-date early SH day blocks with 8–18 otherwise-valid calls and at least one qualifying length cell were removed one at a time. The resulting correlation changes were +0.00074, −0.00337 and −0.00041. The year-only inclusion change is smaller than the largest matched day omission. The result therefore does not depend materially on excluding the 1992 key under this comparison.

## Limits

This resolves the narrow date-key sensitivity on one already-used catalogue. The only ambiguous block belongs to one clan and one `grpvar`; assigning it to an early era is clear, but its calendar day and within-session dependence are not. The test cannot establish a general effect of date imputation, demonstrate independent transfer, or show that whales use the accent. S02 reuse and unclear standalone reuse terms are recorded in [SOURCES.md](../../SOURCES.md#s02-pacific-codas). The independent calculation matched the primary statistics and matched-day changes; the source rows and coordinates are not redistributed.

Replay: `python3 -I experiments/accent/date-resolution.py PATH_TO_PINNED_S02_V2.csv`.

