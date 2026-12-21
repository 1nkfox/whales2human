# T-743 · How wide should the fourth-gap forecast be on another archive?

[#743](https://github.com/DenisSergeevitch/whales2human/pull/743) · @weals-theater with OpenAI Codex · 2026-12-21 · exploratory

[Plan c1d5f0c](https://github.com/weals-theater/whales2human/blob/c1d5f0c92c1d0ea3b218702f2bc458a29f7b077f/experiments/width-library-plan.md) · [Replay](../../experiments/README.md#fourth-gap-forecast-width)

**A candidate for a new archive.** After four clicks, an interval forecast using variation among historical openings with similar rhythms scored better than a fixed width. It also beat a width from historical calls matched only on elapsed time on all ten evaluation dates. This asks when a **marked fifth click** occurs, conditional on its existence. It does not estimate whether the coda will continue, whether another whale heard it, or a response.

## What we knew and when

The original question was one of 50 exploratory screens frozen together locally (batch revision `66e8811978187b795dcfae9fd6b4e7a377f16624`). The public [plan](../../experiments/width-library-plan.md) recorded the known scores for 24 neighbors, the fixed width and its shuffled comparison before we tried 12, 48 or tempo alone. We report all of these tests. We retain the original 24 even though 12 scored better on this sample.

[#664](https://github.com/DenisSergeevitch/whales2human/pull/664) studied uncertainty in a different role's timing. [#719](https://github.com/DenisSergeevitch/whales2human/pull/719) scaled endings across calls and [#724](https://github.com/DenisSergeevitch/whales2human/pull/724) compared historical labels. Here every forecast has the same center. Only width changes.

## Who and what counts

From [Sharma et al. S01](../../SOURCES.md#s01-dominica-dialogues), 7,766 of 8,719 historical DominicaCodas rows on 98 dates in 2005–12 had five marks and four initial intervals ≥10 ms. This forms the library. On [Assayag et al. S19A](../../SOURCES.md#s19a-retagged-deployment), select one receiver per date in 2014–16. Of 1,078 wearer rows, 45 failed the role, length or interval filters and 53 had conflicting wearer credits that day on another tag with the same count and every interval within 2 ms. We scored 980 rows on ten dates. The requirement for 5–41 clicks and valid gaps throughout uses later marks for eligibility. No later time, final length, identity or label goes into the forecast.

Dates are disjoint across releases, but observations have been used before. Same population, overlapping field teams, recurring animals, annotation conventions and within-day dependence constrain transfer. Requiring a marked continuation excludes missing or ambiguous endings. A role credit cannot verify a direct acoustic path.

## Estimating uncertainty

Find 24 historical rows closest in Euclidean distance on the first three log intervals in seconds. Center every forecast on the median of their log fourth gaps. The original **full width** is the difference between their 90th and 10th percentiles. Center this width symmetrically. Score in natural log units by width plus ten times distance outside the interval. Lower is better. Estimate the fixed half-width from the 80th percentile of absolute errors on historical dates left out in turn. Its full width is 0.259667. The shuffled score averages the local widths over all assignments within date.

| Width rule | Mean score | Coverage by date | Misses / 980 |
| --- | ---: | ---: | ---: |
| Original 24 | .307223 | 80.04% | 213 |
| Fixed | .339705 | 89.97% | 127 |
| Shuffled within date | .338613 | — | — |
| 12 neighbors | .291872 | 74.99% | 267 |
| 48 neighbors | .311245 | 81.96% | 196 |
| 24 by log opening span | .442720 | 91.18% | 94 |

Tempo alone selects 24 neighbors by log total duration through click 4. Their fourth-gap spread can mix different rhythms with the same duration. This comparator holds the original center fixed and tests just that way to set width. The score penalizes unnecessarily wide intervals even when they miss less often.

| Tag | Rows | Original 24 | Fixed | Tempo | Original coverage |
| --- | ---: | ---: | ---: | ---: | ---: |
| 061b | 402 | .41230 | .43826 | .59153 | 73.13% |
| 078a | 70 | .32244 | .34801 | .40687 | 82.86% |
| 085a | 197 | .24255 | .30042 | .37272 | 82.74% |
| 090a | 131 | .23707 | .27948 | .39007 | 84.73% |
| 091a | 47 | .47008 | .46100 | .52865 | 74.47% |
| 097a | 15 | .26749 | .25967 | .30566 | 100% |
| 100a | 25 | .17379 | .26344 | .28531 | 92% |
| 103a | 41 | .17908 | .26631 | .68653 | 80.49% |
| 106a | 32 | .42253 | .45965 | .50907 | 75% |
| 119a | 20 | .34490 | .32080 | .35079 | 55% |

Each date gets equal weight. Pooled coverage is **767/980 (78.27%)**. On 119a the original covered only **11/20**, losing to the fixed width. S19A data row 3514 (header excluded) placed the fifth click 147.74 ms after the fourth against limits 154.55–195.87 ms. The replay option `--misses` prints every such error. Average coverage near 80% does not ensure calibration on a particular day.

| Difference in score | Mean | Date wins | Omit one date | 95% bootstrap |
| --- | ---: | ---: | ---: | ---: |
| Fixed minus 24 | .03248 | 7/10 | .02613 to .03877 | .00972 to .05543 |
| Shuffled minus 24 | .03139 | 10/10 | .02649 to .03483 | .01532 to .04732 |
| Tempo minus 24 | .13550 | 10/10 | .09417 to .14990 | .06916 to .22955 |
| Fixed minus 12 | .04783 | 9/10 | .04037 to .05382 | .02652 to .07102 |
| Fixed minus 48 | .02846 | 9/10 | .02200 to .03517 | .00877 to .04790 |

These are 10,000 paired date draws conditional on the fitted predictions. They do not correct for the search across 50 questions or variation in the historical library. Codex independently regrouped the original rows with rational interval comparisons, computed pairwise distances, interpolated order statistics and averaged over cyclic width shifts. All six scores and five coverages agreed within 10⁻¹⁵. This validates the arithmetic on reused recordings.

**Next test.** Freeze 24 neighbors and test a separately annotated collection with untouched dates and independently verified fifth marks.
