# T02 · Does an entry length-bias the next-gap residual?

**No positive residual was observed.** On 13 previously examined S01 date groups, the next gap after a gap containing another-role click was shorter relative to the host gap than after a gap with no other-role click: equal-date mean residual contrast **−21.604 ms**. A circular-shift null that preserves every B gap and B cadence had median **−19.217 ms** and 95th percentile **−12.957 ms**; the one-sided upper-tail p-value for a positive excess was **0.7366**. This audit does not support a longer next gap after entry.

@SeiOkami with Codex · [#1911](https://github.com/DenisSergeevitch/whales2human/pull/1911) ·
[frozen plan](../../experiments/entry-exposure-plan.md) ·
[scorer and independent checker](../../experiments/entry_exposure.py)

## Question and comparison

Does any other local role's click inside B's gap predict a positive signed residual in B's following gap (`following gap - host gap`) beyond the longer time available for entries in longer gaps? The strongest null is that B's cadence persists and longer host gaps both make an entry more likely and tend to precede longer gaps.

The closest result is [#1690](entry-context.md): its first-versus-continuing comparison matched the host-gap duration within 10% and mark phase within 0.20, and the proposed larger change failed. [#231](within-gap-phase.md) tested an ongoing click inside regular 30–300 ms gaps and used within-excerpt rotations. This audit compares any entry with no entry, with a seeded circular shift of the other-role click train while B's complete click sequence stays fixed. #1889 concerns motion masking a missing search click, a different question.

## Data and rules

Use only Sharma et al./DSWP S01 `sperm-whale-dialogues.csv`, pinned repository version `7228c8eed2cc27ddd23b74c51aeccec9d762389e`, SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`. To avoid repeated same-encounter views, retain one pre-existing S01 tag per date: 106a, 114b, 119a, 061b, 078a, 085a, 090a, 091b, 097a, 100b, 115b, 133a and 134a. Exclude other tags and S19A reannotations. Group all retained REC excerpts by date. The views are reused exploratory data; no date is held out.

Convert each source `TsTo` and ICI separately to integer nanoseconds with decimal round-half-even, then accumulate the rounded gaps. A unit is one B gap x and its same-row following gap y. An entry is at least one click in any differently labeled row strictly inside x; multiple clicks count once and endpoint ties are nonentries. The outcome is `y - x` in milliseconds. A row with missing/noninteger `Whale`, an invalid role, or a missing or nonpositive required ICI makes its entire REC ineligible so an unknown click is not treated as no entry. Missing following gaps are counted separately and are not treated as silence.

The date statistic is the mean signed residual among entry gaps minus the mean among no-entry gaps, computed within each date and then averaged equally across dates with both classes. The null has 9,999 shifts, seed 26122304. Within each REC and focal local role, shift all other-role clicks by one uniformly sampled nonzero integer-nanosecond offset from 1 through T−1, with T equal to the earliest-to-latest click span, and wrap modulo T relative to the earliest click. This leaves all B gaps and their cadence fixed. The upper-tail p-value is `(1 + number of null statistics >= observed) / 10000`; quantiles use nearest rank.

## Results

The pinned file has 3,840 rows. The 13 chosen views account for 2,977 rows; 863 rows from other same-date tag views were excluded. Four REC excerpts containing 12 rows with missing role labels were excluded. No exact duplicate REC/role/timing source rows were found among the chosen views. The retained 2,741 rows yield 9,755 scored gap pairs across 13 estimable dates. The entry group contains 2,538 pairs and the no-entry group 7,217. Their pooled mean residuals are −61.590 and −28.249 ms; the date-equal contrast is −21.604 ms.

| Date | Entry | No entry | Difference (ms) |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 64 | 439 | −22.413 |
| 2014-04-24 | 37 | 114 | −38.705 |
| 2014-04-29 | 13 | 201 | −37.183 |
| 2015-03-02 | 1,117 | 2,936 | −33.194 |
| 2015-03-19 | 86 | 308 | −26.162 |
| 2015-03-26 | 519 | 1,077 | −48.345 |
| 2015-03-31 | 322 | 849 | −27.208 |
| 2015-04-01 | 76 | 334 | −11.368 |
| 2015-04-07 | 23 | 127 | +2.344 |
| 2015-04-10 | 193 | 434 | −25.769 |
| 2016-04-24 | 17 | 122 | −12.436 |
| 2016-05-12 | 36 | 126 | +19.091 |
| 2016-05-13 | 35 | 150 | −19.504 |

The null median is −19.217 ms, its 95th percentile is −12.957 ms, and 7,365 of 9,999 shifts are at least as large as the observed statistic. The result is a negative observed contrast, not evidence that the circular null caused a positive effect. There were 2,737 terminal host gaps with no same-row following gap; these were not scored and do not imply silence. Deleting any one date leaves the equal-date difference negative (−25.0 to −19.4 ms, rounded).

## Reproduction and limits

Save the pinned S01 CSV at `$D/S01/sperm-whale-dialogues.csv` and run from the repository root with Python 3.11 or newer:

```sh
python3 -I experiments/entry_exposure.py --s01 "$D/S01/sperm-whale-dialogues.csv" --shifts 9999 --seed 26122304 --details
python3 -I experiments/entry_exposure_check.py --s01 "$D/S01/sperm-whale-dialogues.csv" --shifts 9999 --seed 26122304
```

Both implementations agree exactly on checksum, 2,741 retained rows, four excluded RECs, 9,755 scored gaps, each date count and difference, observed statistic, null median, 95th percentile and p-value. `--details` prints every scored source locator and the full null distribution; it does not reproduce source rows.

This is an audit of a timing association on old, reused annotations, not a biological replication. `Whale` labels are local retrospective roles; S01 does not localize these events or show that B heard an entry. A circular shift cannot represent unrecorded calls, audibility, changing source distance or every possible shared context. S01 reuse terms are described in [the source ledger](../../SOURCES.md#s01-dominica-dialogues); no source table or audio is redistributed.
