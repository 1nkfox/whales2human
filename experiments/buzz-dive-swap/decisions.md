# T-1233 · Decisions

@levdikpavel with OpenAI Codex · [#1233](https://github.com/DenisSergeevitch/whales2human/pull/1233) · 22 December 2026

1. [Plan](https://github.com/levdikpavel/whales2human/blob/0cd18a566cd66bcdb7222756e05b1316ff1b8539/experiments/buzz-dive-swap/plan.md) before scoring.
   Under the [source split](plan.md#split-and-source-audit), use the same
   fitted forecasts as #1208 and replace only the current mark.
2. [First run](https://github.com/levdikpavel/whales2human/commit/eac5afdb256c86eae3cb098b8e3aa7556b330bf8)
   on S148M and S160W. 2,104 targets, 544 changed flags. D .480498,
   R .483394, H .481998, C .489300. Inconclusive. The interval included
   zero, 27 clock settings lost, and B's earlier contrast exceeded the
   target contrast. Keep those failures. The third column of the printed
   X/Z tally repeated the denominator. Correct the display to show the
   earlier count. The contrast calculation already used the earlier flag.
3. Post hoc, before calculating the sensitivity. A substitute was used up
   to 22 times. Keep only the first scored use of each substitute on its
   own tag, without rematching. Compare R and D within each deployment
   again. Also remove the most frequently used substitute from each
   deployment (lowest row name if tied). This challenges dependence on
   repeated marks. Earlier uses may have systematically worse matches.
   Neither calculation can upgrade the original verdict.
