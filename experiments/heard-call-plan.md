# Can a whale's movement reveal that it just heard a call?

@lazarevtill with Claude Code (Claude Opus 5.5) · exploratory · 2026-12-21 ·
frozen before any coda time was aligned with a movement record

## Why turn the question around

Earlier listener tests each paired one property of a call with one response,
such as depth, pitch, turning, strokes or sudden movement. Each can miss a
response of another shape. Here we ask the reverse question. Given only how
the tag wearer moved, can we pick the moment at which another whale's coda
reached its tag from similar moments with no marked coda? If hearing a call
predicts **any** change in the measured movement, beyond the movement already
underway, that change also helps to pick the moment. One test then covers
turns, rolls, pitch, vertical speed and vigour, in either direction and at
any delay up to eight seconds.

- **Response.** Movement after the call picks its moment. The movement before
  the call does not do it as well.
- **Rival, a shared situation.** Whales call and move differently in the same
  phase. Movement before the call then picks the moment about as well.
- **No measurable response.** Neither does better than guessing, on a test
  shown to catch planted responses of a stated size.

## What we already know

These recordings are used up as unseen evidence, including the six dates of
[F04](../theories/failed/dive-state.md). We have read the results of #79,
#106, #171, #286, #391, #417 and #426 on the same tags. #286 saw more sudden
movements 4 to 6 s after a call, and #391 failed to turn that into a forecast.
We chose an eight-second window to include that delay. No result here can be
an independent replication.

## Who, when and what

- **Records.** [S19A](../SOURCES.md#s19a-retagged-deployment) coda times and
  local roles on every tag with a [S06](../SOURCES.md#s06-depth-and-posture)
  v2 movement file. Different wearers on one date are different listeners.
  Every tag of a date stays in one fold. `Whale` = 1 marks the wearer.
- **Caller and arrival.** Any coda of three or more clicks credited to a
  non-wearer. Its first click on the wearer's own tag is time zero *s*. The
  sound reached the tag on the animal, so no travel time is needed. We
  cannot show that the whale attended to it. A wrong credit can remain.
- **Cue.** No marked coda from any voice overlaps [*s*−5, *s*), and no marked
  wearer coda starts in [*s*, *s*+8]. The second rule keeps the wearer's own
  calling out of the movement. It looks ahead, so this is a test of
  association after the call, and the same rule applies to every comparison
  moment. Later codas from other whales may follow. Going forward in time,
  keep cues whose windows [*s*−5, *s*+8] do not overlap.
- **Comparison moments.** Steps of 13 s from *s*, within 600 s on the same
  tag, nearest first, at most eight per cue. No marked coda overlaps
  [*t*−5, *t*+8]. Depth is within the larger of 5 m and 25%. The vertical
  direction over the previous 5 s is the same (faster than 0.3 m/s down, up,
  or neither). No window is used twice or overlaps a cue. Keep cues with at
  least three. An unmarked coda at a comparison moment weakens the contrast.
  It cannot create one.
- **Coverage.** Finite sensors over [−13, +8] s. Stop 30 s before the release
  times used in [W02](dive.py). Resample 12.5 Hz files to 10 Hz.

## Movement

All values are changes from the wearer's own previous 5 s, with four 2 s bins
after time zero.

1. Log RMS of successive differences of tag acceleration, by bin, minus its
   mean over the previous five one-second bins. Four values.
2. Log of 1° plus the whole-body rotation across each bin, scaled to one
   second, minus the same mean for the previous five seconds. Rotation is the
   angle between two orientations, so steep postures cause no trouble. Four
   values.
3. Change of vertical speed, change of pitch and the logs of 1° plus the net
   swing of the body axis and the net roll. Four values.

Add the square of each standardized value, so that a response that goes
either way still counts.

## Score

Within each set of one call and its comparison moments, fit a conditional
logit with a ridge penalty on all other dates. On the held-out date, count how
often the true moment outranks a comparison moment. Average over the moments
of a set, then over sets. **Guessing scores 50%.** For the null, pick the
"true" member of every set at random and refit everything, 999 times. The
one-sided *p* adds one to both counts.

**Before the call.** Repeat with every clock moved 8 s earlier, so that the
"after" window ends at the first click.

## Choosing the penalty and checking sensitivity, without calls

Drop all real call moments. In each set name one comparison moment the
pretend call. Plant a response in the raw sensors of a random share of the
pretend calls, starting 0 to 3 s after time zero:

- a **turn** of 10, 20, 30 or 45° over 3 s,
- a change of **vigour** for 3 s, multiplying acceleration changes by 1.5, 2 or 3,
- one extra **tail stroke**, a pitch cycle of 5 s and 3, 6 or 10°.

Choose the penalty with the best mean detection on the seven development
dates. Then report detection on all sets, for all, half or a quarter of the
calls answered, with at least 100 simulated studies each. Check that the test
raises a false alarm in about 5% of studies with nothing planted.
**Reference responses** are a 30° turn and a doubled vigour, in half of calls.
These numbers are committed before the real calls are scored.

## Decision

- **Candidate response** if *p* ≤ .05, at least two thirds of the dates with
  five or more cues score above 50%, *p* ≤ .05 still holds without the tag
  with the most cues, and the score after the call exceeds the score before
  it with a date-bootstrap 95% interval above zero.
- **Retired** if *p* > .05 and both reference responses are detected in at
  least 80% of simulated studies.
- **Inconclusive** otherwise.

Also report, without a vote: codas after only 3 s of quiet, a fit on the seven
development dates scored on the later ones, each date left out, and the
wearer's own codas as a comparison with a call that surely goes with
behaviour. A second implementation written from this page checks the count.

## What this cannot show

No answer about responses that start after eight seconds, about replies in
sound, or about calls inside a dense exchange. A failure bounds responses in
these 14 dates of off-Dominica recordings and in these measurements.
