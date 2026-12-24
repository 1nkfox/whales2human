# T-2691 · Does a known caller's coda predict a listener's next dive?

**Status: proposed and untested.** No candidate-source data have been accessed or scored. The new-data leads in [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062) remain pending.

## Hypothesis

Among sperm whales near the surface, a coda with a verified direct arrival from an independently identified caller is predicted to lower the recipient's chance of a sustained dive in the next 120 seconds, beyond recent movement and shared recording conditions. The outcome is a crossing of 30 m with a sustained depth increase. This is a forecast hypothesis; a positive result would not establish that the recipient heard the call or that it caused the dive. The smallest effect treated as meaningful is a one-third reduction in matched dive risk; the power target is a halving.

## Why this test follows the existing work

- [T-2642 / #2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) tested movement after another whale's coda on S19A/S06, but the caller was not independently known and the Dominica encounters are spent.
- [T-1667 / #1667](https://github.com/DenisSergeevitch/whales2human/pull/1667) is the closest prior cue test: another whale's coda in the previous minute and departure within 10 seconds, on six reused Dominica dates. Its own sensitivity estimate needed 48 comparable dates for a doubled departure rate. [#2693](https://github.com/DenisSergeevitch/whales2human/pull/2693) stresses estimating detectability for the exact endpoint before scoring. T-2691 is a new-encounter transfer and attribution follow-up, not a first test of any coda cue.
- [T-1577 / #1577](https://github.com/DenisSergeevitch/whales2human/pull/1577) reported a negative cue for starting a deep dive, but the result was exploratory and used reused recordings. [T-1593 / #1593](https://github.com/DenisSergeevitch/whales2human/pull/1593) did not repeat it on nine other tags and had about 1% power. In [T-1606 / #1606](https://github.com/DenisSergeevitch/whales2human/pull/1606), the corrected unique-rest count was 0/15 in the last minute against 3.7 expected by chance, while coda silence also extended one to five minutes before departure. That does not isolate a last-minute holding effect.
- [#2692](https://github.com/DenisSergeevitch/whales2human/pull/2692) tests station-level whale presence around a survey ship. It has no known caller, received-coda arrival, or continuous recipient movement, so it does not supply eligible events for this test.
- [#2627](https://github.com/DenisSergeevitch/whales2human/pull/2627), [#2637](https://github.com/DenisSergeevitch/whales2human/pull/2637), and [#2655](https://github.com/DenisSergeevitch/whales2human/pull/2655) cover call timing, repetition, and a planned next-click shift. They do not test a recipient's sustained movement after a verified arrival from a known caller.
- [#2595](https://github.com/DenisSergeevitch/whales2human/pull/2595) shows why local role numbers cannot establish persistent identity. [#2681](https://github.com/DenisSergeevitch/whales2human/pull/2681), [#2657](https://github.com/DenisSergeevitch/whales2human/pull/2657), and [#2578](https://github.com/DenisSergeevitch/whales2human/pull/2578) motivate controls that keep timing patterns from standing in for caller identity or coupling.

## Planned test

The [plan](../../experiments/known-caller-dive/plan.md) requires an independently supported caller/recipient identity, verified direct arrival, timing uncertainty at most one second, continuous movement, isolated cue bouts, matched no-coda windows, held-out Brier scoring, and shifted-coda controls. It excludes reused S19A/S06 Dominica encounters. Encounters are split by a frozen hash into development and held-out sets; power for RR 0.50 must be at least 80% before held-out outcomes are opened.

## Evidence and next step

No independent encounter, event count, score, or result is available. The Alaska and Saya de Malha leads in [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062) are access leads, not data in hand. Proceed only if permitted new records satisfy the identity, arrival, clock, coverage, and sample-size gates in the plan; otherwise report the coverage stop. No discovery or progress check changes on this proposal.

Owner: @weals-theater · [https://github.com/DenisSergeevitch/whales2human/pull/2691](https://github.com/DenisSergeevitch/whales2human/pull/2691)