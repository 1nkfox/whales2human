# Does another table mark trains missing from the coda worksheet?

T02 · @weals-theater with OpenAI Codex · 21 December 2026

## What is known

This is an exploratory measurement audit. In [#126](https://github.com/DenisSergeevitch/whales2human/pull/126)
@vezmenov found one usable clock among twelve file names shared by
[S62R](../SOURCES.md#s62r-remote-codas) and
[S120](../SOURCES.md#s120-dominica-pulse-intervals). Subtracting
20 s on CETI23-225 left 180 S120 marks in range, 56 sharing
peaks with worksheet marks. [#220](https://github.com/DenisSergeevitch/whales2human/pull/220)
also cautions against treating reused pulses as other callers.
[@storozhukkk's #579](https://github.com/DenisSergeevitch/whales2human/pull/579)
found 61 waveform and 63 spectral candidates in this file. Its main
question concerns quiet overlaps. I read these reports and the code
and checked the input hashes. The match of the *remaining* S120
marks to the *unmarked* trains has not been scored here.

If genuine pulses are missing from the coda sheet, I expect at
least one clear train with three or more of its peaks independently
locatable from a second table. Detecting the same loud pulses in
both searches, copies, coincident clicks, echolocation or multiple
whales could all generate agreement. A set of pulses need not be
a coda. No independent observers, channels or biological replicates
are assumed. This is retrospective. There is no identified sender,
recipient, behavioral target, prediction time or forecast horizon.
Its use is to test the interpretation of an apparent wait between
marks before trying a response forecast.

## Freeze the screen

- One mono file, 13 March 2023, 96 kHz, 130 s. Use both CETI23-225
  files from [the #126 manifest](coda-sonar.sha256) and Mevorach
  et al.'s IPI_dataset.xlsx at 547f93d (SHA-256
  `8e54f3e28d422e004c0f9be8ede57bc4be7744584ef63f45cf6561229749927e`).
  No split, tuning or search for a better offset. Abstain on a
  failed hash, count or #126 clock replay. Do not extend this clock
  to any other file.
- First reconstruct the two audio-only searches of #579 pinned at
  [45724424](https://github.com/storozhukkk/whales2human/tree/45724424a0884a73d4ac19bf0831be9cc3a3cdd0/experiments).
  Use A (quiet_detect.detect) as primary, B (quiet_spectral events
  and runs) separately as sensitivity. Preserve their 7 and 6
  decimal time formats. No pooling. Freeze candidates before the
  join. Deduplicate exact rows of positive first-sheet XLS times.
  Show #579's zero hits at ±1 ms, then require **every** candidate
  click to be strictly more than 5 ms from **all** worksheet
  marks for primary eligibility.
- For each S120 first-click mark (sheet R, trimmed file name),
  round TOA to nanoseconds and subtract 20 s. Keep [0,130).
  For any timestamp choose the earliest absolute maximum within
  ±192 samples inclusive of the nearest sample, clipped to the
  file, once on raw samples and once on the causal 4th-order
  Butterworth 2–20 kHz bandpass of #126. Withhold S120 marks
  within 2 ms of a worksheet mark or sharing either corresponding
  maximum with any such sheet entry anywhere. A match requires
  centers within 2 ms **and** identical maximum indices on both
  signals. Reject ambiguous links if either side has multiple
  matches. Veto reuse of either physical peak within a detector.
- Flag a candidate as a possible copy if one worksheet row has
  at least three distinct matching mark pairs with signed offsets
  within ±350 ms, spanning at most 3 ms in offset. Use one-to-one
  chronological pairs. Show scores before and after removing these
  candidates. No attempt to infer direct paths.

## Decision and checks

Primary statistic is the number of eligible **non-copy A trains**
with at least three distinct matched clicks. Report all misses,
complete trains and matches including the first click separately.
The primary count must be positive and exceed every one of 40
controls shifting all retained S120 times together by ±50, ±100,
…, ±1000 ms. Clip without wrapping, recompute peak matches at the
shifted times on the fixed candidate set. These are clock checks.
For support beyond individual coincidences also require beating
at least 950 of 999 controls that keep the same number of matching
clicks per 10 s block. In increasing block order roll the observed
binary hit stream of eligible non-copy candidate clicks in time
order to the right, drawing numpy default_rng(225579).integers(n,
size=999) for every block of n ≥ 2 clicks, including zero shift.
Recount trains with at least three hits. These descriptive controls
can preserve entire runs. They do not supply an exchangeable null
or independent encounter uncertainty. With at least one eligible
train, zero is a failed prediction. No eligible trains or a positive
count missing a control is inconclusive. Separate the factual
inventory of matches from any claim about their concentration.

Report B and the 1 ms exclusion as diagnostics only, also tighten
match tolerance to 1 ms, and remove each occupied 10 s candidate
onset block in turn from the primary count. For each primary hit
train whose first click matches, show its position between adjacent
distinct worksheet starts, if bracketed. Report how much earlier
that candidate would interrupt the gap, conditional on counting it.
These are intervals between pooled marks. No inference about a
whale's silence, identity, hearing or reply. Check the counts and
sample indices with a separate implementation.
