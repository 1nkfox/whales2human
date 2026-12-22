# Does a third-click forecast survive questionable marks on every date?

22 December 2026 · @astandrik with OpenAI Codex · exploratory audit of
[#1383](../../theories/failed/shape-risk.md) as amended by
[#1436](https://github.com/DenisSergeevitch/whales2human/pull/1436).

**What was known.** The original scores, individual omissions (including rows
2824 and 2889), and all the recordings below were already public or inspected.
Before this first public commit we also saw the local six-row result, the
bound, clock, depth, offset and coverage checks. We chose the screen after
seeing the outcomes. This is a record of the analysis, not a preregistration.
No new encounters are reserved. We will also check what happens if we keep
the original denominator and fall back to the baseline on flagged cases,
and test the code with later marks changed.

## Test

- One row per returning local role B, already two clicks into a coda. A is
  the immediately preceding start by another local role, P the last earlier
  start of B's role in the same REC. Forecast at B2 whether the interval
  to B3 differs from the 15-neighbour median by more than 30 ms. Retain
  the [eligibility rules](../shape-risk/method.md), including a marked
  B3 in 15–600 ms for scoring. Tally missing follow-up separately.
- Keep the published probabilities. Compare the baseline risk p, the
  additional warning based on P's opening ratio and the same warning
  with the update from A. Score squared loss saved against p within each
  date, then weight dates equally. Count changed probabilities. A stable
  result needs at least .005 on **each** of six dates. One lower date
  refutes robustness under that screen. A lost date is inconclusive.
- Rebuild every printed click at or before B2. Omit a score if any
  P–A or A–B marks are at most 2 ms apart. Do not refit. Group flags
  sharing the same two codas. Check the two edges separately, bound
  rounding, use shorter prefixes, require two matches, try fixed nearby
  offsets and change recorder. Report all episode omissions and
  leave-one-date-out means. Can even the best row-specific convex
  combination of the three published probabilities meet the floor?
- Rival explanations include the returning role's own pace, a shared
  rhythm and selection of the recorded returns. A real overlap can
  also generate close marks. There is no independent source assignment,
  path correction or detector delay here. Make no claim about who heard
  what or initiated a response.

## Recordings and independent checks

Use [S01](../../SOURCES.md#s01-dominica-dialogues) only for prediction.
Seven earlier dates, 2014-04-16/24/29 and 2015-03-02/19/26/31, supply
509 examples. Use 106a, 114b, 119a, 061b, 078a, 085a and 090a in order.
The six later dates are 2015-04-01/07/10 and 2016-04-24, 05-12, 05-13.
Use 091b, 097a, 100b, 115b, 133b, 134a. Substitute 091a, 100a or 133a
only in separate views. Keep all records of a day together, including
overlapping [S19A](../../SOURCES.md#s19a-retagged-deployment) annotations
and [S06](../../SOURCES.md#s06-depth-and-posture) pressure. Repeated
animals and partial coverage preclude independence claims.

Reconcile a new SQL reconstruction against the original probability
program. Check the bound in exact arithmetic and Lean. As an optional
measurement audit, use the clock and depth ideas from
[#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487)
to ask whether another recorder actually covers the decisive episode.
Separate support around a call from support outside a whole exchange.
Relate this to [the paired minutes in #2](../../theories/current/annotation-coverage.md).
Keep missing audio unresolved. No waveform, new identity or held-out
biological claim follows from a second annotation table.
