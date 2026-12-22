# Does a caller's click count predict how long the other whale waits?

Frozen before any outcome was computed. Plan commit is the first commit on
this branch. Exploratory reuse of the Dominica dialogue table.

## Question

Whale A finishes a coda. Whale B, a different local voice in the same
recording, starts the next coda. Does **how many clicks A made** predict
**how long B waits** from A's last click to its own first click, once A's
coda duration and B's own recent waits are accounted for?

Two explanations make different predictions.

- **Count carries information to the listener.** If the number of clicks
  is part of what B uses, a coda with more clicks (at the same duration)
  should shift B's next start later, beyond B's own habits.
- **Only the elapsed time matters.** A longer coda simply ends later; the
  wait measured from its end has nothing to do with the click count.
  [T-80](../../theories/failed/recipient-latency.md) already found no gain
  from a fast opening on a recipient's next start, and
  [T-189](../../theories/failed/identity-reply.md) found no advantage for a
  1+1+3 identity coda. Here the predictor is the count itself, with the
  coda's duration in the baseline.

## Unit, roles and time

- Source: [S01](../../SOURCES.md#s01-dominica-dialogues) dialogue CSV,
  SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
  Columns `REC`, `Whale`, `TsTo`, `nClicks`, `ICI1`–`ICI28`. The date of a
  tag view comes from the deployment prefix (first six characters of `REC`)
  mapped through [S19A](../../SOURCES.md#s19a-retagged-deployment) `Tag`
  and `Date`; the same map is used by earlier work.
- Roles are the annotated local labels `Whale`. Role 1 is the presumed tag
  wearer, higher numbers other local voices. Roles are local to a recording
  and are not individual identities.
- A coda's click times are `TsTo` plus the cumulative stored gaps. Its
  **end** is the last click, `TsTo + sum(ICI1..ICI(n-1))`.
- **A** qualifies if `nClicks >= 3` and all `n-1` stored gaps are positive.
- **B** is the first coda in the same `REC` whose onset is strictly after
  A's end. It must have a different `Whale` label than A. The wait is
  `B.TsTo - A.end`; eligible waits lie in **[0.05 s, 10 s]**.
- **Primary sample excludes** A codas during which any other marked coda
  starts (overlap), so A's end is not a boundary produced by masking. All
  events are reported as a sensitivity sample.
- One row per event. An A coda and its B coda are one event; the same B
  coda can be the answer to only one A because B is the first start after
  A's end. No event is split across dates.

## Prediction time and predictors

The prediction is made at **A's last click**, when the count and duration
are known and B has not started.

Outcome `y = ln(wait)`.

Baseline **M0** (available at that moment):

- `ln(A duration)`;
- `ln` of B's previous eligible wait in the same `REC` (that role's own
  last reply), missing replaced by the date's median;
- `ln` of the mean of B's up to three previous waits in the same `REC`;
- `ln(B's previous coda click count)` in the same `REC`, missing replaced
  by the date's median.

Cue **M1** adds **`nClicks(A)`**, one linear term.

## Score, split and failure condition

- Ordinary least squares, **leave one date (tag view) out**: fit on the
  other dates, predict the held-out date. Each date counts equally in the
  mean squared error.
- **Gain** = (MSE M0 − MSE M1) / MSE M0 over the held-out dates.
- **Rotation control:** shuffle `nClicks(A)` among events within each date
  999 times, refit and score the same way. Report the fraction of
  rotations whose gain is at least the observed gain.
- **Prediction supported** only if the date-equal MSE falls by at least
  **1%**, the rotation tail is **p <= 0.05**, and the cue coefficient is
  positive (more clicks, longer wait) in at least **two thirds** of folds.
- **Prediction fails** if the gain is below 1%, the tail exceeds 0.05, or
  the sign is inconsistent. Any failure retires this forecast on these
  recordings; it does not rule out a listener response to count at other
  prediction times or with verified arrivals.
- Sensitivity: all 1,652 events including overlaps; dropping the largest
  tag view; using `ln(nClicks)` instead of the linear count; adding the
  log of A's opening gap.

## What would change our minds

A positive result would need the cue to survive the within-date rotation
and to hold in most dates, and would still leave a shared activity or an
annotator-driven explanation open. A negative result retires the claim
that a listener's wait after a coda carries the caller's click count
beyond duration and its own history.

## Data already examined

Eligibility counts were computed before the outcome: 1,652 events on 20
tag views, 1,281 without an overlapping marked coda. No relationship
between count and wait has been computed. All recordings have been used
in earlier work, so this is exploratory, not confirmation.
