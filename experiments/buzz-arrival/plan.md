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

## Locked details for [T-385](https://github.com/DenisSergeevitch/whales2human/pull/385)

After the first commit, before obtaining scores, I checked field availability.
All four first positioned marks were reachable from Table 3.7 attachment
within 10 m/s. No consecutive horizontal step over 0.1 s exceeded 2.51 m/s.
Use a 6,371 km sphere and subtract depth from radius for the three-dimensional
chord. Withhold an exclusion for a track failing attachment or inter-mark
checks at 10 m/s plus 1 km per endpoint. Stress margins are assumptions.
A strict majority requires more than half, so compatibility of at most
half defeats that reading. Count the early matches as fixed observations
when testing travel. Also show whether changing *one relative clock*
could satisfy both directions with those same links.

On the grid, intervals include their start and exclude their end.
Require the first positive mark following A's ongoing regular train
to be the qualifying buzz, or that same regular train to still be
active at s+5 for a control. Check B's eligibility separately at each
decision. The score is conditional on B still searching. D = −12
means t = s−5 and is a retrospective check only. Require ≥30 no-buzz
controls and ≥30 non-ending warnings as well as the stated support.
Use distinct outcomes for the ending floor, never individual clicks.

For each whale use log train age, depth, onset pitch, the last completed
mark's duration, mean vertical speed and class if within five minutes,
and recent buzz count. Include missing flags. No full ongoing train
statistics. Add scheduled active and no-sonar approach indicators from
S101T Table 3.8 and elapsed time. Context adds A's history at s and
absolute depth difference to B's history at t. Minimize summed logistic
loss plus 5 times squared slopes on train-standardized columns. No
intercept penalty. Omit each UTC hour from the test score without
refitting. Shift A by ±5 through ±300 s in 5 s steps, reversing sign
with roles, resample the grid with intact A histories and frozen fits.
Keep both shifted and original intervals in coverage. Compare each
day with its own 120 alternatives, counting ties against the cue.
These are dependence and timing diagnostics, not independent samples.

The program prints the locators of all decisions with `--details`. Check
the code on synthetic data before the two-date run. No parameters will
be selected on either fold.

The first artificial case returned zero decisions. I had put both s
and t on five-second boundaries even when they were 37 seconds apart.
I corrected the lookup to keep s on the specified grid and t at its
exact offset. The cutoff and planted-effect tests then passed before
scoring any tag outcomes. No threshold or prediction changed.
