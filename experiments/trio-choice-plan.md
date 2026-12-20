# Which companion closes more of the depth gap?

@TeaOwl, exploratory. #100 already used the 2005 S23 trio and #102
looked at one recipient. #174 reported Gulf ascent results from Figure
5.7.6 of SWSS Year 1 (S174G). I read its plot extraction method and
results before this plan. Neither date is new. No paired closure scores seen.

Take each tag A in turn. At each A minute boundary t, use A's marked
buzz or candidate creak in [t-120,t-60) and mean depth at its two edges
as the fixed layer. For each of the other two tags use the latest depth
sample at or before t, strictly less than 60 s old. Both must be at
least 50 m deep, as must the layer. Require two consecutive minutes of
depth history and two of follow-up on each recipient. Require their
absolute distances to the layer to differ by at least 20 m (five vertical
pixels in #174). Use S95T starts as in #100, stop by 199b plus 13h30.
Use common plotted minutes and #174 geometry in the Gulf, independently
implement symbol detection and document it before scoring.

One trial per A and boundary. Target is the reduction in absolute
distance to that fixed layer over two recipient minutes for the nearer
companion minus that for the farther one. This can be negative. Forecast
each future depth by adding half its previous two-minute change to the
present depth, floored at zero. Compute the same contrast from forecasts.
Predict 10 m more relative closure by the nearer companion after a
marked A minute, unchanged otherwise. This asks whether relative vertical
proximity identifies the responder. Horizontal range and hearing unknown.
Shared prey layers or dive stage could generate the same ordering.

No fitting. Evaluate Norway and Gulf separately. Require lower mean
absolute error than baseline, unconditional +10 m and mean of all nonzero
circular shifts of the binary mark among eligible minutes within A, on
both dates. Failure against baseline on either date rejects the fixed
update. Fewer than 20 marked trials or no unmarked trials on either date
makes coverage inconclusive. Report all exclusions, marks, losses by A,
leave-one-source-out range, error examples, and effects of moving marks
one minute each way and dropping trials already closing faster on the
nearer tag over the previous two minutes. Check no shared future data
enter the forecast. Show misses with python trio_choice.py norway.csv
swss.pdf --rows in experiments. Independently rebuild the contrast and
loss. Overlapping minutes and role reversals are not independent whales.
