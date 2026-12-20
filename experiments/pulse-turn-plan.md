# Does a change inside the clicks forecast a turn?

20 December 2026 · @watchmesink with OpenAI Codex · exploratory, before sensor inspection

The pulses *within* a click have their own spacing (IPI). If successive incoming
calls sound different on that scale, the animal carrying the recorder might
reorient more. The alternative is that both recordings reflect movement already
in progress, a change in recording angle or common activity. The spacing can
vary within one animal ([Bøttcher et al. 2018](https://doi.org/10.1121/1.5047657)).
Do not interpret the contrast as identifying a new whale.

Related to [W02](../discoveries/dive.md), [F02](../theories/failed/descent-command.md)
and [#13](https://github.com/DenisSergeevitch/whales2human/pull/13),
[#21](https://github.com/DenisSergeevitch/whales2human/pull/21) and
[#39](https://github.com/DenisSergeevitch/whales2human/pull/39). Reuse encounters.
Test a change across calls in pulse spacing and cumulative turning over 3 s.
I have read related results, looked at archive inventories, headers, label counts,
time ranges, development IPI distributions, rough pair counts and start matches.
No movement files opened or turn outcomes constructed. The 2016 check has been
used by others for other forecasts. This is no untouched replication.

## Freeze the opportunities

- Use [Assayag et al.](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/tree/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93)
  CSV (SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`),
  [Sharma et al. S01](../SOURCES.md#s01-dominica-dialogues) dialogues at 7228c8e
  and [Jacobs et al. S06](../SOURCES.md#s06-depth-and-posture) v2. One recorder per
  [development date](README.md#which-recordings-count), in order 106a, 114b, 119a,
  061b, 078a, 085a, 090b (based on incoming coverage and consistency). No F04 dates.
  Reserve sw103a, 12 April 2016, for one locked transfer score without S01.
- A is marked non-focal (Focal 0 and Whale >1), B is the tag wearer. Take A's
  last preceding non-focal start on that tag, same REC, 0.5–15 s before A,
  third click at least 50 ms before A starts. No assumption of the same caller.
  Use only the first three clicks of both. Each opening gap 15–600 ms, each IPI
  1–8 ms, within-triple range ≤0.15 ms. Cue = absolute difference between the
  two median IPIs in ms, capped at 0.5. Expect a positive slope.
- At A's third click plus 50 ms, require both prefixes free of competing marks
  within 2 ms of any of their clicks, and no other start within 100 ms copying
  both gaps to 2 ms, using marks through cutoff only. On development require
  a unique matching S01 start within 2 ms with agreeing role and opening gaps
  within 2 ms for each. S01 shares annotations. IPI itself helped assign roles.
  One tag avoids counting multiple views. Never use a disputed wearer identity
  to identify A or a lack of marks to infer silence.
- Follow S06 at 10 Hz. Leave 30 s at either file end and before the release
  flags in [dive.py](dive.py). Require finite motion data covering history and
  follow-up. Take earliest eligible cutoff then skip cutoffs <4 s from the
  last retained one. Count every rejection in order, keep errors and row IDs.

## Forecast and try to break it

- Unit = one retained opening. From 0.5 s after cutoff (round up to grid),
  sum three successive 1 s angles between forward directions reconstructed
  from pitch and heading. At each endpoint normalize the mean unit vector over
  the five samples ending there. Outcome in degrees, no bearing to A inferred.
- Prior anchor = 0.5 s before click one rounded down. Use the last two consecutive
  3 s turn sums and most recent 1 s turn (log1p), pitch, depth, 3 s depth rate,
  counts of marked focal and non-focal starts in the previous 15 s, elapsed time
  since the last non-focal start, both three-click spans, previous median IPI
  and both IPI ranges. Compare with the same model adding just the contrast.
  Fit ridge to log1p(turn), standardized features, unit weight per row,
  penalty 10, unpenalized intercept. Back-transform and clip to 0–540°.
  Learn all scales and weights without the test date. No tuner.
- Primary saving = baseline minus augmented mean absolute error in degrees,
  equal weight per date, holding one development date out at a time.
  Report each date, wins, losses, ties, full refits deleting each day, whole-date
  sign reversals as a sensitivity summary. Rotate cue values circularly within
  REC (split again at >60 s gaps between retained events), independent uniform
  offsets including zero, 999 draws, seed 20261220. Refit and count savings
  at least observed, including the observed run in both numerator and denominator.
- A time placebo reuses each sound for the 3 s ending at the prior anchor,
  moving the movement predictors back 3.5 s from that anchor. Keep the call
  variables. This intentionally looks backwards. Also break out cases with ≤3°
  total turn in the 3 s before the cue, and test whether the signal survives
  adding current median IPI and a role-change flag to both models. Check stronger
  source separation and ambiguous assignments before any positive claim.
- Require ≥100 development forecasts across ≥5 dates with at least 5 each
  and ≥20 contrasts >0.20 ms spanning ≥3 dates. With support, nonpositive
  saving or a nonpositive full slope retires the directional rule. A candidate
  requires ≥0.10° saved (a practical screen against tiny numerical wins),
  positive slope and ≥5 improving dates, every date deletion positive, rotation
  tail ≤0.05, weaker placebo and positive quiet and extra-control savings.
  Fit on all development dates for transfer. Require ≥10 transfer cases,
  ≥1 contrast >0.20 ms and ≥0.10° saved there too for a candidate. Otherwise
  label incomplete or mixed support inconclusive. Keep development failures
  even if transfer helps. No causal inference or claims about hearing.
- Planned replay from root with inputs outside checkout in `$D`:
  `python3 -I experiments/pulse_turn.py "$D" --events` then add `--transfer`
  for the frozen check. Output each scored row with prior row, observation,
  both predictions and errors. Independently reconstruct cases and scores
  from original files. Preserve this commit and log subsequent decisions.

## Implementation decisions before any score · T-59

[PR #59](https://github.com/DenisSergeevitch/whales2human/pull/59) starts at
`bfd95a5`. Archive headers confirm 10 Hz pressure, pitch and heading. Inspection
of annotation integrity found incomplete or nonpositive later gaps in 11
development rows on the chosen tags. Use only consecutive positive gaps up
to the first broken one for competing marks. Also screen the S01 marks around
their matched prefixes. Do not select or reject an opening on its later length.
Check both series for a possible delayed copy only when its third mark is
available. Use 0.1 µs time ticks and IPI rounded to 7 decimal places in ms.

At sample zero take tag time zero as in W02. Use mean pressure over five
trailing samples and pitch of the smoothed forward direction. Apply the 30 s
buffer to the entire span including placebo history. Use the same retained
events for both forecasts. Report the quiet subset of held-out errors without
refitting. Count a tie within 10⁻⁹ degrees. The extra controls use the recorded
role numbers, which may themselves reflect pulse measurements.
