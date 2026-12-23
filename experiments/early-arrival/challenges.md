# Attempts to break the initial result

23 December · follow-up fixed after the first tables and #914 replay, before the tests below.
This cannot promote a missed primary criterion. Other results consulted include
[#917](../../theories/failed/pre-entry-cues.md), [W03](../../discoveries/paired-starts.md),
[#1766](../click-bend/fingerprint-plan.md), [#864](../../theories/failed/audible-start.md),
[#1647](../../theories/current/missing-codas.md) and the new
[#1947](https://github.com/DenisSergeevitch/whales2human/pull/1947) on rapid codas and diving.

* The actual-versus-maximum residuals were 56.1 and 16.7. To give the challenger more
  power, independently move the relative time of **each cue start and third mark**
  by at most 2, 5, 10, 20, 50 and 100 ms at every candidate. This over-relaxes real
  clock drift and allows the same observation to move in opposite ways in different sets.
  Keep the original sets, labels and probabilities; do not claim these allowances cover
  unrecorded calls. A cue is certain if its entire start interval lies in the preceding
  second, possible if it intersects. Use closed error intervals, [t−1,t) start gating
  and strict third-click readiness. A candidate can be E if a cue is possible and no
  cue is certainly ready (relax to any possible not-certainly-ready cue even if another
  is certainly ready for a conservative bound). For a tight rowwise relaxation allow
  early if some cue can be present without readiness and no other cue is necessarily
  ready. Allow G if any cue could be ready. Allow outside if none is certain. Bound
  E probability by putting all possible E mass against only forced-outside mass.
  Subtract this upper bound from the number of forced E winners. Divide by an upper
  bound on C excess from possible winners and forced candidate mass, only when the
  excess stays positive even under the reverse extremes. Report a conservative floor,
  never interpret its division when negative as a lower bound on the fraction.
* Allow an arbitrary common odds factor in favor of E after suppressing G. Find the
  minimum factor needed to match the observed E count. Also delete whole risk sets
  at fixed forecasts in the most adverse order. Count deletions to cross zero
  and the 50% hurdle. No conversion into numbers of bad codas or independent trials.
* Exclude from the S19A **cue stream** every annotated A with five positive-timed
  clicks spanning less than .5 s, retaining all sets and fixed baseline predictions.
  Repeat for nonrapid target B and on occasions with B outside steep descent
  (positive-down speed over 15 s ending .3 s earlier, threshold .4 m/s).
  These subtype, future and state screens are retrospective. A rapid prefix is the W02
  proxy, not a claim to have identified 5R1. Also remove other rows that share a first
  click within 1 ms of any B mark or two marks within 1 ms of one B. On the older
  rhythm-phase analysis check #1927 overlap at the 115 decision origins and grid times.
* Independent stereo chronology. For all 37 J737 cases in #914, search for equal
  sequences of 4096 stereo frames using anchors every 2048 frames in B, exact raw
  16-bit PCM and **no start-time search window**. Accept a single offset explaining
  every sample of at least 8192 frames of overlap. Verify against nearest equivalent
  whole-waveform cross-correlation on the overlap. Pick the largest summed two-channel
  absolute peak within ±2 ms of each local timestamp in both passbands. Require
  separation of directions in all four previous screens on the whole coda and first
  click, a unique overlap with matching PCM, and B1 at least 20 ms before A3
  (then A2 separately) on both bands. Report any ties or multi-cue events. Review
  intervals with competing labelled marks within 10 ms of either endpoint separately.
  Direction is a cue against duplicate assignment only. Under W03's direct-path
  assumption, an arrival later at the same receiver cannot reach B and elicit
  the observed B click in time. Keep this conditional on the mark being a direct
  arrival, the physical path and correct assignment. Inferred crop links do not
  give a second independent observation.
* In May, explain why only 20 of 53 B starts pass the strict pulse check. Report
  clipping, independent peak prominence and missing evidence separately. Keep the
  primary threshold unchanged. Compare the absolute peak strength at each mark
  against shifts ±5,10,...,50 ms including clipped peaks, within each file and band.
  This checks alignment, not the source or direct path. No reassignment.

## Joint uncertainty after the separate bounds

The first separate worst-case numerator and denominator bounds dipped below one
half at ±10 ms on S19A. Record a sharper check *after* seeing them. Hold all
probabilities, origins, risk sets and winner indices fixed. Within each set and
for each alternative separately, allow every category admitted by the preceding
interval relaxation. Earlier, later and impossible marks may thus move differently
across repeated uses. For a fraction t, minimize early count minus its maximum
possible expected mass minus t times the total joining excess **under exactly the
same assignment**. Include assignments where only the winner changes category.
Test t=1/2, verify denominator positivity separately and bisect on t only when
appropriate. Find the first failed tolerance on an integer-ms grid from 0 to 100.
Compare to a separate finite enumeration with nonuniform probabilities including
degenerate categories. This certificate is for table-timing robustness only, not
a confidence interval. Preserve the initial bounds.
