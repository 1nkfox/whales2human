# T-978 · How many listener opportunities does S01 actually contain?

**The dataset is rich in cues and poor in encounters, and only the second of those binds.** On the seven development dates, S01 supplies **3,463 cue-listener pairs** from 2,018 distinct cue codas — far from a shortage. But they sit in **7 dates**, one supplying 71% of them, and **a single recording supplies 51% of all pairs in the file**.

The pre-registered reading fired as **data-capable**: six of seven dates reach a minimum detectable risk ratio of 1.5× or better on their own, and pooled the figure is **1.13×**, stable between 1.05× and 1.13× over baselines from 13% to 50%, and still 1.22× at a baseline as low as 5%.

That reading counts codas. Counted at the unit this project's own [evidence rules](../AGENTS.md#evidence-we-can-review) require — the recording date — the same data says something much harsher:

> With seven dates, a sign test needs **all seven** to point the same way to reach p < 0.05. **Six of seven gives p = 0.0625.**

A great many of the failed theories here report helping on five or six dates of seven. At this unit, that outcome **cannot** reach significance, whatever the effect is. The binding constraint on S01 is the number of independent encounters, not the number of cues, and no design choice can relieve it.

Scope: **vocal responses only.** S01 records codas. Depth and heading need [S06](../SOURCES.md#s06-depth-and-posture), and nothing here speaks to them.

## What was counted

A **listener opportunity** is a coda by local role A at onset `t` in one recording, where another role B is present, B has at least **m = 2** prior codas finished before `t`, the recording runs at least **H = 10 s** past `t`, and **B is not already calling at `t`**. The outcome is whether B starts a coda in `(t, t+H]`. Definitions were [fixed in advance](listener-ceiling-plan.md); the input's SHA-256 is checked against the repository's pinned [inputs.sha256](inputs.sha256) before reading.

| Rejected cue-listener pairs | |
| --- | ---: |
| listener's prior pace not observable | 2,777 |
| listener was already calling at the cue | 692 |
| follow-up window runs past the recording | 590 |
| single-role recording | 335 |
| deployment not in the date map | 297 |

Attrition is real but nothing like [T-89](../theories/failed/positive-control.md)'s 30 of 31. Requiring a prior state of the *listener* costs the most, as T-89 predicted it would.

## Opportunities do not vanish as the rules tighten

| m | H = 5 s | H = 10 s | H = 20 s |
| ---: | ---: | ---: | ---: |
| 1 | 4,271 | 4,084 | 3,760 |
| 2 | 3,615 | **3,463** | 3,210 |
| 3 | 3,427 | 3,293 | 3,065 |

All nine settings keep all seven development dates. Strictness is not what empties these tests.

## Per date

| Date | Opportunities | B started | Baseline | MDRR |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 79 | 68.4% | 68.8% | 1.22× |
| 2014-04-24 | 16 | 87.5% | 100.0% | — |
| 2014-04-29 | 98 | 18.4% | 54.5% | 1.27× |
| 2015-03-02 | **2,469** | 41.3% | 5.7% | 1.25× |
| 2015-03-19 | 235 | 47.2% | 56.0% | 1.17× |
| 2015-03-26 | 219 | 74.0% | 83.1% | 1.08× |
| 2015-03-31 | 347 | 48.7% | 79.7% | 1.08× |

One date carries 71% of the development opportunities, below the 80% at which the plan refuses a pooled reading — but only just, and 2015-03-02 is a single deployment.

## What this does not establish

- **Corrected after review: some pairs were counted on two tags.** [@siriusfreak's review of T-1002](https://github.com/DenisSergeevitch/whales2human/pull/1002#pullrequestreview-6446454990) found recordings on these dates that are the same exchange heard on a second tag. Fourteen such pairs of recordings carry cue-listener pairs here: twelve on 31 March 2015 (090a and 090b) and two on 29 April 2014 (119a and 119b). With one view per exchange the census is **3,242 to 3,300 pairs**, not 3,463. The pooled minimum detectable risk ratio stays at 1.13× (1.23× at a 5% baseline), so the ceiling and the reading do not move, but the counts for those two dates were too high. The numbers above are kept as first reported; [replay](listener_ceiling_review.py).
- **An opportunity is not audibility.** S01 shows a recorder captured both voices. It does not show B heard A. Arrival times and direct paths are not established here, so every count is an **upper bound**.
- **Missing annotation is not silence.** "B did not start" means no B coda is annotated in the window. The dialogue table is a partial annotation.
- **The pairs are not independent, and I under-specified this in the plan.** The plan called MDRR "a best case" without saying why. The reason is clustering: 3,463 pairs come from 2,018 cue codas in 96 recordings, one of which supplies 51% of the file's pairs. A Fisher test treats them as 3,463 independent trials. They are not, and the per-coda MDRRs above are therefore optimistic by an amount this census does not estimate. The date-level statement at the top does not depend on that assumption, which is why it is the one to act on.
- **The baseline is the weakest input.** It is B's start rate in cue-free windows tiled across each recording, so it is diluted by silent stretches — visibly so on 2015-03-02, where it reads 5.7% against a 41.3% cue rate. That is why the pooled MDRR is reported across baselines from 13% to 50%; it moves from 1.13× to 1.05×, so the reading does not rest on it; even at a 5% baseline, the lowest any date shows, it is 1.22×.
- **No hypothesis was scored and no forecast fitted.** This counts what exists. It is not evidence that whales answer each other, and the high raw response rates above are exactly what a diluted baseline would produce.

## What follows

Three audits now converge, from different directions, on the same constraint:

| | Found |
| --- | --- |
| [T-955](selection-audit.md) | 64% of contributions end by asking for data not in hand, most often new dates and independently assigned pairs |
| [T-970](listener-power.md) | the four measurable listener nulls bound effects at 1.3×–1.9×, but six of 49 pages could be measured at all |
| **T-978** | the cues are abundant; **the dates are seven**, and at the date unit a test needs all seven to agree |

The practical consequence is specific. **Collecting more annotation on existing recordings will not make a listener test work.** Two more independent recording dates would do more for this question than any further reanalysis of the seven, because they move the only quantity that is binding: at nine dates, 8 of 9 reaches p = 0.0195.

## Replay

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/listener_ceiling.py --dialogues "$D/S01/sperm-whale-dialogues.csv"
```

Checks the input's SHA-256, prints the census at every setting, the exclusion tally, what the surviving opportunities are made of, the per-date table, the date-unit sign test and the baseline sensitivity. Writes nothing; source data stays outside the checkout. No third-party package — the Fisher test is computed in log space from `math.lgamma`. It was validated twice: against an exact rational implementation on small tables, and against an independent exact big-integer implementation on the published figures themselves, which agreed on every value at n = 3,463, 2,469, 347, 235 and 98.

[Plan](listener-ceiling-plan.md) · [T-955](selection-audit.md) · [T-970](listener-power.md) · [T-89](../theories/failed/positive-control.md) · [S01](../SOURCES.md#s01-dominica-dialogues)
