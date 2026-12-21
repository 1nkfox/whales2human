# Can the unordered gaps give away their order?

[Original plan](pause-direction-plan.md). On S19A development dates,
an independent recount agrees on 260 scored trials and a loss on
six of seven dates (gain −.00506922). Only 52 ends were longer.
Nine matched pairs on three dates fall short of ten. Of these,
three have the longer wait after a longer last gap. Rotating order
within excerpt changes only 48 signs. A separate metadata audit
has already found no exact opposite-sign counterpart among the
1,838 complete nonwearer codas passing the ≥3 click and 1 ms guards
at identical count, duration and outer gap lengths across these days.
This motivates a check on how much real variation the test uses.
No later or May outcomes inspected. Freeze the transfer code here.

## Diagnostics, never a new test of the wait

1. Before using the waiting times, how well can the hidden order
   itself be reconstructed from **only** N's four unordered features?
   Use the same unit ridge with 1 for last longer and 0 otherwise,
   clipped to [0,1], versus the training fraction. Leave development
   dates out as before, use all development trials to score later
   and May. Report equal-date Brier errors, threshold >.5 counts
   and the fraction of trials that have any opposite-order neighbour
   before greedy matching, first without and then with the elapsed
   time caliper. Ties count as 0 for this diagnostic. A forecast with
   reversed sign may be outside the observed examples. No causality.
2. On development report the primary gain after excluding N where
   the outer gaps are within 2 ms of one another. Look for shared
   clicks or possible copies between W and N, then N and R. Flag
   two distinct clicks per side coincident to 1 ms, or the shorter
   complete sequence (at least three clicks) matching a contiguous
   part of the longer with offset range ≤2 ms. These screens can
   flag chance matches. A check using R is retrospective.
3. At the development landmark tabulate attrition by order (early
   wearer, early other, later excluded, scored). Show whether
   comparing just the 2 s subset would condition on a rare outcome.
   In immediate, separated W–N–R triples with both outside pauses
   in (.25,8] and both outer durations plus adjacent pause ≤8 s,
   report each side's median pauses by sign. There may be very
   little support. Never fit a response claim from this subset.

Do not replace the original order score or threshold. The main
prediction already failed. Compare the frozen version to all
published runs, including positive transfer results if any.

## Could a different matching order rescue the comparison?

After transfer: gains are −.00645239 on 59 later and −.00104303
on 72 May trials. Greedy matching yielded nine, one and one pairs.
Only one development pair has no W/N overlap on either side.
The sole May pair uses the uncertain 140b sheet 27. Before looking
at the full graph, compute the **maximum** number of disjoint N pairs
under exactly the same calipers via bipartite augmenting paths.
Verify with a vertex cover of the same size. Also report bounds if
both W/N sequences must be nonoverlapping, with and without the
0.5 s elapsed caliper. Keep the original selected trials, retain
the 25% ratio limits and never use waits to choose edges. Repeat
for May without the two uncertain sheets. This is an upper bound
on available comparisons under those restrictions only. Unique N
rows still do not guarantee independent encounters. Preserve all
original scores.
