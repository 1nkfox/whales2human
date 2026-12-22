# T-821 · Odd and even pulse steps

@weals-theater with OpenAI Codex · 2026-12-22 · [#821](https://github.com/DenisSergeevitch/whales2human/pull/821) · [Original plan](https://github.com/weals-theater/whales2human/blob/7ef9594aabed3c5a74015f6513e939d91bbd027f/experiments/ipiswitch-plan.md) · [Replay](../../experiments/README.md#t-821-odd-and-even-pulse-steps)

**Does a large phase step fitted on odd marks survive on interleaved even marks?** In 383 and 837 selected sets, held-even squared phase error was .38048 and .37348 ms² for the step vs .37517 and .35896 for a trend. No planned test passed both periods.

## Scope and decisions

[S120](../../SOURCES.md#s120-dominica-pulse-intervals) by Mevorach et al. (2025), Project CETI, with field observations by Gero and Mevorach, 547f93d4. Systematic recordings, arrival times and phase, cepstral and autocorrelation estimates in all seven sheets. Reused dates from earlier archive studies including #772 and #773. No separate data license established. Use the original links and keep inputs outside the repository.

Condition on a complete 64-mark set. Fit on its 32 odd positions, score the interleaved 32 even positions. The odd sequence includes observations after many test positions. This tests reconstruction of a partition, unlike #632’s upcoming jump or #773’s sampling effort.

The previous work and eligibility counts were known before scoring. Across 126,599 rows and 465 sheet/year/protocol/date/name groups reject all eight trimmed names occurring in multiple groups, including cross-protocol conflicts. Restrict to systematic recordings. Sort within file by finite time of arrival and remove every tied time before filtering intervals. Among the remaining 75 and 127 files there were no such time exclusions. Require phase P in 1.5–4.5 ms and positive finite cepstral C and autocorrelation A. This leaves 30,557 of 30,558 marks in 2015–16 and 65,511 of 65,536 in 2022–23. Form disjoint sets from the start of each file and drop tails.

Average comparisons within file, files within date, dates equally. Require 100 comparisons over at least five dates per period, all specified margins in both periods and positive gains over each planned rival after dropping any single date. Relative gains use aggregated losses. Omission ranges probe sensitivity to the date mix. These reused dates need not be independent. No outcome-based threshold changes.

There are 440 and 959 complete sets after dropping 2,397 and 4,135 tail marks. Fit a phase split after j = 8 through 24 odd positions by minimum within-side sum of squared deviations, earliest tie at ten decimals. Keep shifts ≥.20 ms in magnitude (floating-point guard 1e−13 ms). This selects 383 sets on 72 files across 17 dates and 837 sets on 123 files across 34 dates. Each contributes once per test.

Use the corresponding odd position index for the even predictions. For H1 compare the two odd means to the overall odd mean and a least-squares line fitted to odd phase on indices 1–32. For H2 compare the sign of the odd phase shift with the sign of the change in even (C+A)/2 across the same cut and after cycling even values by 16. Give half for ties within 1e−12 ms. For H3 compare the even arrival gap across the cut to each of six neighboring spans at offsets ±1 to ±3, half for ties within one nanosecond. Exact ties alone give the same scores. For H4 use positions j−3 to j+4 and compare the step with linear interpolation between those odd means from j−4 to j+5.

## Evidence

| Target | 2015–16 vs rivals | 2022–23 vs rivals | Required |
| --- | --- | --- | --- |
| H1 phase MSE, ms² | .38048 vs .37952 mean, .37517 trend | .37348 vs .36008, .35896 | 3% less than both |
| H2 same sign | 62.73% vs 43.07% cycled | 57.11% vs 42.61% | 60% and +5 points |
| H3 larger span | 52.25% vs 50% | 53.03% vs 50% | 60% |
| H4 local MSE, ms² | .36824 vs .36037 ramp | .39526 vs .38007 | 5% less |

Drop one date at a time. H1 reductions against the trend remain negative at −1.76 to −1.06% and −4.28 to −3.45%. H2 retains gains of 17.76–24.27 and 12.67–16.15 points over cycling, yet the later accuracy ranges only 55.81–58.23%. H3 win rates range 50.52–53.96% and 51.60–53.62%. H4 reductions are −2.94 to −1.62% and −5.68 to −3.42%.

For CETI23-330 set 1 the step loses both globally (1.365 vs .817 for the overall mean) and near the boundary (2.393 vs 1.493 for the ramp). CETI22-054 set 3 agrees only after cycling. In CETI22-080 set 10 every neighboring gap exceeds the boundary span. Set numbers start at one within a retained file.

## Check and limits

The main script reads spreadsheet XML. A separate openpyxl script rebuilds the groups and scores, weighting each file explicitly by both contributing file and date counts. The second calculation substitutes a sum-of-squares identity for split search, a closed-form slope and direct paired ranks. All eight rows of estimates matched to eight decimals.

Selection on P, common signal processing, missed marks and changing source mixtures can affect these contrasts. A gap between retained rows need not mean silence. No raw waveform, independent recordings, caller assignment, hearing, response, identity or meaning was tested. The odd split maximizes apparent separation. Gradual drift could also preserve the sign without a discrete boundary.

**Next test.** Test level changes on new recording days with a boundary localized by independent instrument metadata.
