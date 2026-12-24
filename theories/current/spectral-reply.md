# T-2662 · Does coda spectral class predict the next annotated other-role coda's timing?

**Status: inconclusive; the review audit leaves an evidence gap.** This is a timing association on reused Dominica records. The labels *a* and *i* name spectral classes. They do not establish vowels, words, meaning, intent, or who heard a call.

## Result under the frozen comparison

The manual S58B labels were joined to S19A wearer codas by coda number and duration. Of 1,141 eligible labelled triggers, 757 had a next annotated other-role coda within ten seconds (464 *a*, 293 *i*); 384 had no such annotation. Within tag, recording, click count, coda type, and normalized date, 51 non-reusing *a/i* pairs remained across seven dates. The estimate is the equal-date mean of `log10(latency after a / latency after i)`.

The estimate is −0.135 log10, a geometric latency ratio of 0.732 (*a* cases had about 27% shorter latency in this matched sample). Exhaustive date-cluster bootstrap intervals are −0.254 to −0.030 at 95% and −0.235 to −0.043 at 90%. The exact two-sided date-level sign-flip *p* is 0.078125. The frozen interval, 20% effect, date-direction, and leave-one-date-out conditions all pass, but the plan did not set an alpha threshold for the exact test. The result is therefore reported as inconclusive, with no detection claim.

| Normalized date | Pairs | Mean log10 latency ratio | Ratio |
| --- | ---: | ---: | ---: |
| 2014-04-29 | 1 | +0.0121 | 1.028 |
| 2015-03-02 | 10 | −0.0329 | 0.927 |
| 2015-03-19 | 7 | −0.3670 | 0.430 |
| 2015-03-26 | 11 | −0.2211 | 0.601 |
| 2015-03-31 | 15 | −0.3328 | 0.465 |
| 2015-04-01 | 5 | −0.0244 | 0.945 |
| 2015-04-10 | 2 | +0.0186 | 1.044 |

Two dates include two same-day tag streams (sw090a/sw090b and sw091a/sw091b). Matching is within Tag × REC, so the streams are never paired across tags; date is the unit for uncertainty, so each date contributes one cluster.

## Review-triggered audit

After the initial score, the review on [#2662](https://github.com/DenisSergeevitch/whales2human/pull/2662) identified overlapping calls and pairs that share one later outcome. These checks were not part of the frozen primary rule and are recorded as a post-score audit in [review-audit.md](../../experiments/spectral-reply/review-audit.md).

Of the 51 original pairs, 43 have at least one cue overlapping an annotated non-wearer coda, and four pairs point to the same later coda. Removing overlapping cues and matching again leaves 14 pairs across six dates. Two of those pairs share a later coda; excluding them leaves 12 pairs. This falls below the frozen floor of 30 pairs, so no adjusted effect is interpreted.

Across the seven original date means, the sample SD is 0.167 log10 and the standard error is 0.063. A rough 80%-power, two-sided 5% t approximation gives a smallest detectable effect near 0.208 log10, a latency ratio of about 1.62. This approximation is unstable with seven dates and is not the planned sign-flip power. A future study should plan power before looking at outcomes, require at least five non-overlapping pairs per date across six or more dates, and use new labelled encounters. The present label and role records are reused in [T-58](spectral-entry.md), which found no held-out forecast improvement for the next marked role.

## Limits and reproduction

The next annotated non-wearer coda is not an identified recipient. No coda within ten seconds is unobserved, not evidence of silence. Partial annotation, overlap, propagation, caller state, and shared activity can affect whether an event is recorded. The source dates are reused, and neither label nor outcome proves audibility or meaning.

Run the [independent score and recount](../../experiments/spectral-reply/README.md). Both check pinned input hashes and emit aggregate summaries only. No source rows, spectra, recordings, or local paths are included in this pull request.
