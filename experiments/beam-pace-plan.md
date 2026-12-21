# Does a rise in received level on A predict B speeding up?

[T02](../theories/current/array-pace.md) · @vezmenov · 21 December 2026 UTC.

A stronger click from another animal could mark a turn toward
a shared target before B accelerates. A turn relative to the
receiver, common fading or masking of a weak return could
also change levels. Test the next recorded interval only. No
proof of direction of a beam, reception at B, species or identity.

## Sources and split

- [BOMBYX](https://doi.org/10.1038/s41598-022-05917-1), Poupard
  et al. (2022). I examined both minutes and their pulse times
  while [checking #421](https://github.com/DenisSergeevitch/whales2human/pull/421#issuecomment-7897338917).
  Exploratory detector control. The authors describe one whale
  in clip 1, two in clip 2. Timing-only cues there are separate.
- Whalesafari Andenes [Bleik 2011](https://doi.org/10.17632/98j23jpzfn.2),
  CC BY 4.0, [Cosentino et al.](https://doi.org/10.1111/mms.70057).
  Usual clicks before orcas and after resurfacing. Develop on
  seconds 0–300, then check 300–3300 and 6000–8400 separately,
  resetting history. I have seen the description, file properties
  and the 4320–4800 s clang section in
  [#382](https://github.com/DenisSergeevitch/whales2human/pull/382).
  The new windows are unexamined. Count as one date.
- Separate survey [CCES](https://doi.org/10.25921/dyh7-sb91),
  [field methods](https://doi.org/10.25923/w5xx-jz73),
  [Adrift](https://github.com/SAEL-SWFSC/Adrift/tree/b2a26508f8e19e3606fb503770e9b51c05ca07d9).
  Drifts 4 and 17. First-minute Pm count 25–49 inclusive,
  excluding all recordings in [#279](https://github.com/DenisSergeevitch/whales2human/pull/279)
  and [#415](https://github.com/DenisSergeevitch/whales2human/pull/415).
  Expect 102 new recordings. Names and marker counts inspected.
  Use only seconds 60 onward for B anchors, with history in the
  same file. Report dates already in #415 separately from dates
  new to that study and disclose overlap with #279. No adjustment
  fitted within CCES. Use its scores for the decision, separate
  from both earlier sources.

## Assignment before prediction

Measure arrival delay on two sensors from normalized correlation.
Track distinct lag groups with four consecutive pulses each.
Require nonoverlapping pulses and reject echoes by testing for a
common delay and stretch in any three pairs as in #415. Additional
test suggested by the two-author-example contrast in #421.
Compare the strongest 3–10 ms peak of mean absolute normalized
autocorrelation of each four-click history, sensors separately.
Use 8 ms before to 20 ms after each pulse. Require agreement
within .20 ms across channels on both paths and at least .50 ms
between paths on each channel. These are features of waveforms.
Multipath and aspect can also change the peaks. Report the same
detector without this check and test it on the single-whale clip.
Freeze peak picking, tracking and exclusion details after pilot
waveforms and before scoring or inspecting later windows. Report
false splits, clipping, intervening arrivals and unresolved cases.

## Forecast

At B4 plus 50 ms, use the most recent A4 between 50 ms and
1.25 s before B4. All three prior gaps per path must be
0.30–1.40 s with largest/smallest ≤1.5. No detected B return
during processing. Take the next detected B within 1.5 s,
without using future regularity. Report missing and competing
returns. No inference of silence. Score absolute error in ms.

- Last repeats B's latest gap. Also report its three-gap median.
  Shared starts at Last, adding one eighth the change from A's
  first to second gap and one eighth of B's corresponding change.
  These control for both rhythms without A's latest level.
- A rise of ≥6 dB on **both** sensors over the median of the
  preceding three click levels predicts a gap 2% of Last shorter
  than Shared. Test the opposite, the same cue on B alone,
  the previous level change on A (A3 vs first two) and applying
  the correction to Last directly. Compare to moving always.
- Average within UTC date then equally across dates. Require
  ≥10 warnings and ≥10 other cases on at least three dates across
  both CCES deployments. Require ≥1 ms mean saving over Shared,
  beating Last and all controls, surviving every date and drift
  omission, a one-sided tail ≤.05 in 999 within-file circular
  warning rotations and positive saving even allowing unresolved
  cases the unfavorable maximum change in absolute error.
  Failure with support retires the rule. Insufficient coverage
  leaves it inconclusive. Show the largest group's influence,
  an independent recount, native checks and all failed attempts.
