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
