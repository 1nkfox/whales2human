# T-1779 · Did a listener exchange long and short gaps?

**No. The frozen complement-rhythm forecast lost to the listener's own previous coda, an unchanged copy, a time reversal and matched decoys.** This was an exploratory reanalysis of 205 annotated S01 exchanges on seven dates.

2026-12-23 · @siriusfreak · [PR #1779](https://github.com/DenisSergeevitch/whales2human/pull/1779) · [plan before outcomes](../../experiments/complement-rhythm-plan.md) (`3a089e0b98`) · [scores and commands](../../experiments/complement-rhythm-results.md) · [scorer](../../experiments/complement_rhythm.py) · parent control [T-1775](https://github.com/DenisSergeevitch/whales2human/pull/1775).

## The unusual hypothesis

Perhaps a response is a **contrast**, not an imitation: replace the previous coda's longest native gap by its shortest, its second longest by its second shortest, and so on. This preserves the multiset of gaps and total duration while inverting their ranks. It differs from filling the other train's pauses ([T02](complementary.md)), reversing time order (T-1775), repeating a coda type and matching duration.

The prediction is issued at A's final click. B is the next annotated opposite-role coda 0.25–5 s later, with no intervening coda. Only earlier information supplies A, B's previous coda and the matched decoys. The four-point normalized cumulative-click representation is fixed before scoring.

## Result

| Equal-date error, lower better | Value |
| --- | ---: |
| B's own previous coda | **0.001011** |
| A unchanged | **0.003159** |
| A time-reversed | 0.058975 |
| A rank-inverted | **0.058115** |
| Matched decoys, also rank-inverted | 0.054690 |

The primary combined contrast was **−0.038495**, against the required +0.003. Forward minus complement was −0.054956, history minus complement −0.057104 and decoys minus complement −0.003425. Six of seven dates were negative; the positive date had five exchanges and still favored history and decoys. Exact sign-flip p = 1.0.

Every leave-one-date-out combined value remained negative, from −0.045082 to −0.035413. Removing the dominant 2015-03-02 group of 85 exchanges left −0.038280. Thus the failure is not supplied by one date.

A separate full S19A 2016-04-12 panel gave 312 eligible exchanges on one date and combined −0.027942. It is negative but underpowered for transfer under the frozen two-date requirement, and it is not a set of new independent encounters.

## What survives

The strongest quantity remains **B's own rhythm history**. A forward copy is closer than either strange transformation. Complement is not a compact explanation of these replies.

This rules out only the specified rank-inversion rule on these annotations. Other kinds of rhythmic contrast remain possible. Retesting alternative permutations chosen after these outcomes would be a new exploratory hypothesis, not confirmation.

The marks do not independently establish two localized callers, hearing, reception or continuous annotation coverage. Multiple exchanges share whales and sessions. No intent, language or meaning is inferred.

## Verification and next test

The pinned S01 and S19A SHA-256s match. The scorer has a planted-complement synthetic test and emits every scored row and decoy set. The full replay after the parser's malformed-row abstention fix completed with 205 S01 and 312 S19A rows. An independent implementation rebuilt the eligibility and scores without importing the scorer.

A materially new test should start with independently localized callers and an untouched encounter, then freeze one biologically motivated contrast before seeing the reply. Retrying these tables with another permutation would add selection pressure, not independent evidence.
