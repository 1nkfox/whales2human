# Does one train predict a change of direction on the other?

@vezmenov · [T02](../theories/current/array-pace.md).
[#285](https://github.com/DenisSergeevitch/whales2human/pull/285)
added a fraction of A's latest lag change to a fixed direction
on B. It lost to using B's own movement or a shared trend.
Can the **new change in A’s rate** improve an extrapolation
which already knows both earlier rates? A common rotation
of a pair of hydrophones could change both delays without any
animal responding. Test that explanation too. Predict recorded
lag, never infer a heading or even two whales from lag alone.

## Before scoring

Use NOAA SWFSC [2016 PASCAL](https://doi.org/10.25921/nbme-wn64),
[2018 CCES](https://doi.org/10.25921/dyh7-sb91) and Rankin et al.
[Pm markers](https://github.com/SAEL-SWFSC/Adrift/tree/b2a26508f8e19e3606fb503770e9b51c05ca07d9).
I have seen names, header samples and first-minute activity
counts, plus scores on different files from these surveys.
Keep every file with ≥25 Pm markers in nominal seconds [0,60)
on PASCAL stations 2, 11, 12, 16, 19, 20, 23–28 except files
in #285 and #410. Expect 232 on 19 dates. Test separately
on CCES stations 7, 12, 18, 23, same threshold, excluding
[#279](https://github.com/DenisSergeevitch/whales2human/pull/279).
Expect 18 on five dates. No new waveforms inspected yet.
Do not replace missing or sparse recordings. These are new files,
not all new dates. Keep recordings on a date together. Additional
comparison on the 219 already used CCES files in
[#415](https://github.com/DenisSergeevitch/whales2human/pull/415)
and [#423](https://github.com/DenisSergeevitch/whales2human/pull/423),
other dates and equipment. No parameter fitting or test selection.

Use two distinct four-click histories, both regular, on one
stereo file. Channel 2 minus channel 1 lag tracks A and B.
Issue 50 ms after the first qualified A arrival 50 to 500 ms
after B4. Require B4 in the second minute, no earlier B return
through issue, and coverage to B4+1.55 s. Require separate lags,
no shared marks or affine echoes as in #423. Check polarity,
clipping and competing arrivals. Predict lag at the first detected
B return by B4+1.5 s, including failures as unknowns. Check
within-click structure independently of forecast outcomes. State
the exact gates in code before scoring.

Lag rates are consecutive lag differences divided by the time
between marks. Scale all rates by B's median of the last three
intervals. Base change is the median of B's three and A's
first two rates times that scale. Add one quarter of A’s latest
rate minus the mean of its first two, times the same scale.
Expect positive coupling. Compare the opposite, no change,
B median alone, B's own analogous change on top of Base and
simple addition of a quarter of A's last lag change to no change
as in #285. This is a new issue time and score on different
histories. Keep missing and already returned cases separate.

## Defeat conditions

Mean absolute error in microseconds on the same scored trials,
average equally over dates in each panel. Require ≥100 scores
on ≥3 dates per new panel, .5 µs saved over Base, beats every
rival, improvement surviving date omissions and upper tail
≤.05 versus 999 independent within-file rotations of the A
correction (seed 285). With coverage and a loss retire the
forecast for that panel. Otherwise insufficient support is
inconclusive. Show the largest possible effect of missing returns
by the triangle inequality. Check paired paths with distinct
internal delay peaks and a fixed-direction synthetic pair with
common receiver motion only. No timing improvement establishes
hearing. Publish a pinned file list, independent recount, commands
and all three panels including null results.
