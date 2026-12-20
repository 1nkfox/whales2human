# Does one regular train's change of pace predict another's next gap?

@vezmenov · 2026-12-20 · exploratory · [T02](../theories/current/shared-rhythm.md)

Two regular, simultaneous sonar trains can vary with common activity,
or each may simply keep its own pace. If A is speeding up or slowing
down, I predict a smaller change of the same sign in B's next gap.
This tests timing at a receiver. It asks about individual pulses in long
trains in Norway, unlike the tagged social series in [#5](https://github.com/DenisSergeevitch/whales2human/pull/5),
[#11](https://github.com/DenisSergeevitch/whales2human/pull/11),
[#19](https://github.com/DenisSergeevitch/whales2human/pull/19) or
[#22](https://github.com/DenisSergeevitch/whales2human/pull/22).
[F01](../theories/failed/rapid-invitation.md) looked for sudden breaks
and alignment, including a contradiction across buoys on 2 January.
We exclude that date. Its other Norway excerpts are unspecified.

## Split before inspecting the audio

Use [WhaleSonic S09](../SOURCES.md#s09-whalesonic), 100 kHz,
all four channels of Rec-B with Rec-D for independent path checks.
Use the archive's recording overview (sperm whales reported from
the start or prominent). I have seen descriptions, metadata and
checksums, and extracted audio. No detections or outcomes examined.
No species or individual labels for these pulses. Use dates as groups.

- Development only on 2023-12-15 21:24:43 UTC, first 60 s initially,
  up to 5 minutes for method development, Rec-C also available.
- Reserve 2023-12-01 01:20:59, 2023-12-07 08:22:00,
  2023-12-24 23:05:40, 2024-01-01 17:01:42, 2024-01-11 08:00:48.
  Use the same length from the start on each date, fixed after
  development and before screening any reserve date. Never replace
  an empty date. Check availability and document missing channels.

## Test

1. Design a repeatable transient detector and assign paths using
   inter-hydrophone delays on each buoy from the signal itself.
   Require two distinct, sustained paths *before* prediction. Support
   each by matching its own history on another buoy. Reject likely
   duplicates, ambiguous assignments, repeated echoes and irregular
   trains. Count abstentions. No selection by the A to B timing change.
   Commit detection, assignment and timing tolerances after development
   and before scoring reserved dates. Freeze before scoring development
   too. If the assignment fails, document the gap or a counterexample.
2. At a B pulse after three regular gaps, use B's median of those
   three as the baseline. For A, take its latest completed gap less
   than one A period ago relative to its preceding three-gap median.
   Multiply B's forecast by 1 plus 0.1 times A's fractional change,
   clipped at ±0.20 before multiplication by 0.1. Use only pulses
   available before prediction including cross-buoy checks and a
   processing margin. Choose one A by history support, never by
   performance. Forecast one B return once. Test up to 1.5 s, abstain
   on missing or ambiguous follow-up. Count these separately.
3. Primary score is mean absolute error in milliseconds on the same
   returns, averaged equally by date. Compare the opposite sign,
   B's own latest change and rotating A changes among eligible
   events within date (999 draws, seed 23, add-one tail). Show misses,
   every date, removing each date and the effect of any single train.
   Examine cross-receiver order and shifts in case of a shared path.
   Independent recount of the decisive cases or calculation.
4. A candidate needs at least 20 returns on each of at least four
   reserved dates, ≥0.1 ms improvement on average, positive savings on
   each eligible date and after dropping any one, beating both rivals
   and rotation tail ≤.05. Nonpositive average gain with support retires
   this rule. Otherwise inconclusive. Keep coverage and path failures
   separate from evidence against a response.

Replay target with Python 3, h5py, NumPy and SciPy, original files
outside the checkout. Publish precise excerpts, hashes, implementation
and invocation. There is no way here to certify hearing, identity or
intent. Even an accurate forecast could follow shared foraging activity.
