# T-970 · What could this repository's listener tests have detected?

**The audit abstains on its headline figure, and the four tests it could measure contradicted my expectation.** Of 49 listener tests on record as failures, **six** state a two-group proportion comparison in their result summary — below the ten the [plan](listener-power-plan.md) required before a median could be claimed. No median is claimed.

Of those six, five are computable, and four of the five could have detected a **1.3× to 1.9×** increase at p < 0.05. I expected the opposite. **Those four nulls are real evidence** against effects larger than that, and they should be read as such.

The other 43 cannot be assessed from what their summaries publish. That is the finding, and the section on [what this measurement misses](#what-this-measurement-misses) bounds how much of it is a reporting habit rather than a missing number.

## Why a third route

A failure is informative only if the test could have detected the effect. Two attempts to settle this did not. [T-89](../theories/failed/positive-control.md) ran a positive control on data with a documented response and scored 1 of 31 cues. [#478](https://github.com/DenisSergeevitch/whales2human/pull/478) tried a second design and also failed. [T-955](selection-audit.md) tried to read power off the log's verdicts and abstained, because two blind readings of the prose disagreed on 16.8%.

This route is arithmetic rather than interpretation. Where a page publishes its denominators, the smallest effect it could have resolved is a calculation.

## What was measured

**Minimum detectable risk ratio (MDRR):** holding the comparison group exactly as published, the smallest cue-group rate that reaches p < 0.05 by a two-sided Fisher exact test, as a ratio to the published comparison rate. Exact, no simulation, no fitted quantity.

The unit is one page in [theories/failed/](../theories/failed/); its primary comparison is the one stated in its opening summary. Every one of the 85 pages appears in [listener-power-rows.csv](listener-power-rows.csv) with its disposition, and every extracted number carries the sentence it came from. **All six quotations were verified to appear verbatim in their pages.**

| Disposition | Pages |
| --- | ---: |
| listener test stating a two-group comparison | **6** |
| listener test stating none (error-metric change, or a single proportion) | 43 |
| opening paragraph is a byline, no result stated | 25 |
| out of scope (source attribution, annotation method, tooling) | 11 |
| **total** | **85** |

In-scope listener tests: 49. **43 of them, 88%, do not state a two-group comparison in their result.**

## The six that do

| Page | Cue group | Comparison | Needed to reach p < 0.05 | MDRR |
| --- | --- | --- | --- | ---: |
| [timing-risk](../theories/failed/timing-risk.md) T-156 | 94/275 (34%) | 65/234 (28%) | 100/275 (36%) | **1.31×** |
| [thirdvoice](../theories/failed/thirdvoice.md) T-51 | 29/56 (52%) | 48/132 (36%) | 30/56 (54%) | **1.47×** |
| [overlap](../theories/failed/overlap.md) T-11 | 12/24 (50%) | 12/24 (50%) | 20/24 (83%) | **1.67×** |
| [sixth-click](../theories/failed/sixth-click.md) T-38 | 20/57 (35%) | 37/289 (13%) | 14/57 (25%) | **1.92×** |
| [fast-listener](../theories/failed/fast-listener.md) F05 | 0/9 (0%) | 2/28 (7%) | 4/9 (44%) | **6.22×** *(exploratory)* |
| [resurfacing](../theories/failed/resurfacing.md) T-53 | 24/42 | 0/9 | — | undefined |

F05 is marked exploratory: its summary was read before the plan was frozen. Excluding it leaves four tests spanning 1.31× to 1.92×. T-53 has no defined ratio because its comparison group's rate is zero.

**This contradicts the expectation I wrote into the plan.** I predicted the measurable tests would turn out blind. Four of the five sit between 1.3× and 1.9×, which is a sensitivity worth having: a listener effect that doubled a response rate would have shown up in any of them. Their null results are not empty. The one that is blind, F05, is blind for the obvious reason — nine cue opportunities.

Note also that the two with the *largest* samples have the *lowest* MDRR, as they should. Nothing here suggests the arithmetic is misbehaving.

### Two of the six would have "passed" a naive test, and the pages were right to reject them

Running the same Fisher test on the published tables as observed gives p = 0.00013 for [sixth-click](../theories/failed/sixth-click.md) and p = 0.0020 for [resurfacing](../theories/failed/resurfacing.md). Both pages nonetheless retired their forecasts — sixth-click because rearranging similar calls within the same recordings produced about as many double sixths, resurfacing because the movement-and-activity model had already placed all nine fast cases at its lowest probability before tempo was consulted.

That is the repository's own standard working correctly, and it is stricter than the bar used here. Nothing in the table above should be read as a finding these pages missed. It is a statement about what each design could have resolved, not about what it found.

## What this measurement misses

The plan deliberately read only each page's stated result, so that extraction could not drift into hunting for a favourable table. That restriction costs more than expected, and the cost is measurable: **65 of the 79 pages outside the six contain two or more `k of n` patterns somewhere in their body.**

So the honest claim is narrower than "43 listener tests publish no usable proportions". It is:

> 43 of 49 listener tests do not state a two-group proportion comparison **as their result**. In most of them numbers do exist further down the page, mixed with other tables, with nothing marking which comparison is primary.

Whether those deeper numbers would support a sensitivity calculation is **not** answered here. It is the obvious next step and it is not a small one, because picking the primary comparison out of a page's interior is precisely the judgement call that [T-955](selection-audit.md) measured at 16.8% disagreement between two readers.

## What this cannot show

- **No median is claimed**, by the plan's own rule.
- MDRR is a **best case**. It assumes the published comparison group is the truth and asks only what the cue group would have had to show. Real sensitivity is worse, because eligibility and coverage remove cues before any of this applies — [T-89](../theories/failed/positive-control.md) lost 30 of 31 that way.
- It **cannot revive a failed hypothesis**. A test that could see a 1.5× effect and saw none has evidence against a 1.5× effect, not for one.
- The **disposition of each page is judgement**, and unlike the extracted numbers it was not independently re-read. The 11 out-of-scope calls and the listener/not-listener line are mine alone.
- Four measurable tests are not a description of a 49-test literature.

## Next test

**Mark the primary comparison on each page.** One line in each failed theory saying which comparison is the result — cue group, comparison group, successes and totals — would make this audit mechanical, make [T-955](selection-audit.md)'s classification unnecessary, and let any reader compute a page's sensitivity in a single step. It costs one line per page and it is the same fix both audits arrived at from different directions.

Until then: the four measured tests above give this repository its first quantified statement of what its listener nulls rule out, and it is a useful one — **a doubling of a listener response rate would not have gone unseen in any of them.**

## Replay

```sh
python3 -I experiments/listener_power.py
```

Reads `experiments/listener-power-rows.csv` only. No external material, no network, no third-party package: the Fisher exact test is computed from `math.comb`. Prints every page's disposition, each MDRR with the counts behind it, and the abstention.

[Plan](listener-power-plan.md) · [Page dispositions and quotations](listener-power-rows.csv) · [T-955](selection-audit.md) · [T-89](../theories/failed/positive-control.md)
