# T-955 · How many tests has this repository run, and what does that do to its findings?

**The audit abstains under its own rule.** Two independent classifications of the same 143 log rows disagreed on **24 of them, 16.8%**, above the 10% bar fixed in the [plan](selection-audit-plan.md) before any count was made. The plan says that when that happens the audit reports the disagreement and does not claim a verdict. It does not claim one.

What can be reported is narrower, and it is the same under both passes: across ~110 scored tests the log holds **one positive verdict**, against about **5.5 expected** from the working threshold. Both passes put the ratio near 0.18. The disagreement sits almost entirely elsewhere — on whether a given null was a refutation or an abstention.

This is an audit of the repository's own records. It uses no whale data and can refute no finding.

## Why count at all

Every PR here compares its result with a null that preserves relevant structure. No record compares results across PRs, and most of them score the same recordings: [S01](../SOURCES.md#s01-dominica-dialogues) appears in 90 use-log entries, far ahead of any other source. When many tests share a dataset, the best of them is not the best evidence, it is an order statistic.

[T-89](../theories/failed/positive-control.md) found 1 of 31 cues scorable inside one test, and [#76](https://github.com/DenisSergeevitch/whales2human/pull/76) found 5 of 34. This audit asked whether that attrition is the repository's general condition.

## What was counted

The unit is **one scored test**: one row of the [LOG.md](../LOG.md) contributions table reporting an outcome against a stated comparison, with one PR contributing at most one. At `main` SHA `9fd51e07` the table holds **143 rows** across **124 PRs** plus one direct maintainer update; an independent `awk` parse reproduced both counts. This PR's own row is excluded from its own audit.

Every row is classified in [selection-audit-rows.csv](selection-audit-rows.csv), one line per row, with the basis for the decision, a quotation of the verdict, and the independent second pass beside it. No row is dropped.

## The classification did not hold up

| | First pass | Independent second pass |
| --- | ---: | ---: |
| positive | 1 | 2 |
| negative | 75 | 80 |
| abstained | 43 | 32 |
| reproduction | 5 | 4 |
| correction | 14 | 19 |
| unscorable | 5 | 6 |

**Disagreement: 24 / 143 = 16.8%.** The plan's bound was 10%.

The second pass was made from the row text alone, by an analyst with no sight of the first. Where the two split:

- **12 of the 24** are the **negative / abstained** boundary — whether a row that says "failed" had enough opportunities to fail. This is the distinction the whole secondary quantity rests on, and it is the one that did not survive two readings.
- **9 more** are **correction / unscorable / reproduction** — bookkeeping classes that do not enter the primary quantity.
- **1** is row 109, where the second pass read a passed sensitivity check as a positive and the first read it as a reproduction. Its PR already contributes a scored row, so it changes no total.
- **2** are singletons at other boundaries.

The rows themselves are the reason. A single table cell routinely carries verdict, caveat and next step at once — *"Failed here, below the 30-pair floor"*, *"Failed here (corrected below: inconclusive)"*, *"Inconclusive. Both gains below 0.5°"*. Two careful readers will not sort those the same way, and nothing in the log's format requires them to.

## What both passes agree on

Reported as an observation after the plan's criterion failed, not as a rescue of it:

| | First pass | Second pass |
| --- | ---: | ---: |
| scored tests (PRs) | 112 | 110 |
| P, positive verdicts | **1** | **1** |
| E, expected at the working threshold | 5.60 | 5.50 |
| P / E | **0.18** | **0.18** |
| abstention rate | 37.5% | 28.2% |

The primary quantity is nearly identical because it depends only on recognising *positives*, the least ambiguous class: a row either keeps its claim or it does not. The one positive is [T-176](https://github.com/DenisSergeevitch/whales2human/pull/176), @Doma-Sapiens — *"The grouping has support. Caller identities remain open."* — a partial verdict whose own next step asks for localized sources.

The secondary quantity is where the disagreement bites: the abstention rate moves 9 points between passes, so **"roughly a third of scored tests did not resolve" is the most that should be said**, not a figure.

No scored row states its own significance threshold, so every αᵢ takes the plan's declared 0.05 default. Computing E from stated thresholds only, as the plan also requires, gives **E = 0**: the comparison cannot be made that way at all. That is a property of the records rather than a choice made after seeing the result, and it is the single weakest link in both columns above.

### How fragile the ratio is

Under the first pass, **two** further rows reclassified as positive would lift P above 0.5 × E; **eleven** would lift it to 2 × E. A quantity that turns on a count of one is fragile by construction, and the 16.8% disagreement is a direct measurement of how much classification noise these records carry.

## Exploratory: what the next-step column asks for

Not in the frozen plan, a coarse keyword tally over one column, and subject to the same reading problem as everything above. Reported because the convergence is easy for a reader to check.

| Share of 143 rows whose next step asks for | |
| --- | ---: |
| independently assigned or localized sources | 36% |
| new paired or synchronized tags | 34% |
| measured arrival times or direct paths | 17% |
| blind or second annotation | 7% |
| documented coverage | 5% |
| **data not already in hand (any of the above)** | **64%** |

Roughly two thirds of contributions end by asking for the same missing thing: recordings in which the recipient is independently identified and the arrival time of the cue is measured.

## What this cannot show

- It **claims no verdict**, by its own pre-set rule.
- It **cannot refute any finding**, and a finding that survives a multiplicity correction is not thereby confirmed.
- It **cannot measure the power** of any individual test. P/E is a property of the collection.
- Launch rows `W01`–`W04` and `F01`–`F04` sit outside the contributions table and are not counted.
- The 0.05 default is doing all the work in E.
- The classification is judgement applied to free text, and the audit now has a number for how unreliable that is: 16.8%.

## Next test

**Record the opportunity count and the threshold as fields in the contributions table.** The failure here was not arithmetic, it was that the log stores its verdicts as prose. If each row carried its scorable-opportunity count and its stated threshold in their own columns, both quantities would be read off the table instead of inferred, two readers would agree by construction, and the distinction between *tested and absent* and *could not be scored* would stop depending on wording. That is one column and it makes every future null interpretable — including this audit, which could then be rerun without a classification step at all.

Until then, the honest reading of a null result in this repository requires opening the row's own page and finding its opportunity count by hand.

## Replay

```sh
L="${TMPDIR:-/tmp}/LOG-9fd51e07.md"
git show 9fd51e07:LOG.md > "$L"
python3 -I experiments/selection_audit.py --log "$L"
```

Reads `LOG.md` and `experiments/selection-audit-rows.csv` only. No external material, no network, no third-party package. Prints both passes, the disagreement list in full, and every row marked uncertain. The replay reads the log as it stood at `9fd51e07`, the revision that was classified. Run against the current `LOG.md` the script stops and lists the rows it has no classification for; the log has grown several times over since, and this audit says nothing about the newer rows.

[Plan](selection-audit-plan.md) · [Row classification with both passes](selection-audit-rows.csv) · [Log](../LOG.md) · [T-89](../theories/failed/positive-control.md)
