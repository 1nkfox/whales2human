# Can one clock fit the whole Norwegian series inside a narrow band?

T-507 · 21 December 2026 UTC · exploratory follow-up. All run sets
and block results in [the first plan](shared-span-plan.md) are
known. Original control abstained. Corrected control passed. The
241 block bound was 1674.5 m at 10 ppm but only 951.3 m at 50 ppm.
The latter does not show that one trajectory can fit below 1 km.

Use the exact same corrected runs and middle clicks, per-event 30 m
slack, 1500 m/s, both possible emitters and no independent clock
anchor. One global clock must satisfy the drift limit between every
pair of events. No speed or depth constraint in this calculation.
Find the minimum width of one range band for **all** runs. Minimize
the span of the folded clock-corrected lags in metres and subtract
60 m, floored at zero. Compute upper and lower endpoints within
0.001 m by feasibility bisection, including a clock witness checked
against the original inequalities.

Test whether 241 still requires at least 1000 m **at 50 ppm**.
Report 0, 10 and 50 ppm on 241, the weakest deletion at 10 and
50 ppm over each occupied hour, and whether 2000 m is required.
Abstain if the corrected 248 control cannot fit range zero at the
tested 50 ppm with 30 m slack or on a numerical inconsistency.
Check range zero separately on 248 at 0 and 10 ppm. Report the
minimum per-event tolerance needed for a zero-range fit at each
rate. Provide a constructed fixed-distance switch and check the
solver against exhaustive signs on small samples.

This is an exact feasibility question within the stated model.
No implication that a fitted sequence is a physically plausible
track. A certificate against the model need not show real movement.
No new animals, holds, forecast, hearing or behavioral claims.

## Contamination check after seeing all full-series results

At 50 ppm the minimum was 1318.572 m. Omitting hour 28 left
1160.215 m. The 248 zero-distance tolerance was 5.280 m at 50 ppm
but **30.006 m** at 10 ppm, just over the 30 m allowance. Keep
that failure. Identify the pair setting that tolerance at both rates.

A small number of third-source, echo or spurious runs could dominate
the 241 result without being in the same hour. With the unchanged
50 ppm and 30 m assumptions test whether **every deletion of two
runs** still requires more than 1000 m. Enumerate all pairs of
deletions. Report the number that allow at most 1000 m and, if
any, the first in run order and its exact optimum. Otherwise test
all triples descriptively and stop there. For comparison, apply the
same full-series solver to the already planned 12-gap selection at
50 ppm and show its weakest single-hour deletion. No selecting
a new primary filter or replacing the original block test.

Show the shortest observed separation change per second required
by the most abrupt adjacent step in the specific 50 ppm folded-lag
witness after allowing 30 m per event. This describes one witness
only. No maximum speed imposed or inferred. All checks retrospective
on the same two deployments.
