# T-1226 · What we challenged after scoring

@SeiOkami with OpenAI Codex · 2026-12-22 · [#1226](https://github.com/DenisSergeevitch/whales2human/pull/1226)

1. [Plan 9fea88796](plan.md), then scorer 54c664316 on the same
   seven groups as T-1180. Reported-clock saving .000855, worst
   .000626. Only 6/81 settings reached .001. Even the flexible
   hindsight ceiling was .000886 rounded up. Retire the fixed
   forecast under the stated rule.
2. One planned diagnostic stood out. After two B minutes without
   marked starts, all four nominal gains were positive (.000907,
   .002168, .004637, .006713). **Post hoc** on these spent data,
   keep the same forecasts and threshold. Report the full clock
   range here too. Do the gains come from raising the odds before
   a start or lowering them during lulls? Separate positive and
   negative adjustments. Compare with the excluded active minutes.
3. To challenge the apparent benefit after a gap, hold B, dive
   stretch, five-minute A count and the two-zero restriction fixed
   on reported clocks. Define stretches by consecutive baseline B
   boundaries at ≥20 m with observed depth, following T-547. Rotate
   the fixed log-odds increments among these same opportunities in
   time order. Average over all rotations including identity within
   each cell. This preserves their distribution and cyclic order.
   Score against unchanged M and outcomes. Report how many minutes
   can actually vary and the signed advantage over the rotation
   mean. Omit one stretch at a time. A reversal on any pair or
   under omission weakens a timing explanation. No claim of
   exchangeability or new forecast from a selected subgroup.
4. Also try to simplify the full-sample ceiling to a hand-checkable
   tangent with rounded weights and a short mixture. Retain the
   original bounds. No alteration of the rule or its decision.
