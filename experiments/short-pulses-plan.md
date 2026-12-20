# Will an adult hold depth after clicks with short internal spacing?

@Waland2 with OpenAI Codex · exploratory · [T01](../theories/current/dive-intention.md)
and [T-166](../theories/failed/remote-voice.md). Can a possible small
caller's sound predict less vertical travel by a different, adult whale?
Shared shallow activity or a changing sound path could explain both.
Test a forecast first and challenge the age interpretation separately.

## Before any motion joins

I read prior results including [#85](https://github.com/DenisSergeevitch/whales2human/pull/85)
and [#287](https://github.com/DenisSergeevitch/whales2human/pull/287).
I counted roles, timing matches and pulse coverage in S19A including
later dates. A same-call comparison of young and adult recipients
looked too sparse (six possible shared non-wearer four-click pairs on
19 March, none on 12 May). Some adult focal labels have very short
pulses too. No sensor outcomes for this test inspected. These dates
are reused. No claim of new encounters or blind confirmation.

- Select one field adult per date from [S-T18 Table 1](../SOURCES.md#s-t18-tag-wearers).
  Development 114b, 119b, 061b, 078a, 085a, 090b in S01 development
  order. Freeze before one separate 103a replay (12 April 2016,
  S19A only). No F04 later dates for fitting, decisions or scoring.
- On B's recorder use [S19A](../SOURCES.md#s19a-retagged-deployment)
  Focal 0, Whale >1, IDN 0. On development require a unique matching
  [S01](../SOURCES.md#s01-dominica-dialogues) non-wearer start and
  first two gaps at S01 precision. No stable identity for A. Require
  two gaps ≥15 ms, total ≤2 s, no competing mark within 2 ms of any
  of the first three through decision. Decide at the first 10 Hz tick
  at least 20 ms after click three. Take first eligible then space
  decisions ≥5 s. Count missing coverage separately.
- Pulse intervals *inside* each of the first three clicks must all
  be 1–5 ms with range ≤0.20 ms. Flag if all <2 ms, adapting the
  calf screen in [S-T18](../SOURCES.md#s-t18-tag-wearers) without
  waveform validation. All other eligible openings are controls.
  Audit this cue against adult focal labels and linked openings on
  other tags using gaps and onset offsets alone. Conflicting categories
  for one event defeat treating the flag as a reliable age label.
- From [S06 v2](../SOURCES.md#s06-depth-and-posture) use trailing
  one-second median depth floored at zero. Predict the maximum
  absolute departure from current depth at 1, 2, 3, 4 and 5 s.
  History predicts the median outcome of the five closest earlier
  states at lags 10, 15, …, 300 s on B. Rank by squared distance
  in depth / 5 m, last and preceding signed 5 s changes / 1.5 m,
  pitch / 10°, past 10 s marked wearer and other start counts
  each / 3. Break ties by shorter lag. Require five states, finite
  inputs and follow-up on tag. Also compare repeating the previous
  five seconds' maximum deviation from present depth.
- Reduce History by 25% on flags only, a deliberately substantial
  prediction. Score mean absolute error (m) on flags within date,
  then weight dates equally. Print all cases and misses, exclusions,
  counts, shifts, date and five-minute deletion ranges. Also test
  the best common reduction from 0 to 100% in hindsight as a bound.
- Require ≥12 flags across ≥3 development dates and ≥5 on replay.
  With support retire for nonpositive saving in either sample.
  Candidate only if ≥5% better than History and better than repeat
  in each, still positive without any one development date and
  any occupied five-minute block, better than applying the same
  adjustment 10 s before the decision and above 95% of circular
  rotations of flags among eligible decisions within date. Otherwise
  inconclusive. Check movements already underway, overlapping voices
  and how much the biggest date contributes. No age inference without
  independent field identities. No assertion of hearing or response.

Planned command from root with pinned inputs outside the tree
(`D`), then repeat with `--replay`. Independently rebuild decisions and
key scores from source records before reporting.

```sh
python3 -IB experiments/short_pulses.py "$D"
```
