# Does the detector manufacture a change of pace?

@Waland2 with OpenAI Codex · 2026-12-21 UTC · [T02](../theories/current/shared-rhythm.md)
· [#70](../theories/current/bottom-pressure.md) · [#834 at 9492c54](https://github.com/Waland2/whales2human/tree/9492c5426ca5460dea9ee097b3a5c3bbf07339cb)

## Before scoring

I read #834's examples and aggregate scores, #70 and related array
work, the detector, the archive guide and recording descriptions.
Files are downloading. I have not measured waveforms or inspected
new outcomes. Develop and check on S09 December 19 and 21 only.
Reproduce #834's 22:00 UTC example from second 300 on Dec 19,
including the two next triples, one-peak intervention, held-out B2
and break prediction. Use Dec 21 at 22:00 as a challenge. These
dates have already been scored. They cannot confirm the finding.

**Test once after freezing code.** Use Rychen et al.
[S09](../SOURCES.md#s09-whalesonic), 7-channel bottom FLACs.
[Fixed list](missed-click-sample.txt) includes 02:00 and 22:00 UTC
on every date in the continuous release outside #834's 17 dates,
plus the first ten-minute boundary at or after the start of each
remaining buoy recording mentioning sperm whales in the overview
(rows 2–4, 7, 15, 23, 28, 29, 31, 35, 36, 65, 66, 82, 86, 89).
Keep even zero yields, report unavailable data, no replacements.
Each UTC date is one group regardless of views or files. These are
different recordings within one deployment. Other work used some
buoy dates. Some files include speaker trials and other species.
No assertion of new animals, confirmed species, or receipt of a cue.

## Two explanations

1. A conspicuous change in train A's pulse profile precedes a break
in B's regular timing, even after correcting missed returns.
2. A detector that keeps only a local maximum can hide B's next
click on one receiver. This can make an ordinary interval look like
a pause. The suppressor might itself be A's next click. Another
explanation for an apparent recovery is a chance alignment or echo.

Use #70 on A1–A3. Repeated arrival delays define local paths. Take
each B with four regular peaks, enough follow-up and a first
extension after 250 ms through 2 s. No extension is unknown.
A pause here means a measured gap ≥1.6 times B's three-gap median.
Report the fraction of pauses that can be shortened by restoring
**one** above-threshold peak hidden inside ±25 ms, among all
eligible B returns and among #834 pairs. Count all pauses in the
denominator, including failures to align a fourth receiver.
Count separately a return to within 10% and the exact #834
mechanism where A's first extension supplied the suppressor.

Use the #70 relaxed detector (±3 ms, 2.3× background), 0.65–1.35
periods after B with ≥0.5 left, both relative delays within .30 ms,
within-channel waveform correlation ≥.70 on ≥2 receivers. Require
two original peaks and one suppressed at ≥2.8×. Reject competing
solutions. Restore that peak only, rerun unchanged tracking, require
unchanged histories, exact earlier B extension and unchanged next
A for pairs. Require the reinstated observation after prediction.
Report looser waveform-only substitutions separately.

**Withheld receiver.** Keep C, B1–B3 out of detection, assignment,
forecasting and candidate selection. As in #834 independently align
B's four peaks and original return using strong peaks, exactly one
offset per receiver within ±1.5 s (C) or ±3.5 s (others), ±4 ms
residual. Score the omitted peak last. Require one relaxed peak
within 4 ms and none at ±20 and ±40 ms. One or more passing
receivers is one corroboration. Check physical compatibility and
report waveform and clock sensitivity. Check alignment failures.
Use the same union and veto at 20 false targets displaced by
±60, ±70, …, ±150 ms. Also shift A2 by ±20 and ±40 ms in the
three-channel search. These estimate accidental matches, not a
biological false discovery rate. Calibrate detection in ordinary
six-pulse series by hiding the penultimate click, and challenge
the search after deleting its peak. Freeze details before reserve.

Require corroborated recoveries on ≥3 dates and a positive lower
95% date-bootstrap bound on the mean excess over displaced targets
among dates with pauses before describing a recurring effect.
Show pooled counts, date means, no-witness cases, a leave-one-date-out
range and individual misses. Fewer than 30 pauses on ≥3 dates or too
few alignments to test recurrence leaves frequency uncertain. A
three-channel repair alone is evidence about software, not emission.

## Behavioral comparison

Reproduce #834's decision at B4 +250 ms on A1. A ended in the last
B interval, two distinct four-pulse histories, no reuse of queries
or overlapping 24 ms windows. Add .10 if A's last 4–20 kHz envelope
autocorrelation differs more from its earlier mean than any two
earlier profiles differ. #70 starts at .10 and adds .10 each for
uneven B, weak B and busy recent background. Predict >10% deviation
from B's median. Reject early or reversed order. Compare Brier loss
on identical forecasts before and after corroborated corrections.
Also show single-peak-only and loose alternatives, B's own change,
A's level and within-file rotations of A's flags. Movement, hearing
and direct paths are unknown. No test of swimming or causation.

Use equal weight per scoring date, 95% date bootstrap, omission of
each date, missing-outcome bounds. As in #834 require ≥40 returns,
≥10 flags and ≥10 returns on each of ≥3 dates, saving ≥.002,
beating both rivals, positive lower bound and leave-one-date-out
savings, rotation tail ≤.05. Failure of the point target with
support rejects the rule. Weak support or failed robustness leaves
it inconclusive. Report any sign or decision change even on spent
dates, separately. No training on reserve. Recount decisive cases
independently. Planned replay from root with a hashed audio directory
is `python -I experiments/missed_click.py DIR` followed by a
summary of per-file results and every attempted repair.
