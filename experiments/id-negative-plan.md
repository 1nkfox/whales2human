# Does a delay profile still help after measuring the recording background?

@alitsvin with Codex. Exploratory reuse of [#1395](https://github.com/DenisSergeevitch/whales2human/pull/1395)
and [#1399](https://github.com/DenisSergeevitch/whales2human/pull/1399).
I have seen the rhythm, click spectrum, delay and shifted lag results
on these clips. #1399 moved the same autocorrelation extractor 30 ms
earlier. [T-729](../theories/current/interclick-floor.md) studied S04
alignment. Here a fixed pre-coda interval measures spectral shape and
level independently of the matched peaks. Recording conditions or
nearby calls may predict catalogue assignment across dates.

Predict the forced S01 IDN at the end of one S07 mono clip. There is
no verified caller, listener or behavioral outcome. Freeze #1399 at
4a8b4ddde and its pinned #1395 script. Reuse their input hashes,
matching, duplicate checks, exclusions and support rules for S07
a2e5d6dd clips 1–362 and S01 DominicaCodas.csv. Require 231 labelled
clips across nine dates, 190 scored clips and four scored IDs or stop.
Hold all views of each date together. Test 2005 Jan 23, 26 and Feb 3,
7, 17, 18 separately. Feb 1, 2 and Mar 2 supply training only.

Use [50,350) ms from clip start, ending about 150 ms before the
expected first focal click. Split into 30 disjoint 441-sample frames
of 16-bit PCM divided by 32768. Demean each, compute RMS and select
the 15 quietest (earliest on ties). For each selected frame take
natural log RMS and six natural log fractions of Hann-windowed FFT
power in successive half-open 3 kHz bands over 2–20 kHz relative to
their sum (zero fractions for silence). Floor RMS and fractions at
1e-12 before logging. Use coordinate medians. Count silent frames
and report an all-30-frame sensitivity using the same features.
Retain all clips. Even quiet frames may carry other animals.

Use the original training-only scaling and balanced logistic regression.
Report held-date errors for background alone, rhythm R, R plus background
B, R plus original 2–5 ms profile P, and R+B+P. Weight dates equally.
Flag predictive background if R+B beats R by over five percentage
points and the gain stays positive after omitting each of nine dates
with refitting. Require the same criteria for the primary R+B+P
versus R+B increment or retire the claim of robust added value.
Keep the remaining test cohort fixed and check training label support.
Report both contrasts even if one fails. Compare the primary increment
to R+P versus R. Treat the all-frame check as descriptive.

Weak background prediction cannot rule out click-specific channel
effects or acoustic label construction. Next seek independently
localized calls recorded simultaneously on different receivers.
