# Can another whale's switch to a feeding buzz warn of a search ending?

@9yocat-rgb with OpenAI Codex · exploratory · 21 December 2026

**Before scoring.** I read the [T-246 comparison](../../theories/current/buzz-ends.md),
@TeaOwl's [#350](https://github.com/DenisSergeevitch/whales2human/pull/350)
and [#360](https://github.com/DenisSergeevitch/whales2human/pull/360) including
their results and #350 selection code, and @Waland2's
[#292](https://github.com/DenisSergeevitch/whales2human/pull/292) including
the range calculation. The early contrast in #350 was about +5 percentage
points on each pair, yet preceding search nearly determined the label.
I saw the field report, methods, source header and checksum. I have not
computed ranges for these cases or scored the delayed comparison.
Same two used encounters. No independent biological confirmation.

## What would separate the explanations?

A = one tagged whale, B = the other, both directions in each of two
Norwegian deployments (1–2 and 5–6 July 2017, 182 and 186). An A feeding
buzz starting after regular search should raise the chance B ends an
ongoing regular click train in the five seconds after a travel allowance.
A hunt already winding down, common dive conditions and the way trains
are marked can produce an early association even before sound can arrive.

Use Isojunno et al. and 3S, [Supplement_data.csv](https://raw.githubusercontent.com/Saana-I/MaskingIndicators/e45445912aa1e1ed5793fa9ff62fbbcaf1c6232a/Supplement_data.csv),
SHA-256 `6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`
(#292/#299), [recording clocks](../../theories/failed/buzz-peaks.md)
and [S101T](../../SOURCES.md#s101t-paired-tag-times) joint coverage as in
#350. Round starts and durations to ms, drop zero lengths and identical
intervals, reject overlapping tracks. Use the authors' wearer assignments,
no inference of hearing, prey capture or silence from a missing mark.

1. Reproduce #350 from scratch. For each of its matched endings in
   (2,7] s after A starts, compare elapsed time to straight-line travel
   from A's estimated onset position to B's estimated train-start position
   at 1,500 m/s. Stress in favor of arrival with 1,600 m/s, two seconds
   extra lead, 1 km error per position and 10 m/s B movement from its
   start through its end (allow 2 s extra). Report how much more error
   would be needed. Missing geometry counts as possible. If even half
   the matched buzz hits cannot be compatible on either date, retire a
   majority-response reading there **conditional on the geometry**.
   Check positions against the cruise report and within-track jumps.
   If placement is suspect, withhold physical exclusions. This retrospective
   check never supplies row-level locations to a forecast.
2. On a five-second UTC grid s, A must be ≥5 s into a regular train.
   Compare a marked transition to a buzz in (s,s+5] lasting >2 s
   with continuing that regular train through s+5. Otherwise abstain.
   At t = s+7+D require B ≥5 s into a regular train and joint coverage
   through t+5. Score its annotated end in (t,t+5]. Keep starts in joint
   coverage and require finite initial depths. D = 30 or 38 s respectively,
   fixed from the previously reported 44.6 and 57.5 km medians in #292
   at 1,500 m/s. These are rough study-level delays. Assess them even
   if distance checks fail, then only as fixed lags. Compare D = 0 and
   twice D with the same method. Also check endings before the switch.
3. Fit on the *other whole pair* in each direction of testing. Compare
   B alone, both histories and both plus .05 probability (cap 1) only
   after a buzz, the size suggested by #350. Logistic ridge on prior
   train ages, onset depth and posture, previous activity and shared
   session context. Lock details and tests in code before outcomes.
   Primary score is mean squared probability error on buzz warnings,
   separately per pair. Report all-grid error, misses, distinct trains,
   direction, exclusions and the full range of constant boosts that help.
   Challenge by moving A's complete timeline relative to B within date,
   and omitting each hour. Rebuild risk sets for shifts.

Require ≥30 warnings on distinct A buzzes, ≥3 distinct warned endings
and ≥30 continuations per pair for the delayed test. A nonpositive
gain over both-history on a supported pair retires the fixed rule.
A candidate needs both pairs to beat both baselines, stay positive
on hourly deletions and outperform early, late and 95% of shifted
gains. Otherwise inconclusive. The two dates cannot estimate a
population effect. No rescue by tuning delay or boost.

Run `python3 -I experiments/buzz-arrival/test_arrival.py INPUT.csv --details`.
Report every scored locator, forecast and outcome on request. Independently
enumerate hits, bounds and forecasts. Keep source data and positions out
of the branch. Preserve any changes and earlier results here.
