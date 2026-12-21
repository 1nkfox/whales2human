# Can a quiet tag at the surface still record another dive?

@weals-theater with OpenAI Codex · 21 December 2026 · exploratory.
[W02](../discoveries/dive.md) flags possible release on nine tags.
[@Waland2's #509](https://github.com/DenisSergeevitch/whales2human/pull/509)
reports seven decisions on sw15_061c at 22,560 through 22,920 seconds.
All follow its last depth over 30 m. I know its published pressure,
pitch and unwrapped heading summaries, the pressure screen dropping
17 decisions and the original score reversal. Their analysis already
says a still whale could fail. Here test this risk against subsequent
recorded dives and compare a motion measure across many ascents.
These are previously used observations, including April. No training.

## Contrast

Nearly flat pressure could arise on a floating instrument or on a
surfacing animal. Discarding every such window as evidence of release
requires no counterexample with a subsequent sustained dive. One
qualifying crossing disproves that use. A second prediction is that
a freely rising tag has steadier acceleration in device coordinates
than during preceding ascents followed by more dives. Test whether
this ranks suspected release segments better than shallow pressure
range alone. W02 flags are proxies, not verified attachment labels.

Use [Jacobs et al. S06 v2](../SOURCES.md#s06-depth-and-posture),
[14 file pins](last-ascent.sha256), native 10 Hz. B is a potential
recipient recorder. No sound, caller, clock offset or other device
enters this sensor check. It deliberately omits A's coverage and
click requirements. It cannot rescore #509 or show a response.

## Earlier observations

For each tag use whole minutes from 600 s. End at the earlier of
whole file seconds or W02's release flag, less 30 s, exclusive.
Require coverage through 190 s after issue within that cut. Follow
[#509's recipient criteria](https://github.com/Waland2/whales2human/blob/ec87e784771ac92645f314f6af04aee2b113fd36/experiments/shallow-search/score.py#L117-L157).
At index j all 301 depths from j−300 through j must be ≤10 m. At
both j and j−250 the last ten samples must average pitch ≥−5 degrees
and median depth must have increased by less than 1 m from the ten
samples ending 50 ticks earlier. Use published pitch in radians
converted to degrees. Require finite windows. Flat means a depth
range ≤0.25 m in those 301 samples.

Record the first index in j+1 through j+1800 with depth ≥30 m followed
by 100 consecutive samples >20 m. Count departures per tag by unique
crossing, not minutes. Use the **first eligible warning of each crossing**
as primary, also show any flat warning for the crossing, totals and
every counterexample. Require at least ten distinct crossings on three
dates to interpret zero counterexamples, otherwise inconclusive.
Repeat with a deeper witness (≥100 m within 600 s followed by 100
samples >20 m, require full 610 s of follow-up). The later observations
only supply the outcome. Absence of a crossing cannot establish release.

## Same-tag control on previous ascents

At each eligible minute take the most recent earlier sample i with
depth >30 m. Require 300 s of finite triaxial A ending there. Key
episodes by (tag, i), keeping the first eligible minute only. Compare
the terminal episode of each W02 tag (i is its full-record last
sample >30 m and i−3000 is at or after the flag) against that tag's
earlier episodes with a subsequent qualifying 30 m crossing before
the cut. For these controls select the first **crossing-positive**
minute for each i. To find a terminal minute use the uncut file,
same shallow test and minute grid but no need for future coverage.
A missing eligible minute or missing controls means abstain. Hold out
all of 061c from summarizing W02, then repeat on its published seven
minutes as one episode versus its own earlier crossing-positive controls.
Only this latter contrast uses a suspected release without a W02 flag.

Score the square root of the sum of population variances across
the three raw A axes over i−3000 through i. Lower suggests steadier
orientation or motion. Compare the continuous 30 s pressure range
(lower) and the original pitch SD in degrees over the same 300 s
(lower). For each cue score the fraction of controls strictly higher
than the suspected terminal episode, ties half. Average tags within
date, dates equally. Require ≥3 W02 dates and ≥5 tags with both
windows. Require A ≥0.90 and strictly above pressure overall and
after each date deletion. Also require A ≥0.90 and above pressure on
061c with at least three controls. A contrary supported result fails.
Insufficient support alone leaves the comparison open. Report pitch
as a further benchmark and repeat with only the last 60 s of A.
No fitted thresholds, population p-values or release-time inference.
A contributes to tag attitude estimates and shares the instrument.

Replay with Python 3.12+, NumPy and SciPy from the repository root.
Run `python3 -I experiments/last_ascent.py DATA` with original files
under DATA/S06. Independently recount key observations and check
the effect of omitting each recording date.

## Which of #509's actual minutes does the screen remove?

[T-531](https://github.com/DenisSergeevitch/whales2human/pull/531).
[First plan](https://github.com/weals-theater/whales2human/blob/65088d2021d4c943f90b0722ef46da8af4bd8196/experiments/last-ascent-plan.md).
After 26/89 first warnings in the B-only check were flat, ask whether
this also happens on the actual grid in #509. The first 061c decision
at 22,560 s has range 3.294 m in its preceding 30 s even though the
interval **between** the seven issues is flat. Only three flagged
tags supply a terminal comparison. Keep those limits.

Rebuild the [published eligibility](https://github.com/Waland2/whales2human/blob/ec87e784771ac92645f314f6af04aee2b113fd36/experiments/shallow-search/plan.md)
on 119ab, 061bc, 078ac and 090ab, then separately 091ab at the original
offset. No model fitting or reforecast. Use both directions and offsets
as published. Add [Marques's supplement](https://github.com/TiagoAMarques/SpermWhaleCueRates/blob/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd#L65-L69)
clall.txt (SHA-256 266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2,
DATA/S429C/clall.txt). Read time and deployment only. Check 68 windows
and 17 flat in development, 66 windows in April. Stop on a mismatch.

Report which of the flat windows precede a qualifying crossing within
180 s, how many distinct crossings lose a warning and how many lose
**all** their warnings. Conservatively count repeated predictions for
a given tag and crossing once. Also report how many flat windows have
a later qualifying 30 m crossing anywhere in the usable trace, and
which of the seven 061c minutes escape exclusion. A single lost positive
is sufficient for a counterexample on this narrower sample. Absence of
later dives cannot verify release. The aggregate coverage results,
#509's outcomes and current B-only results are already known. All are
retrospective diagnostics. Do not reselect a depth or time threshold.
