# T-1259 · Decisions on 22 December 2026

1. Read the overlapping Norwegian results listed in the
   [plan](plan.md). Found no open draft by @SeiOkami. Used a new
   branch for an exploratory forecast of **time including zeros**.
   Committed [the rule](https://github.com/SeiOkami/whales2human/commit/baaa2dbe81945e5dc90ec278ca6697c8600d1988)
   before scoring and opened [#1259](https://github.com/DenisSergeevitch/whales2human/pull/1259)
   as a draft. No previously unused group was claimed.
2. [First scorer](https://github.com/SeiOkami/whales2human/commit/614d6e8935f3b5139ec43ecad32bf6be7a4e3384)
   on the pinned S148M bytes. 55/314 and 40/292 positive targets.
   Context → fixed cue MSE 32.200089 → 32.184155 and
   17.467107 → 17.474643. Retire. The opposite sign lost on both.
   Even separate weights chosen with hindsight gave 32.165426 and
   17.445478. One clock shift reversed July 1. Removing a ten-minute
   block could reverse the score on either date.
3. After seeing 299 wins but only a small average gain, decompose the
   original saving into contributions from minutes with and without
   **observed A buzz time**, then from positive and zero B outcomes.
   Keep the original denominators. Also check July 1's clock reversal
   on common B rows alone, and bound the weight result independently
   on a fine grid. These are descriptive checks of the same forecasts.
   No changed cutoff, fit or new prediction.
