# T-1230 · Decision record

1. [Plan](https://github.com/storozhukkk/whales2human/commit/c7d5f627a72a218c28d08ac3839c88ce9408d398)
   and [draft #1230](https://github.com/DenisSergeevitch/whales2human/pull/1230)
   before scoring. Tested the updater on equal odds, a start and a zero.
   [Scorer](https://github.com/storozhukkk/whales2human/commit/562e1a1c0)
   committed before its first run. Both archives were already used.
2. On S160W after S148M training, running H to D saved .001247 nats
   per minute, .462080 to .460833. D lost to running C (.460222)
   and lost its gain over H in 9 of 81 clock settings. The two-zero
   subset improved on just one pair. **Inconclusive** as planned.
   A separate implementation recovered all four running losses.
3. **Post hoc diagnostic planned after these results.** The stronger
   comparison adds the same update to C (running F). At reported
   times F beat C by .001381. Does that increment hold on the same
   common B targets and survive losing 259? As in
   [#1092](../../theories/failed/reciprocal-clocks.md), the 30 s guard
   can swap a whole minute at a clock boundary. Inspect H−D and C−F
   just below, at and above the switches on 241 and 259 (5 and 6 s
   from the nominal lag endpoints, 0.1 s steps). Keep other clocks
   nominal in this local comparison. Check the original 81 settings
   for both contrasts. Show which A rows change on a B miss. These
   are stresses on the same sample. No changes to the rule or verdict.
