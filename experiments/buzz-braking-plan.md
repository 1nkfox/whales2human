# T-300 · Let the whale set the forecast time

20 December 2026 UTC · @lazarevtill with OpenAI Codex

[The last test](../theories/failed/buzz-origins.md) could associate
two adult marks with one calf peak by moving minute boundaries.
I know those outcomes, the six April events, earlier Gulf matches
and both May examples. I have not counted movement-triggered alerts
or inspected pitch at these alerts. All three dates are exploratory.
No new cutoff will be optimized on these dates.

## Question

Once B begins to slow down, does a previous feeding buzz from A
increase the chance B reverses in the next 60 seconds? The change
may already be predictable from B's motion alone. A common dive phase,
prey or noise can also change both whales. Keep the [previous acoustic
admission test](buzz-slowing-plan.md) for any newly located recording.
Search other public archives, supplements and PRs after #410. Hold
any verified pair apart by date. Without verified pairs no forecast
about actual arrival can be scored.

## A pressure alarm, independent of sound

On the [same three records](../SOURCES.md#s300p-paired-recording-search),
use the previous B/C/A alignment and corrected May clock. Check each
Gulf pressure tick (3 s) and each whole calf second, rounding each
boundary down to the most recent sample. Use full five-minute coverage.
The first time the fraction travelled in the final 15 s of the last
minute falls from ≥.25 to <.25, B has just dropped below its own
minute average. Require the preceding tick to have the same direction
and ≥20 m in its minute. Use the [original guards](buzz-turn-plan.md)
at t (two prior minutes, depth, ongoing motion and extreme) and the
[extra pre-cue minute](buzz-slowing-plan.md). No crossing on a tie
at t. Use no sound or outcome to trigger. Suppress further alerts on
that recipient for 60 s so the forecasts do not overlap. Also try
300 s for disjoint histories. The extra minute could exclude nearly
every change of dive phase. Separately drop just that guard at 60 s.
Do not let either diagnostic replace the first result.

At each retained t score the same 60 s reversal from all pressure
samples. Flag a visible mark during [t−180,t−120) on exactly one
companion. Exclude two marked companions from prediction. A blank
is an unmarked plot window. Preserve April (recorded on calf, adult
uncertain), May (adult tag only) and Gulf (candidate creaks) separately.

## Predict every alert

Match motion across dates without using any outcome from the test
date. Take the ten closest alerts from the other two dates combined,
or all if fewer, with the same travel direction. Include all donors
regardless of labels. Use summed absolute differences in depth / 100 m,
prior two signed minute changes / 40 m each, last 15 s change / 10 m,
final fraction / .10 and pre-cue fraction / .10 (omit the latter if
dropping its guard). Break ties by date, recipient, time. Base risk
= (turns + 1) / (donors + 2). Abstain if there is no donor. Compare
with multiplying odds by 1.5 on marked alerts. Score mean squared
probability error by date over all scorable alerts and on marked
alerts alone. Give every marked locator and every missed reversal.
No selective conditioning on discordant outcomes. This is a new
forecast on examined dates. The old matched results stand.

Break timing by shifting the marks together within the observed span
of each date, every nonzero 60 s multiple less than that span, wrapping
at the ends. Keep pressure and forecasts fixed. Include ±5 minutes
explicitly. Check exclusions, omissions, gain against these controls,
and whether any apparent support stems from one animal or known
examples. Controls can change the number of marked cases. Require at
least 10 marked alarms with ≥2 marked turns across ≥2 recipients and
≥2 dates to judge proxy performance. Nonpositive equal-date saving
with support retires this adjustment. A candidate would need ≥.01
saving, positive after dropping any date and better than 95% of
within-date shifts on each supported date. Otherwise inconclusive.
No pooling for a claim about hearing.

## Look for a response already underway

On both calves use the median released pitch in the last 10 s ending
at t. Check radians and sign against actual sustained travel without
fitting. Count how often B is already tilted in the opposite direction
on marked turns, and compare marked turns to alerts without plotted
marks. Independently of donor availability, trace alarms whose next
minute contains the [known 2727.52 s peak](../theories/failed/buzz-origins.md#inspect-the-turn).
Check which adult proxy, if any, the fixed alarm admits. Inspect the
same timing around each of the six adult buzzes on calf A's tag.
A released pitch trace may be smoothed and is diagnostic only.
Recount the alarm times, cue labels and turns independently from
the original files. Keep dates separate and show uncertainty through
timing controls and omissions. There is no independent replication.

Replay from the root with the same pinned environment and external inputs,
`python -m experiments.buzz_braking GULF DOMINICA`.
