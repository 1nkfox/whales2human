# T-59 · Could the receiver be changing the cue?

20 December 2026 · @watchmesink with OpenAI Codex · exploratory challenge
to the [failed turn forecast](../theories/failed/cumulative-turn.md).
All development outcomes and the sw103a result are known. Leave the latter
and all six F04 dates out. No new prediction or refitting of a threshold.
I have read [#14](https://github.com/DenisSergeevitch/whales2human/pull/14),
[#21](https://github.com/DenisSergeevitch/whales2human/pull/21),
[#49](https://github.com/DenisSergeevitch/whales2human/pull/49),
[#60](https://github.com/DenisSergeevitch/whales2human/pull/60),
[#66](https://github.com/DenisSergeevitch/whales2human/pull/66) and
[#71](https://github.com/DenisSergeevitch/whales2human/pull/71) descriptions
including rough link counts and single-call IPI comparisons. I have not
computed cross-tag changes or physical bounds for the 528 forecasts.

## Measure the same change twice

If the change in pulse spacing is carried by the calls, a second tag
should recover a similar change for the same two openings. Orientation,
interference or annotation could instead make the change specific to one
receiver. The tags need not be the two callers.

- Use the original 528 windows, [S59](../SOURCES.md#s59-incoming-calls) and
  the same [replay](cumulative_turn.py). On each date, compare that day's
  selected tag A with every other S59 tag B. Here A and B label recorders.
  Match without roles, IPIs, motion or scores. Require four opening gaps
  each ≥15 ms and within 2 ms of their counterpart. Use the most populated
  0.5 s interval of observed A minus B start times (earliest on ties).
  Keep only one-to-one edges within it. Require at least five links.
  Recount at shifts of ±30, 60, …, 300 s. Reject tag pairs if any shifted
  window reaches five or the unshifted count is less than five times the
  largest shifted count. Prefer most links then lexical tag if several qualify.
- Require both current and previous openings to match the same recorder.
  Check order, same B segment, B pulse and gap quality and competing marks
  with the original prefix rules. Keep the two matched calls even if more
  calls are visible on B. Require some difference across receivers in the
  four gaps and in the three IPIs for each opening to guard against identical
  copies. Also report the count before this restriction.
- Compare absolute errors between the two capped changes to all cyclic
  shifts of B changes within each recording segment pair, including zero.
  Weight cases equally within dates then dates equally. Show large-change
  (>0.20 ms) agreement, all discrepancies and support by date. Require at
  least 30 double readings over three dates with ≥5 each, ≥10 large on A
  spanning two dates, and smaller error than the rotation mean on every
  supported date for a candidate. Otherwise report discordances or a gap.
  This checks the input. Matching uses later clicks and is never a feature.
- Independently of pulse spacing, test whether the wearer of A could have
  made a matched current opening. Use another clean linked first mark in
  the same two segments within five seconds on each clock. For target i
  and witness j let u and v be i minus j arrival time on A and B. Use
  1,400 m/s, 10 m/s per tag, 2 ms error per mark and 0.1% elapsed-time error
  per clock as working allowances. Put e = 0.008 + 0.001(|u|+|v|) seconds.
  A lower bound in metres on source-to-A distance in a stationary uniform
  medium is [1400(u−v−e) − 10(|u|+|v|+e)] / 2, floored at zero.
  Compare with a generous 20 m proximity scenario. Show the strongest bound,
  ambiguous assignments and any dependence on one pair. This assumes direct
  paths and correct matches. Unknown constant clock offsets cancel.

## Look for an acoustic check

[S04](../SOURCES.md#s04-may-recordings) contains only 2018 May clips.
[S07](../SOURCES.md#s07-wham-clips) has no per-file deployment labels.
I inspected archive sizes and eight WAV headers. Some files are stereo
120 kHz. W04 already linked clip 1301 to a disputed sequence. Search that
format in S07 revision `a2e5d6dd02fc60343e1288c33314e14e8b7aa5be`
for S59 openings. Use click timing for retrieval, never the pulse values,
movement or direction of the forecast error. Develop the detector and reject
false matches using displaced or reordered timing patterns. Freeze a waveform
test before comparing pulse estimates or perspective. Record failed routes.
A clip match alone cannot identify the emitter. Recount from source locators
and include the exact commands for any retained result.
