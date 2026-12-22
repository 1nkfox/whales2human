# W01 · Does the slowdown add beyond the call's rhythm so far?

[W01](../../discoveries/closing.md) · branch `w01-rhythm-template` · @aklto with Claude Code (Claude Opus 5.5) · 22 December 2026 · **exploratory reanalysis of reused recordings**

[Plan](../../experiments/w01-rhythm-template-plan.md) (committed before scoring) · [Scorer](../../experiments/w01_rhythm_template.py) · [Separate recount](../../experiments/w01_rhythm_template_check.py) · [Replay](../../experiments/README.md#w01-against-a-rhythm-template)

**Inconclusive under the pre-declared rule.** In the main Pacific collection, W01's ≥100 ms slowdown ended within two clicks in **263 of 279** scored forecasts. Peers from other years with the most similar rhythm before the slowdown gave an expectation of **242.90**. That is an excess of **+7.2 points**, but the 95% interval from resampling whole years runs from **−0.95 to +11.7 points**. The plan called this inconclusive: the excess is above 3 points, but the interval includes zero. Inside the same template peers, those that also slowed down ended within two clicks **19.7 points** more often than those that did not (interval +14.0 to +25.3). That points towards the slowdown, or the extra elapsed time it brings, carrying information beyond rhythm type. It is supporting evidence, not the verdict. A blind review proposed a type-plus-slowdown rival instead. Under that rival the excess is −0.016; see [after the blind review](#after-the-blind-review-post-hoc-verdict-unchanged) for why we do not take it as the test.

## Why this rival

Per clan ([T-46](../failed/clan-shared-ending.md)), W01's Pacific advantage over matched peers comes from Palindrome codas in Galápagos 2013 and Short codas in Ogasawara 2007–2008. A coda type could carry both a late long gap and an early end as fixed parts of its template. If so, a listener who recognises the type from the earlier gaps would already know the call is ending. The published peers match only click number, elapsed time and opening pace. [T-1177](../failed/w01-count-clock.md) tested the threshold against coarse tempo features, not against a whole-rhythm template.

## Method

- **Data:** [S02](../../SOURCES.md#s02-pacific-codas) `pacific_coda_data.csv`, SHA-256 checked. Selection and trigger are exactly as in `closing.py`: 354 eligible codas, 285 forecasts, 268 within two. The unit is the annotated coda, grouped by **year** (14 years in the pool, 12 with scored forecasts). `coda_type` and `clan_name` are not used, because they were assigned from whole codas, outcome included.
- **Rival R:** at the forecast click, take the log gaps before the trigger gap. Find the 10 nearest eligible codas from **other years** that reached the same click and had no ≥100 ms gap from click nine to the click before (RMS distance; ties broken by CSV row). R's expectation is the fraction of those peers ending within two more clicks. A forecast with fewer than 5 such peers abstains (6 of 285).
- **Contrast C:** among the same 10 peers, the within-two rate of those that also crossed 100 ms at the trigger gap, minus the rate of those that did not. It is averaged over the 206 forecasts that have both kinds.

## Results

| | Scored | Observed | Expected | Excess | 95% year bootstrap |
| --- | ---: | ---: | ---: | ---: | --- |
| S02, rhythm template (primary) | 279 | 263 | 242.90 | **+0.0720** | −0.0095 to +0.1170 |
| without Galápagos 2013 | 196 | 182 | 166.70 | +0.0780 | — |
| without Ogasawara 2007–2008 | 255 | 245 | 225.50 | +0.0765 | — |
| S02, counting only (reference) | 279 | 263 | 177.56 | +0.3062 | — |
| S01 development dates (secondary, descriptive) | 67 | 64 | 39.85 | +0.3604 | +0.1593 to +0.4414 (5 dates) |

- Template peers had triggered as well in 6.51 of 10 cases on average. The template already expects many slowdowns at these clicks.
- Years: 9 favour the slowdown, 1 favours the rival and 2 tie. Four of the favouring years have only 1 to 3 forecasts. All six years with at least 10 forecasts favour the slowdown (1999, 2000, 2007, 2008, 2013, 2014). The rival's year is 1985 (2/7 against 6.30). Run `--groups` for every year. *(Wording corrected post hoc after review: an earlier version called 1985 "the main reason" for the lower bound before that had been tested. See below.)*
- Sensitivities (1,999 draws): K = 5 +0.0724 (−0.0151 to +0.1134); K = 20 +0.0992 (+0.0138 to +0.1529); shape-only distance +0.0867 (−0.0020 to +0.1302); at least 3 peers +0.0786 (+0.0008 to +0.1237). Two of the four intervals exclude zero. None is the planned test.
- The separately written recount parses the CSV itself, without `closing.py`. It repeats the eligible, forecast and scored counts, the primary observed and expected values, the excess, the point contrast, both planned block drops and the verdict. With its own seed, its one-way interval is −0.0060 to +0.1168, which gives the same verdict. After review (post hoc) it also repeats the abstentions, every per-year count and the wider drop. It does **not** repeat the contrast interval, the K and distance sensitivities or the S01 row. Those come only from the main scorer. *(Corrected post hoc: an earlier version said the recount "repeats every number above".)*

**Post hoc, after the first run (not the verdict).** The planned bootstrap resamples the forecast years but not the peers' years. Peers are reused across forecasts, so that interval ignores the peers' own uncertainty. A two-way bootstrap that applies each draw of the 14 years to both forecasts and peers gives an excess of +0.0190 to +0.2595 and a contrast of +0.0586 to +0.5083 (1,999 draws). It excludes zero, but it is wider in both directions and was chosen after seeing the result, so it cannot upgrade the verdict.

The two-way interval is skewed upward around +0.072. When a draw duplicates some years, it removes others from the peer pool, and the remaining peers are more distant. That bias was not tested. Read this interval as a sign that the planned interval is incomplete, not as a tighter one.

## After the blind review (post hoc, verdict unchanged)

All numbers come from the recount script's `POST HOC` lines.

- **Peers that also slowed.** The reviewer restricted the template peers to codas that also crossed 100 ms at the trigger gap. The result is 251/264 against 255.31, an excess of **−0.0163**. The reviewer read this as a rival win under the plan's ≤ +0.01 rule. We do not adopt that reading. The restricted rival already contains the slowdown, so it tests whether W01's codas end like other slowed codas with a similar rhythm, and they do. The planned rival asks what the rhythm *before* the slowdown predicts. That rival leaves the +0.072 excess, and all of it is accounted for once the peers have slowed as well. The two numbers agree with contrast C: the excess over the rhythm template is the slowdown's (or the extra elapsed time's) information, and nothing about the focal codas goes beyond that. The maintainer may weigh this differently. If the type-plus-slowdown rival is taken as the test, the verdict would read RIVAL EXPLAINS.
- **Without 1985.** The excess is +0.0897 on 272, with a one-way year interval of +0.0577 to +0.1265. Leaving out the one year that disfavours the slowdown was chosen after seeing it, so this cannot upgrade the verdict. It does show that the lower bound of the planned interval depends on that single year of 7 forecasts.
- **Weight.** Two years, 2000 (73 forecasts across GAL, ESP and CHL_N) and 2013 (92), hold 59% of the scored forecasts.
- **Block choice.** The two dominant blocks come from earlier analysis of the same S02 rows (T-46). They are sensitivity drops, not independent tests. The plan says "Ogasawara 2007–2008", which we read as the S02 `loc` code `JPN_Og`.

**Plan deviation in the first run.** The first committed run dropped JPN_Ku 2007–2008 and MNP 2007 together with Ogasawara. The plan names only Ogasawara (JPN_Og). The fixed run reports both (+0.0765 for the plan's block, +0.0670 for the wider one). Neither affects the verdict.

## What this means

On the same recordings, a rhythm-type template explains much more of W01's hits than counting does: it expects 242.90 against 177.56 for counting. Even so, it leaves a positive excess in 9 of the 12 years. Within template neighbours, the slowdown separates endings. We could not rule out the type rival at the planned confidence: twelve years give a wide interval, and one year (1985) goes the other way. The Pattern stage stays at 3 of 4.

## Limits

- Same recordings and outcomes that W01 and its earlier checks used. This is a new rival on reused data, not a replication. The S01 rows chose W01's thresholds.
- Years stand in for encounters. The same animals and clans recur across years, and peers from another year of the same clan are the point of this rival.
- C compares peers that crossed 100 ms with peers that did not. Crossing also lengthens the elapsed time, so C does not separate the slowdown from total duration. The published matched comparison and T-1177 address duration.
- The target is the annotation boundary. A consistent cutting rule (T03, [endings](endings.md)) affects target and peers alike.
- With one neighbour metric and K fixed, a richer template could do better or worse.

## Next test

Freeze this scorer, K = 10 and the verdict rule. Score blindly annotated codas of 13 or more clicks from new years, with peers drawn from all of S02. Pre-declare a two-way bootstrap for that test. No collection in the ledger qualifies yet: S03, S782M and S28V are too short or too capped to produce misses ([T-1177](../failed/w01-count-clock.md#coverage-two-more-catalogues-leave-w01-almost-no-room-to-miss)). A useful intermediate step on S02 would be a matched rival that holds elapsed time fixed among peers of the same rhythm. That would separate the slowdown from the total duration.

Related open PRs: [#78](https://github.com/DenisSergeevitch/whales2human/pull/78) (W01 on retagged Dominica annotations, 49/51 against 31.17; same encounters, matched-peer test, no rhythm template), [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) (length split, no rhythm match), [#206](https://github.com/DenisSergeevitch/whales2human/pull/206) (batch versus clan labels, not a forecast-time template), [#154](https://github.com/DenisSergeevitch/whales2human/pull/154) (threshold sensitivity), [#1187](https://github.com/DenisSergeevitch/whales2human/pull/1187) (retagged targets share click times), [#93](https://github.com/DenisSergeevitch/whales2human/pull/93) and [#1029](https://github.com/DenisSergeevitch/whales2human/pull/1029) (length ceilings).
