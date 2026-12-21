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
