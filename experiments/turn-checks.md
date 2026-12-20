# T-13 · Checks after the first result

[Plan](turn-plan.md) at `e698357`, first implementation at `a1a6214`.
The forecast failed on S01/S06. Across seven dates the error rose from
7.020983° to 7.261514° (310 forecasts). All seven slow coefficients
were negative. Dropping April 24 reversed the loss to a 0.096167° saving,
still short of 1°. The settled subset saved 0.459294° in the opposite
direction to the prediction. Retain these results without retuning.

## How local is the comparison?

Two dates had no fast examples. A day-wide rotation can move a cue between
different activities. As an exploratory support check, keep the primary
sample and count how many fast forecasts have a slow forecast on the same
tag within 120 seconds of click five. Then require depth within 10 m,
pitch within 15° and previous 10 s turn within 10°. These are coarse
tolerances for comparable activity. Pair by smallest time difference
first, break ties by fast then slow CSV row and use each event once.
Show the row pairs, their slow-minus-fast future turns and the same
contrast for the ten seconds ending at first arrival. A difference
already visible earlier would weaken an interpretation as a new response.
Sparse pairs would limit what the regression can distinguish. This is
a retrospective overlap diagnostic, with no new forecast or decision cutoff.

Separately replay the primary score using only dates with both tempos
in training and evaluation. This tests the leverage of the two one-tempo
dates. Neither check can promote a reverse relationship on these same data.
