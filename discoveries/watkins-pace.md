# Can the first two gaps forecast the next two?

A rule trained on modern Dominica codas gave a **120.89 ms** error on a historical Caribbean archive. That was **5.62 ms** lower than carrying the second gap forward, short of the planned 5% improvement. A forecast that always used the Dominica training median had **33.58 ms** error. The planned transfer result was **inconclusive**.

## What the forecast knew

At click three, the rule saw the two intervals that had elapsed. It predicted the mean of gaps three and four. The score therefore applies to annotated codas that reach at least five clicks. That eligibility is known in hindsight. The rule uses only the first two gaps and gives no forecast of whether five clicks will occur.

We trained one coefficient on 2,199 [S01 Dominica codas](../SOURCES.md#s01-dominica-dialogues) from the seven development dates, using the densest tag view each day and weighting dates equally. We added that coefficient times the second gap minus the first to the first two gaps' mean. The coefficient landed at the upper bound of +1.5, yielding twice the second gap minus the first before clipping. We clipped two negative forecasts to zero on the target archive. The same coefficient and training median were used for all target years. See the [locked protocol](../experiments/watkins/PLAN.md) and [lock history](../experiments/watkins/LOCK.md).

The target was the historical `CAR` subset through 1995 from the [S19 IDcall annotations](../SOURCES.md#s19-idcall-watkins-and-balearic-codas). The archive contributed 1,551 codas across 14 recording days and seven calendar years (1981–1995). Sixty-six annotations were too short to score, leaving 1,485. There were 14 repertoire labels, none shared across dates, no duplicate annotation keys, no invalid first-four intervals among eligible rows and no exact first-four-interval sequences shared with training. The region and era filter excludes the Pacific part of IDcall, which overlaps [S02](../SOURCES.md#s02-pacific-codas), and the later Caribbean records. Repertoire labels and dated archive groups do not resolve individual whales or establish distinct encounters.

## How much did the rule help?

Mean absolute errors are in milliseconds. Each year has equal weight, and each date within a year has equal weight.

| Forecast | Error (ms) | Gain from the trained rule (ms) | 95% paired year bootstrap interval (ms) |
| --- | ---: | ---: | ---: |
| Carry forward the second gap | 126.51 | +5.62 (+4.44%) | −0.17 to +10.50 |
| Average the first two gaps | 134.22 | +13.33 (+9.93%) | +6.96 to +19.01 |
| Use the Dominica training median | 33.58 | | |
| Trained rule | 120.89 | | |

The rule needed at least 5% improvement and positive intervals against both within-coda comparators. It missed both criteria against the second gap, losing to that simple forecast in **1983** and **1990**. Weighting dates equally gave 118.49 ms for the rule, 123.26 ms for the second gap and 130.35 ms for the early mean. Both differences favored the rule in each chronological half and after omitting either the most populous year or the most populous day. The constant training median gave the lowest error in every target year. A second implementation checked the main counts, coefficient, errors and intervals using exact rational arithmetic before the resampling step. The [aggregate file](../experiments/watkins/aggregate.csv) and [expected replay](../experiments/watkins/expected.txt) give the full breakdown.

The intervals describe resampling variability across seven observed archive years. Annotation methods, recording conditions, repertoire composition and possible dependence within or across years limit generalization. The archive supplies intervals within annotated codas, so this test addresses timing in a single annotated sequence. A test of what one whale's call predicts about another needs independently assigned sources, audible cue timing and the recipient's recent behavior. The [fourth-click result](fourth-click.md) addresses whether a coda reaches seven clicks, with a different endpoint and point of prediction. Bermant et al. previously used final-gap prediction for neural-network pretraining, including on Dominica codas before Eastern Tropical Pacific coda-type classification. Our benchmark uses a fixed third-click forecast of the next two gaps and reports its gain over explicit pace comparators. [S20 Bermant et al. (2019)](../SOURCES.md#s20-final-interval-pretraining)

The [Balearic follow-up](balearic-pace.md) reran this rule on separate recordings and tested a new fixed model motivated by the stronger Watkins calibration benchmark.

[PR #28](https://github.com/DenisSergeevitch/whales2human/pull/28) asks a different question about reaching seven clicks. Its Caribbean and Balearic sources may share underlying recording families with these IDcall subsets.

## Sources and use

- **Development intervals.** Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas, with Project CETI and the Dominica Sperm Whale Project. The analysis uses the intervals in the pinned dialogue CSV on seven recorded dates. The source ledger lists the file hash and terms. [S01](../SOURCES.md#s01-dominica-dialogues)
- **Historical timing annotations.** Taylor A. Hersh, Shane Gero, Luke Rendell and Hal Whitehead, *Using identity calls to detect structure in acoustic datasets* (2021). The analysis uses date, region, repertoire and coda keys, click counts and the first four inter-click intervals from version 2 of `IDcallR_SpermWhaleCodas.csv`. Hersh's thesis appendix B credits the Watkins material separately and describes the annotation method. The OSF project metadata lists no separate dataset license. The article carries CC BY-NC-ND. [Paper](https://doi.org/10.1111/2041-210X.13644) · [OSF deposit](https://osf.io/5fter/) · [Archive file v2](https://osf.io/download/y5nrv/?version=2) · [Thesis §B3.14](https://dalspaceb.library.dal.ca/server/api/core/bitstreams/e681ba10-3808-4577-a3bd-b9574f317d18/content#page=194)
- **Historical recordings.** Watkins Marine Mammal Sound Database, Woods Hole Oceanographic Institution. The analysis uses the IDcall annotations derived from these recordings. The archive permits personal and academic downloading of its audio, and commercial use requires separate authorization. The reproducibility materials contain original code and aggregate scores. [Archive paper](https://doi.org/10.1121/2.0000358) · [WHOI reuse and credit guidance](https://www.whoi.edu/press-room/news-release/historic-marine-mammal-sound-archive-now-available-online/)

[Reproduce the scores](../experiments/README.md#historical-coda-pace)
