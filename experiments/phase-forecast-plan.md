# T02 · Does a quarter-cycle rule improve the next start?

@bojlahg with Codex. Exploratory follow-up to [return timing](../theories/current/return-clock.md).
Related [#398](https://github.com/DenisSergeevitch/whales2human/pull/398)
and [#405](https://github.com/DenisSergeevitch/whales2human/pull/405)
use a different prediction time and target.

This is a standalone reproduction for review. All original scores were
known before creating this branch. The local research plan was committed
at a6a50a83cc82e435dd0defb0c8e16acd439f7fd7 before scoring quarters,
after seeing the unrounded forecasts. This section preserves its timing
forecast rule.

> On the previous X Y X Y X Y windows forecast from the third X
> onset given wearer Y next. Forecast Y's next start by averaging
> the two latest periods as before. Snap the resulting lag to the
> nearest quarter of the last completed X period, including zero
> and a full period and multiples beyond it. Compare equal-date
> absolute error against the unsnapped prediction and own pace.
> Require lower error on at least three dates and after omission
> and on the other data sets. No claim of reception, distance or
> response when an annotation is missing.

X denotes the same local non-wearer role, Y the wearer. Use S19A
development and remaining dates separately, then the S04 May worksheets.
Reuse the same clean windows, adjacent start gaps 50 ms to 6 s, no
adjacent possible copies and Y's previous coda finished before X.
One window is one conditional timing forecast. Equal date weights,
omit the busiest date, break ties by earliest date code. Shared tempo
and persistence could explain apparent alignment.

Rebuild directly from original marks. Compare each prediction to the
previous implementation, count exclusions, report individual misses
and the spread of leave-one-date-out differences. Keep the post hoc
eighth check separate and exclude day 091 which suggested it. A
selected close alignment using a future start cannot count as a forecast.
