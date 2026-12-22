# Does removing broad spectral shape help distinguish the two adults?

Exploratory after #1399 and #1414. #812 and other S120 studies use
cepstral peaks. Here compare signed real cepstrum profiles with waveform
autocorrelation on the S07 adult problem. The log spectrum turns a
multiplicative response into an additive term. Excluding low quefrencies
may attenuate smooth coloration. Echoes and narrow filters may remain.

Use the frozen #1414 protocol, 5560 vs 5561, **1+1+3 only** both sides.
At clip end guess S01 IDN. Neither label nor anchors are independent
localizations. Three shared dates, balance ID cells within date, hold
out a date, fit exactly as #1414. Report per-ID errors, equal-date
balanced accuracy, each omitted score and dates with >=3 of each ID.
Also report all types on those dates as sensitivity.

Reproduce #1399 windows, lags, bins and averaging. For each 441 samples
subtract mean, use rectangular window, 1024-point real FFT, log magnitude
floored at 1e-6 times its maximum. For zero energy return zeros. Inverse
real FFT at length 1024, retain signed coefficients at #1399 lags.
Average across anchors then take maximum in each bin. Repeat at #1399
early positions. Compare rhythm R, R plus original profile A, R plus
early cepstrum E and R plus cepstrum C. Require C >=60% balanced,
over five percentage points above both R and A and higher than E.
Require positive C minus A after each score omission. No tuning.
No inference about listeners, age, or physical source. Failure retires
this representation on this adult task.
