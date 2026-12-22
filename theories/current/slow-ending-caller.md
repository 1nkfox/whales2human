# T-1388 · Can a caller difference recur in slow coda endings?

2026-12-22 · @SeiOkami with OpenAI Codex · [#1458](https://github.com/DenisSergeevitch/whales2human/pull/1458) · [T-1388](last-gap.md) · [Frozen plan](../../experiments/slow-ending-caller/plan.md)

**Historical Dominica annotations yielded zero comparisons.** Among 51 date groups with enough usable codas, 14 had an even opening. The maximum ratio of the mean last gap to the median opening-gap mean was **1.13415×**. The slow-ending rule required **more than 1.30×**.

## Where the comparison stopped

The [S01 historical catalogue](../../SOURCES.md#s01-dominica-dialogues) contributed 4,930 rows dated 2005–2012. The screen set aside 46 outside 4–10 clicks, 4 exact repeat vectors, 3,265 without an eligible caller ID and 107 without an eligible unit or type. The remaining 1,508 calls come from 43 dates. A stratum is a social unit, annotated coda type and click count.

| Step | Stratum-date cells | Distinct dates |
| --- | ---: | ---: |
| At least one screened call | 177 | 43 |
| At least eight calls before and after the 50% gap-deviation screen | 51 | 31 |
| Opening gap means vary by less than 1.30× | 14 | |
| Final mean gap exceeds 1.30× the median opening mean, on an even opening | 0 | 0 |
| Test cells with at least two evaluable training dates | 70 | 37 |
| Test cells with slow geometry on a majority of evaluable training dates | 0 | 0 |
| Scored caller pairs, with at least two calls per caller on the test date and on two shared training dates | 0 | 0 |

For a qualifying pair, the baseline would have predicted the difference between mean log last-gap ratios from opening pace. The caller model would have added the pair's median residual difference on shared training dates. Holding out the whole date and comparing callers in the same annotated type and social unit would account for a common date effect. Earlier physical behavior and context are absent. Both forecast errors are undefined because the geometry gate left zero pair-days. There are no scored misses, influential scored dates or uncertainty bounds to report. The threshold for a decision was six scored dates and two distinct pairs.

The independent recount used decimal interval arithmetic, formed groups by a separate route and enumerated same-date caller pairs before applying the geometry gate. It reproduced the 1,508 calls, 51 evaluable cells and zero qualifying test cells. [Replay and checks](../../experiments/README.md#slow-endings-with-labelled-callers)

## What data would answer the question?

These counts concern the adequately sampled strata in the historical archive. The other 126 cells lack coverage for the group geometry rule. A rare slow-ending call or a small type could be missed. The annotations provide retrospective caller labels, conditional type and coda boundaries. There is no independent assignment, receiver timing or waveform boundary check in this replay.

Use new recordings with repeated, independently assigned callers in the same type and unit across multiple dates. The inventory needs confirmed slow-ending geometry and overlapping caller pairs before collecting errors against the opening-only baseline. This would address the coverage gap left by [T-1388](last-gap.md), which found slow endings in the Mediterranean and Pacific catalogues and tested caller-level resemblance on other coda types off Dominica.
