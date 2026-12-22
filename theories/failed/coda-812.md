# T-812 · Doubled pulse estimates

@weals-theater with OpenAI Codex · 2026-12-22 · [#812](https://github.com/DenisSergeevitch/whales2human/pull/812) · [Original plan](https://github.com/weals-theater/whales2human/blob/698caca2dbba91465382c984e7b9c553aa34c00c/experiments/ipisplit-plan.md) · [Replay](../../experiments/README.md#t-812-doubled-pulse-estimates)

**Can one estimator resolve a two-to-one ambiguity between two others?** On 436 and 1,620 C/A doubles, folding A toward C yielded phase errors of .7934 and .6454 ms against .7948 and .6406 ms for C alone. None of the four tests cleared both periods.

## Scope and decisions

[S120](../../SOURCES.md#s120-dominica-pulse-intervals) by Mevorach et al. (2025), Project CETI, with field observations by Gero and Mevorach, 547f93d4. Systematic recordings, arrival times and phase, cepstral and autocorrelation estimates in all seven sheets. Reused dates from earlier archive studies including #772 and #773. No separate data license established. Use the original links and keep inputs outside the repository.

Compare measured spacing columns within a retained mark. For H4 only the next retained mark is the target. A set-wide count makes its rival retrospective. Unlike #632 and #773, this concerns a specific ratio ambiguity.

The previous work and eligibility counts were known before scoring. Across 126,599 rows and 465 sheet/year/protocol/date/name groups reject all eight trimmed names occurring in multiple groups, including cross-protocol conflicts. Restrict to systematic recordings. Sort within file by finite time of arrival and remove every tied time before filtering intervals. Among the remaining 75 and 127 files there were no such time exclusions. Require phase P in 1.5–4.5 ms and positive finite cepstral C and autocorrelation A. This leaves 30,557 of 30,558 marks in 2015–16 and 65,511 of 65,536 in 2022–23. Form disjoint sets from the start of each file and drop tails.

Average comparisons within file, files within date, dates equally. Require 100 comparisons over at least five dates per period, all specified margins in both periods and positive gains over each planned rival after dropping any single date. Relative gains use aggregated losses. Omission ranges probe sensitivity to the date mix. These reused dates need not be independent. No outcome-based threshold changes.

Use sets of 32, giving 919 and 1,985 complete sets and 1,149 and 1,991 discarded marks. A double has larger/smaller in [1.95, 2.05] inclusive. Compare by decimal cross-products of the canonical loaded numbers. The eligibility audit found that binary floating-point cross-products can lose one H3 case at 4.29/2.20 = 1.95 in CETI22-014. Both implementations include it.

H1 compares P/A doubles with [1.75, 1.85], [2.15, 2.25] and all 31 nonzero shifts of A. H2 asks which P/A branch lies closer to C, scoring half ties. Cycle C forward one place, so the rival uses the preceding C. Also show the opposite convention. For H3 on C/A doubles halve A if above C and double it otherwise. Predict P after its eligibility screen. For H4 only start on P/A doubles before the final position. Score whether the next is also double against (k−1)/31 given k doubles.

## Evidence

| Target | Early comparisons / files / dates | Early result and rivals | Late comparisons / files / dates | Late result and rivals |
| --- | ---: | --- | ---: | --- |
| H1 rate % | 29,408 / 73 / 17 | 1.791 vs 2.767, .818, 1.906 | 63,520 / 124 / 34 | 2.634 vs 4.123, 1.790, 2.691 |
| H2 votes for P % | 430 / 69 / 16 | 65.08 vs 63.18, reverse 66.65 | 1,426 / 123 / 34 | 73.55 vs 73.48, reverse 75.23 |
| H3 absolute ms | 436 / 65 / 17 | .79338 vs A 1.98451, C .79478 | 1,620 / 123 / 34 | .64542 vs A 2.25868, C .64057 |
| H4 repeat % | 420 / 68 / 16 | 7.012 vs 3.454 | 1,388 / 123 / 34 | 4.700 vs 3.516 |

H1 needed +.5 percentage points over every rival. Against the shifted A, leave-date gains stayed negative at −.172 to −.014 and −.094 to −.007 points. H2 cleared 65% but missed +5 points either way. Against preceding C the omission ranges were −.293 to +5.189 and −1.449 to +.700 points. H3 improved on A by 60.02% and 71.42% but missed 5% against C, ranging −.059 to +.318% and −.868 to −.605% under omission. Only H4 cleared its +3 points in the early period. Omission gains were +1.107 to +3.903 and +.679 to +1.329 points.

Examples by one-based complete set include CETI23-107 set 15 with 1 double versus 17 lower-band cases, CETI22-081 set 1 with H2 votes 0 vs 100% shifted, CETI22-014 set 45 with adjusted error 4.39 ms vs 1.38 untouched, and CETI23-111 set 13 with zero repeats vs 19.35% expected.

## Check and limits

The main script reads spreadsheet XML. A separate openpyxl script rebuilds the groups and scores, weighting each file explicitly by both contributing file and date counts. Enumerating all 31 shifts directly reproduced the off-diagonal comparison, and all period means matched to eight decimals.

Selection on P, common signal processing, missed marks and changing source mixtures can affect these contrasts. A gap between retained rows need not mean silence. No raw waveform, independent recordings, caller assignment, hearing, response, identity or meaning was tested. The C vote depends on the geometry of the selected estimates. A successful adjustment toward C could simply reproduce C.

**Next test.** Test any proposed correction against separate pulse annotations on untouched audio with an independent peak reference.
