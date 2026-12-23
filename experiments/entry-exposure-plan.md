# T02 - Do entries length-bias the next-gap residual?

**Plan frozen before this audit is scored.** @SeiOkami with Codex. This is a timing and selection-bias audit, not a test that a whale heard another or that an entry caused a response.

## Question and closest work

If another local role clicks during B's gap, is B's next gap longer than the host gap predicts, beyond the mechanical chance that long host gaps provide more time for an entry? The strongest null is that longer gaps are both more likely to contain an unrelated mark and more likely to precede longer gaps because B's cadence persists. [#1690](../theories/failed/entry-context.md) compared first versus continuing marks on reused S01, matching host-gap duration within 10% and mark phase within 0.20; its primary effect failed. [#231](../theories/failed/within-gap-phase.md) used regular 30-300 ms host gaps and within-REC rotations. This audit instead compares any entry with none and keeps every B gap fixed in an alignment null. #1889 concerns motion masking a missing search click, not this association.

## Data, unit and clock

Use the released Sharma et al./DSWP S01 dialogue CSV only, SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` (repository-pinned version `7228c8eed2cc27ddd23b74c51aeccec9d762389e`). The staged file is the same hash. Use every S01 date and exact `REC`; group all excerpts of a date together. All dates are already examined and count as exploratory, with no held-out claim. Use `REC`, `Whale`, `TsTo`, `nClicks`, and `ICI1` through `ICI(nClicks-1)`. Rebuild click times as exact decimal fractions of seconds from `TsTo` and successive ICIs; convert intervals and residuals to milliseconds. `Whale` is a deployment-local annotation only.

One unit is B's host gap `x` between consecutive clicks j and j+1 plus its immediately following gap `y` between clicks j+1 and j+2, within one B row and exact REC. Include every such pair with valid positive gaps and all three B clicks; no edge buffers or duration cutoffs. An entry is binary: at least one click from any row whose local `Whale` differs from B falls strictly inside the open host interval; multiple entries still count once. Boundary ties are nonentries. Missing next clicks/gaps are excluded from the scored denominator and counted separately, never read as silence. No cue/identity attribution, sound path, or receiver hearing is claimed.

## Comparison and fixed null

For each date, compute the mean signed residual `r = y - x` among entry gaps minus the mean among no-entry gaps. The primary statistic is the equal-date mean difference over dates that have at least one gap in each class; report all dates, counts, date differences, and leave-one-date-out values. For the selection null, keep each B role's complete click train, every x and y, each exact REC boundary, and within-B phase fixed. In each of 9,999 replicates, circularly shift the complete pooled non-B click train by one nonzero integer-nanosecond offset uniformly sampled from `[1,T-1]`, where T is the span from the earliest to latest reconstructed click in that REC; wrap times relative to the earliest click modulo T. Use one offset per REC x focal local role per replicate, Python `random.Random(26122304)` in sorted REC/role/replicate order. Reclassify entry/no-entry and recompute the same equal-date statistic. This preserves host-gap exposure lengths and B cadence/autocorrelation while breaking the alignment of other-role marks to B. Report the null median, 95th percentile and upper-tail Monte Carlo `p=(1 + count(null >= observed))/10000`.

A positive excess beyond this particular selection null requires positive observed statistic, upper-tail `p < .05`, and at least four estimable dates; otherwise conclude the null can explain the apparent positive contrast or the audit is inconclusive for insufficient coverage. Show all counterexamples and do not interpret rejection as hearing or causation. Independent recount must reconstruct exact source locators and the date statistic separately.

## Replay and rights

Exact planned command from the worktree: `python -I experiments/entry_exposure.py --s01 ../private/sperm-whale-dialogues.csv --shifts 9999 --seed 26122304 --details`. Input version and hash above; no external calls, new data or redistributed rows. Publish only permitted aggregates and source locators after clearance. Strongest limitation: S01 roles/marks are retrospective and unlocalized, events are reused, and the circular null cannot represent unrecorded calls or true arrival at B.

## Dated clarifications before scoring (2026-12-23)

The staged S01 table has multiple local tag views on some encounters. To avoid counting a repeated encounter through more than one tag, retain exactly the already-used one-view-per-date S01 set: `sw106a`, `sw114b`, `sw119a`, `sw061b`, `sw078a`, `sw085a`, `sw090a`, `sw091b`, `sw097a`, `sw100b`, `sw115b`, `sw133a`, `sw134a`. Exclude all other S01 tags and all S19A reannotations; group every retained REC excerpt on a date as one date. A structural check found no exact duplicate source rows within the retained tags (same REC, role, TsTo, nClicks and all stored ICIs); do not deduplicate otherwise.

For timestamps, parse source decimal strings with `Decimal`. Convert each TsTo and each ICI separately to integer nanoseconds using round-half-even, then accumulate the rounded ICI nanoseconds from rounded TsTo. A gap is the difference between adjacent integer click times; require it positive. This matches the repository precedent in #231. All event and interval ties are exact integer ties after this conversion. An entry requires strict `L < A < R`; a click at either host-gap endpoint is not an entry.

For each retained exact REC, define `t0` as its earliest reconstructed click over all labeled roles and `T = latest - earliest` in integer nanoseconds. For each REC x focal local role and shift replicate, add one sampled offset `d` in `[1,T-1]` to each pooled non-B click and map it to `t0 + ((t - t0 + d) mod T)`. This defines the circular endpoint seam exactly; source clicks at `t0+T` map to `t0` after wrapping. If T < 2 ns, no nonzero offset exists: omit that REC x role from the null and report it. The shift preserves the complete pooled other-role click train on this defined circle and leaves B fixed.

A row has a valid role only when `Whale` parses as an integer in {1,2,3,4,5}. To prevent an unlabeled click from being silently counted as no-entry, omit an entire REC from scoring if any source row in it has a missing or nonbinary Whale label; report excluded REC and row counts. Do not infer roles from timing. This structural rule was fixed before computing any outcome statistic.

Exact command after implementation: `python -I experiments/entry_exposure.py --s01 ../private/sperm-whale-dialogues.csv --shifts 9999 --seed 26122304 --details`.

**Quantile convention (2026-12-23, before scoring):** sort the 9,999 null statistics ascending; report nearest-rank quantiles at indices `ceil(q * 9999) - 1` for q=0.50 and q=0.95 (zero-based). Keep exact rational/int statistics through comparison; convert only for display.
