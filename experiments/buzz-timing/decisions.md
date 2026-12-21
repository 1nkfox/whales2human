# Timing decisions

1. [First plan](https://github.com/artkruglov/whales2human/commit/b53a38cb074cb90fdaf480efc8818ce06063863a)
   before accessing rows. The [first scorer](https://github.com/artkruglov/whales2human/commit/6274b9145b07a2d4ecbdbb524c2f5b23971182b5)
   fixes both grids, all parameters and a seed of 1006. Rotations include
   zero. The code passed synthetic clock, missingness and outcome checks.
2. S148M leave-one-group-out, 1,214 windows. Average squared error
   .23306535 for zero, .23515093 for B, .24178396 for context and
   .24185917 with A's buzz. Gains +.00053481, +.00358407, −.00434452.
   The 1 July improvement did not survive the grid shift. Even the best
   common positive weight saves only .0885% on average against context.
   Keep the planned transfer for a test on separate deployment groups.
3. **Supplement after development, before transfer.** The zero forecast
   beat context on all three earlier groups. Does the same cue residual
   help that simpler starting point? Change only the starting prediction
   from context to zero, retaining q from both histories and weight .10.
   Compare to zero, also bound the gain over all nonnegative weights.
   This diagnostic uses exactly the same primary windows. It cannot
   replace the original forecast, change its decision or earn a discovery.
4. [Supplement](https://github.com/artkruglov/whales2human/commit/e319979c)
   saved .00039151 over zero in development, by group +.00037145,
   +.00413486 and −.00333177. Its best weight could save .00048427.
   The original output was unchanged. The separate checker first
   skipped index 5 on the odd grid and flagged leftover forecasts.
   Start at 5 on odd, 6 on even. It now reproduces all 2,435 earlier
   predictions within 1e-9, including the 1,214 primary windows. No
   scorer change. Freeze both calculations here for the 2019 test.
5. [Transfer freeze](https://github.com/artkruglov/whales2human/commit/35d0b6dd0287a0020d7f6729c4e00dfa9b4ba5a9).
   The 1,423 primary windows gave a loss increase of .00156587 and
   no pair improved. The zero diagnostic also lost (.00193906).
   The complementary 1,436 windows gave a gain of .00221169. The
   independent calculation matched all 2,859 forecasts. Retire the rule.
6. **After transfer.** The sign changed when we started one minute
   later. How much freedom does the arbitrary starting minute give?
   Use only the saved predictions. Enumerate both starting choices
   for each of the eight 2019 recipients, one choice per tag for its
   entire deployment. Recompute the equal-pair gain and its maximum
   over a common nonnegative weight. Report the full range, the number
   with three improving pairs and the number reaching 1% at .10 and
   at their best weight. Show the odd result without 259 and the mean
   of both grid scores. No selection of a replacement grid or refit.
7. All 256 starting choices failed to improve three pairs at .10,
   though four reached 1% on average. Seventeen could reach 1% with
   a different weight. As a final post hoc check, bound the best
   gain consistent with helping three pairs when allowing **both**
   changes at once. These are sensitivity calculations on fixed
   forecasts. No new observations or threshold changes.
