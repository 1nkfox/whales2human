# T-1917 · The previous dive did not beat the five-click forecast

**The last completed dive was a weaker forecast of the caller’s next long stay than the first five clicks or its earlier descent.** The sound and movement models did not separate here: they got 38 and 39 of 41 cases right. An equal-date comparison favored the sound by 23.3 percentage points over the previous-dive rule, but its exact two-sided sign-flip p was .125. This is inconclusive, exploratory evidence from the same recordings as W02.

## What was compared

W02 used the first eligible wearer call of each excursion on seven Dominica dates. Its published outcome is `away` if no 5-second shallow visit starts within 20 minutes of click five. This reanalysis asks whether the whale’s previous completed dive predicts that outcome better than W02’s fast opening. A third, pre-coda descent forecast is the known strongest alternative.

The fixed previous-dive rule uses the 10 m band. After W02’s five-sample trailing median, locate the last two starts of sustained shallow visits before click five. The previous dive starts at the first sample deeper than 10 m after the five-second shallow visit and ends at the next visit’s first sample. A previous duration of at least 20 minutes predicts another long stay. The previous cycle is complete only when both shallow boundaries and the deep departure are observed before click five. Four first excursions have no such history and are excluded; no later call is substituted.

| Date | Eligible | Previous dive | Five-click opening | Earlier descent |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 1 | 1/1 | 1/1 | 1/1 |
| 2014-04-24 | 2 | 1/2 | 2/2 | 2/2 |
| 2014-04-29 | 2 | 2/2 | 2/2 | 2/2 |
| 2015-03-02 | 8 | 7/8 | 6/8 | 7/8 |
| 2015-03-19 | 7 | 6/7 | 7/7 | 7/7 |
| 2015-03-26 | 9 | 5/9 | 9/9 | 9/9 |
| 2015-03-31 | 12 | 3/12 | 11/12 | 11/12 |
| **Total** | **41** | **25/41** | **38/41** | **39/41** |

The primary date-weighted difference is opening minus previous dive: **+0.232710**, exact two-sided sign-flip `p = 0.125` over all 128 sign assignments of seven date differences. It stays positive after dropping any one date, but does not meet the frozen `p ≤ .05` rule. Removing the whole 31 March date (which contains the two previously identified pairs of shared descents) leaves previous dive 22/29, opening 27/29 and descent 28/29; the equal-date difference is +0.160384 (`p = 0.25`). These are descriptive checks on repeated and shared observations, not population-level uncertainty estimates.

The complete miss lists use the S01 dialogue row numbers (header = row 1):

- Previous dive: `3353, 1197, 1467, 1766, 1885, 1919, 1982, 2061, 2067, 2100, 2152, 2227, 2266, 2398, 2472, 2552`.
- Five-click opening: `514, 1197, 2552`.
- Earlier descent: `232, 2472`.

## What this does and does not show

The previous-dive rule did not provide a stronger account of the W02 long-stay pattern in this subset. The opening’s point estimate was higher, while descent got one more case right. The date-level test does not establish that sound adds information beyond movement or dive memory. March 31 contains repeated whales and two pairs of shared descents; omitting that entire date preserves the ranking but makes the estimate more uncertain.

The closest memory tests answer related questions on different records. T-1376 found no clear serial dependence in hunt length at its planned threshold (`p = .0524`); T-1567 later found length persistence on Gulf of California tags. #1721 tested shallow exits within one minute after a previous deep-dive cycle. Here the endpoint is W02’s ≥20-minute stay after click five, on seven already used Dominica dates. This analysis was not a new encounter, holdout, identity check or test of whether another whale heard the call. The 20-minute previous-dive cut is a fixed comparison; the previous dive’s departure-to-surface duration and W02’s click-five-to-return horizon have different clock origins.

## Reproduction and sources

Plan and frozen rules: [W02 previous dive memory versus opening tempo](../../experiments/w02-cycle-memory-plan.md). The [scorer](../../experiments/w02_cycle_memory.py) and independently written [checker](../../experiments/w02_cycle_memory_check.py) both reproduce the table and all miss lists. Python 3.11.9, NumPy 1.26.4, SciPy 1.16.2.

```sh
python3 -I experiments/w02_cycle_memory.py "$D/S01/sperm-whale-dialogues.csv" "$D/S06"
python3 -I experiments/w02_cycle_memory_check.py "$D/S01/sperm-whale-dialogues.csv" "$D/S06"
```

The W02 manifest fixes the 45 original events and outcome labels. The 41 eligible history cases use S01 dialogue rows and the 12 hash-pinned S06 v2 pressure files in [inputs.sha256](../../experiments/inputs.sha256). Credits and terms: [S01](../../SOURCES.md#s01-dominica-dialogues), Sharma et al. and the Dominica Sperm Whale Project; [S06](../../SOURCES.md#s06-depth-and-posture), Jacobs et al., CC BY 4.0. All source files stay outside the repository; only derived counts and row locators are reported.

@SeiOkami with Codex · [#1917](https://github.com/DenisSergeevitch/whales2human/pull/1917)
