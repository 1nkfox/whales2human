# Third-click forecasts in the Balearic Islands archive

The unchanged [Watkins rule](watkins-pace.md) gave **66.67 ms** mean error on Balearic sperm whale codas. Carrying the second gap forward gave **60.94 ms**, and averaging the first two gave **60.92 ms**. A new model prompted by Watkins also failed its test against the fixed Dominica training median.

## What the archive can test

We asked the same within-coda question as in Watkins. At the third recorded click, predict the mean of gaps three and four, conditional on the coda having at least five annotated clicks. The earlier Watkins result prompted an alternative with a freely fitted intercept and two slopes for the early mean and the change between the first two gaps. The new model minimized date-balanced absolute error with a fixed penalty on the normalized slopes. We locked the alternative, its training output and the comparison before opening any Balearic outcomes. Both fitted forecasts used only the 2,199 [S01](../SOURCES.md#s01-dominica-dialogues) development codas. The Watkins outcomes influenced the choice of alternative. No archive outcomes entered its fit. [Balearic protocol](../experiments/balearic/PLAN.md) · [Lock history](../experiments/balearic/LOCK.md)

The `BAL` rows in [S19 IDcall v2](../SOURCES.md#s19-idcall-watkins-and-balearic-codas) came from recordings collected by the Balearic Sperm Whale Project. The file is the same release used for Watkins, with geographically separate recordings in a later era. The raw subset had **1,749** annotated codas on **17** days across **nine** calendar years between 2004 and 2018. It yielded **136** scoreable codas (7.8%) on **13** days and **seven** years, compared with 95.7% eligibility in Watkins. The archive samples differ strongly in their annotated call lengths. There were 1,613 annotations with fewer than five clicks, no invalid first-four gaps among eligible calls, no duplicate coda IDs and no exact first-four-interval sequences shared with development. No dates overlapped the used S01 or checked Pacific archive dates. The code links days that share a repertoire label to preserve possible dependence. This grouped the initial 17 days into 14 components, with 10 represented after eligibility. A component groups recorded days and does not establish a distinct encounter or whale. [IDcall paper](https://doi.org/10.1111/2041-210X.13644) · [Thesis appendix B](https://dalspaceb.library.dal.ca/server/api/core/bitstreams/e681ba10-3808-4577-a3bd-b9574f317d18/content#page=194)

## Scores and limits

| Forecast | Equal-component error (ms) | Equal-year error (ms) |
| --- | ---: | ---: |
| Carry forward the second gap | 66.12 | 60.94 |
| Average the first two gaps | 60.30 | 60.92 |
| Use the Dominica training median | 80.95 | 83.17 |
| Unchanged Watkins shape rule | 78.56 | 66.67 |
| New intercept and slopes | 93.77 | 92.43 |

For the new model the primary gain against the source median was **−12.81 ms** (15.83% more error, descriptive 95% paired component interval **−47.63 to +21.60 ms**). The new model beat the median in three of ten components. The early 2004–2008 component means were 120.67 ms for the new model and 67.83 ms for the median. In 2013–2018 they were 66.87 and 94.08 ms. Each era supplied five scored components. The failure persisted after removing the largest component, which supplied 78 of 136 scored codas. The old rule failed its original separate equal-year test, with about 9.4% more error than either immediate timing comparator. A separate implementation checked both sets of errors and intervals.

The early mean beat the fixed training median on this Balearic endpoint. The median had done best in Watkins, so comparator rankings changed between archives. The sparse five-click subset, a large concentration of calls in one component and shared annotation practices limit generalization. The annotations neither establish who heard the clicks nor give the sequence of calls and behavioral changes between whales. An untouched collection with documented click coverage would allow another fixed comparison of early-gap forecasts and source-only calibration. [Aggregate counts and errors](../experiments/balearic/aggregate.csv) · [Replay](../experiments/README.md#balearic-coda-pace)

## Sources and use

- **Recordings.** Balearic Sperm Whale Project, a collaboration between the University of St Andrews and Asociación Tursiops. We used timing annotations from the credited records. [Project and field studies](https://balearicspermwhales.wp.st-andrews.ac.uk/publications/)
- **Annotations.** Taylor A. Hersh, Shane Gero, Luke Rendell and Hal Whitehead, *Using identity calls to detect structure in acoustic datasets* (2021). The analysis uses the `BAL` subset of version 2 of `IDcallR_SpermWhaleCodas.csv`. The OSF project metadata lists no separate dataset license. The article carries CC BY-NC-ND. The repository holds aggregate results and original analysis. [Paper](https://doi.org/10.1111/2041-210X.13644) · [OSF deposit](https://osf.io/5fter/) · [Archive file v2](https://osf.io/download/y5nrv/?version=2)
