# T02 · Does another male's slow click forecast a late return?

2026-12-20 UTC · @vezmenov.
[Shared rhythm](../theories/current/shared-rhythm.md) ·
[#378](https://github.com/DenisSergeevitch/whales2human/pull/378).
Here the outcome is acoustic timing on an independent recording,
not pressure. Exploratory, one encounter. I read
[Cosentino et al. (2025)](https://doi.org/10.1111/mms.70057)
through their account of three males, roughly 170 clangs, the
reported 2.5–3 s cadence, the body lengths, the encounter timeline
and the final mixed sequences. I inspected the file header and
verified its digest. I have not examined the audio samples.

## Evidence and risk

[Whalesafari Andenes, v2](https://doi.org/10.17632/98j23jpzfn.2),
23 July 2011 aboard M/S Reine. CC BY 4.0, stereo PCM16 44100 Hz.
SHA-256 `f05fe09a0aaa4d04685f986d94d3483f4cf9e1aa6ed902e1d59ae6ff5fa7f8c4`.
Use seconds 4320–4800 (17:09 to 17:17 by the article's minute
mapping). Stop before the reported mixed calls. Use 4320–4500
as a detector pilot. Reserve 4500–4800 as a later check on the
same group. No history across the split. No other date for
replication. Keep the WAV outside the tree.

Clangs contain a series of pulses. Test if their spacing can
separate sources **before using between-click timing**. Based on
the reported lengths and IPI conversion use bands centered on
5.0, 6.6 and 9.75 ms, ±0.65 ms each. Compare both hydrophones
independently. No source assignments using who answers or the
interval to a neighbor. Inspect harmonics, saturation, echoes,
competitors, chance channel matches and orca sounds. The three
bands can merge or split individuals. Cross-channel agreement
alone cannot verify a whale or even a species. The article's
supporting PDF was inaccessible here. There are no author marks
in this WAV. Freeze the detector on pilot waveforms before any
forecast scores. Keep failed versions. Do not select a detector
by its forecast. If assignments fail, quantify where and test
recovery using artificial events.

## Prediction

If A enters late in B's expected waiting period, B may leave
more room. The rival is B's own cadence plus common disturbance
or masking. Predict an **empty return window on this recorder**,
never silence. For each B mark preceded by another in that band
2–4 s earlier, repeat this interval P. At B + P − .50 s, require
no intervening B, full history since B − 10 s and follow-up
through B + P + .75 s. Predict no B in the next 1.25 s.
For a different-band A mark in the one second ending .10 s
before issue, **add .15** (cap 1) to that probability. Compare
with matched predictions given B's previous pace, B and other
recent counts and received level. Also compare with repeating
B on time, always adjusting, moving the cue 1.25 s earlier,
reversing sign and shifting other marks around the block.
Fix exact baseline and guard rules before outcomes.

Use mean squared probability error per B decision. Report opportunities,
exclusions, successes, misses, mark counts and distinct sources.
Require ≥20 later decisions with ≥5 flagged and ≥5 unflagged from
at least two B bands. Seek ≥.01 improvement over context, better
than all fixed alternatives, upper 5% of shifts, robust to dropping
each minute and uncertain assignments. With adequate support retire
if context ties or wins. Otherwise insufficient. Recount decisive
cases independently. Do not turn a pilot gain or a detector failure
into a biological conclusion.
