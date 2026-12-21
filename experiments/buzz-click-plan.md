# T-300 · Can we trace a feeding train in the per-click table?

21 December 2026 UTC · @lazarevtill with OpenAI Codex

[#472](https://github.com/DenisSergeevitch/whales2human/pull/472)
and [#429](https://github.com/DenisSergeevitch/whales2human/pull/429)
point to a table missing from the earlier search. I have seen the
listed totals, tag IDs and prior summaries. I know some dates have
shared marks. The Azores and Delaware dive plots are familiar. I
have not counted rapid runs, depth gaps or matches in this file.
This is an exploratory data audit.

1. Check the release and group by tag and common year and deployment
   day prefix. Report tags, dates with multiple tags and all unordered
   pairs. Neither shared day nor similar depth establishes overlap.
   Count finite distinct timestamps with depth and longest span with
   gaps no larger than 3 s. Separately count maximal trains with ≥10
   clicks and every gap in (0, .10] s. Repeat with .05 and .20 s.
   These are candidates only. Coda fragments, echoes or another source
   could qualify. If either tag has none it cannot supply a two-list
   match by this rule. Never infer no feeding from a filtered list.
2. On every pair with runs on both lists, slide a 10-click window
   across each rapid run. Ask if all nine gaps agree within 2 ms.
   Keep any possible offset. Compare with time-reversed gap patterns
   on the second tag. Tabulate number of run pairs and how many survive
   a stricter 20-click requirement. Check that a single constant offset
   fits all clicks within ±2 ms. Repetition may align by accident.
   Never score reconstructed or copied timestamps as direct paths.
3. For pm10_222a/b, pm10_228a/b, sw03_197a/b and sw03_206a/c,
   check both pressure series under nominal offsets 960, 6600,
   4644 and 4423 s from the earlier audit. Report time support at
   ≤3 s spacing in their intersection. Also check rapid marks in
   the two previously identified Delaware dive intervals. Treat all
   such clocks as approximate, especially 197b. No interpolation
   across gaps. Keep the [arrival and reversal test](buzz-slowing-plan.md)
   unchanged. No scoring unless audio coverage, identity, direct train
   arrival and continuous pressure are independently established.
