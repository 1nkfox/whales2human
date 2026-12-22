# T-1180 · Decision record

- [Plan](https://github.com/SeiOkami/whales2human/commit/6af1ac6464889d71c74a1880bbf86feb3494d8ad)
  and [draft](https://github.com/DenisSergeevitch/whales2human/pull/1180)
  before scoring. No new recordings. On synthetic tags checked all six
  counts against 120 orders and flipped later flags. [Froze both scripts](https://github.com/SeiOkami/whales2human/commit/d9e804c99bd88588e6b3a8222f3c892712979b77).
- First run on the checked S148M and S160W tables. Equal-pair D/M loss
  .472404470/.473853680 on 2,874 B minutes. Three positive gains,
  1,319 mixed histories. Gain +.001720151 at −15 s and −.000357007
  at +15 s. **Inconclusive** under the fixed rule. Keep every cutoff.
- The scorer's future-mark test warned when subtracting missing R
  values. Flip only finite flags. The checker first stopped on list
  subtraction. Convert its permutation list to an array before scoring.
  After that fix, independent joins, fits and literal permutations
  agreed with the original CSV at all three offsets (maximum absolute
  discrepancy below 5e−14). These were implementation issues, no model
  changes.

## After seeing the reversal

Pair 259 went from +.004189 to −.002711. The planned stress shifts
whoever plays A later, even when the roles swap. It also changes
which B minutes qualify. To diagnose this result on the **same** data:

1. Compare all three offsets on their intersection of B targets.
   Report which direction switches A bins, the lag before switching,
   changes in marks and the largest gain drop with row locators.
2. Shift the first named tag relative to the second by −15, 0 or
   +15 s per deployment. Use the opposite sign when roles reverse.
   Take all 81 combinations on common B targets and report extrema
   and how many lose the advantage. These are sensitivity scenarios,
   not draws from an error distribution. No new success criterion.
3. Compare D against H within each pair as well as M. Inspect whether
   the pre-cue activity contrast already resembles the next-minute
   contrast. No fresh prediction or change in verdict.
