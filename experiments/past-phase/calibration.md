# How sensitive was the forecast?

Post-score diagnostic, 2026-12-22. The [plan](plan.md) stays fixed.
At 77d60ac8, both programs gave 97, 143 and 32 forecasts in 6, 8
and 7 minutes. Equal-date MSE went from 1102.0734 to 1110.4343 ms².
The minimum support failed. Even the fixed 10 ms cosine plant gained
only 2.3853 ms² overall and lost on October 28. The dictionary of
results initially used a field name that collided with NumPy's base
attribute. It was renamed before the first complete primary summary.

Would a push as small as the 2.2 ms estimate in
[T-1171](../../theories/current/side-by-side.md) be enough on this
particular design? Add 2.2 ms times a sinusoid of the measured phase
to the bounded response in both halves. Refit and average the gain
over a uniform unknown phase offset held constant within a pair-minute.
Keep every mark, censoring rule, nomination, feature, penalty and weight.
Report by date and overall against the original +1 ms² floor. No new
selection or decision. This adds a signal to existing outcomes and
cannot estimate detection probability on new encounters.

Four equally spaced offsets integrate the mean exactly. With the
design fixed, both ridge predictions are linear in the response.
Squared error depends on the offset only through a constant, sine
and cosine of the offset and their second harmonics. All four
nonconstant terms average to zero at quarter turns. By additivity,
this also gives the mean when offsets differ between pairs.
