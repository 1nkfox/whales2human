# W03 · additional challenges for [#233](https://github.com/DenisSergeevitch/whales2human/pull/233)

After development, before transfer · @Waland2 with Codex.
[Plan](inside-opening-plan.md) at `f4a1ed3`, primary replay frozen at
`6c746df`. Keep all rules and score the later dates once. Seven S01 dates,
141 cases, repeat / shared / update 16.366 / 28.571 / 20.312 ms.
The update loses to repeat on five dates, including all three sparse
dates. It wins for wearer B in aggregate. Only 1/10,000 lag rotations
did as well including the observation. This potentially misleading
comparison can make implausible opening gaps by breaking their
relationship to the elapsed wait. Challenge it as follows.

1. Shift **whole A gaps** in the same recording and direction. Use only
   circular offsets that put all pseudo A1s >2 ms before B1 at the fixed
   decision times. Report how many cases can move at all. Use the same
   seed (233), tail and within-block order as before. This keeps the A-gap
   distribution. It cannot reproduce source geometry or shared activity.
2. Check whether the directional result is driven by unequal coverage.
   Show pooled errors, greedy chronological windows sharing none of the
   four calls per recording, and estimates excluding the two known S01
   hits. Calculate a hindsight ceiling against repeat. Minimize equal-date
   absolute error over one weight from 0 to 1 on the current A gap,
   with the rest on previous B and the elapsed floor retained. Use all
   breakpoints, including floor crossings. No optimized forecast for
   transfer. Bound each sample separately and report both.
3. For a check on assignments use S19A for only the development tags
   and sw103a, and S04 for May. Seek a unique S19A match within tag by
   start and all intervals within 2 ms (same count), require compatible
   focal status. Compare median pulse spacings (1–8 ms, ≥2 per call in
   S19A) or available worksheet estimates. Following the thresholds of
   [#77](https://github.com/DenisSergeevitch/whales2human/pull/77)
   and [#162](https://github.com/DenisSergeevitch/whales2human/pull/162),
   ask how often both histories agree within 0.05 ms and all cross-role
   differences exceed 0.10 ms. Show the two known March cases including
   assignment failures. These measurements are retrospective. They are
   never forecast inputs or proof of identity.
4. For the separate W03 May example, check the published timing
   differences first against the original marks. Test a split by
   received level or spectrum with no gap templates in the assignment.
   Report failed attempts. Any additional reconstruction choices after
   inspecting this known recording are exploratory.
