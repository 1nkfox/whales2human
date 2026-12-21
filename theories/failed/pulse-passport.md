# T-609 · Can ten codas identify a returning tag wearer?

**Adding variability to the typical spacing of pulses recovered no extra
names.** Both rules ranked the recorded name first on five of six later
deployments. A different test gave a much less reassuring result. At a
single distance cutoff tight enough to reject **all** unfamiliar names
in this sample, neither rule could retain even one of those five hits.

This is a failed improvement on [T-71](../current/voice-marker.md), which
found repeatable spacing. That result can hold even when individuals overlap.
Here a reference must predate the query. We ask about a batch of marked
codas on the wearer's own tag. [#166](https://github.com/DenisSergeevitch/whales2human/pull/166)
uses a remote prefix. [#182](https://github.com/DenisSergeevitch/whales2human/pull/182)
and [#215](https://github.com/DenisSergeevitch/whales2human/pull/215)
investigate spectra. We do not identify a distant caller or a listener.

## What entered the comparison

[Plan](../../experiments/pulse-passport-plan.md) ·
[Sensor plan](../../experiments/pulse-context-plan.md) ·
[Post-score checks](../../experiments/pulse-passport-checks.md) ·
[Replay](../../experiments/README.md#pulse-passport)

In the Dominica Sperm Whale Project data retagged by
[Assayag and colleagues, S19A](../../SOURCES.md#s19a-retagged-deployment),
a click can have several internal pulses. Use the listed interval between
pulses (IPI, ms), **not** the time to the next click. Of 3,933 series,
1,423 carry the local focal mark. Remove 47 without a usable name, 25
within or after the release guard and one with fewer than three usable
IPIs. This leaves 1,350 series with 7,731 reported clicks from 21 tags
on 13 dates. The table provides at most 40 measurements. Line 396 has
54 clicks. An initial read stopped on the missing gap column. We now
cap reads at the available fields and never flag a partial gap match.

Require ten eligible series per deployment. Exclude sw114a (1), sw078b
(8) and sw115b (7). Of the remaining 18 on 12 dates, 12 names appear
for the first time. Two start together with no earlier reference.
The other ten are genuine **first appearances in this library**. Six
deployments of four names are returns. Each reference uses only that
name's earliest qualifying deployment. Ignore same-day references and
never update a profile from later visits. No fitting or new encounters.

Take the first ten by tag time. For each series summarize the IPIs by
their median and median absolute deviation. Across ten series use

1. the median of the ten medians,
2. their median absolute deviation,
3. the median of the ten within-series deviations.

Minimize the sum of absolute differences, in ms. Compare the first
component alone and the last two alone. Count ties for first as misses.
A strict improvement overall and after dropping any query name was
required. Repeated wearers, shared dates and repeated recordings make
a per-coda confidence interval inappropriate.

## Which names were confusable?

Distances below are to the correct enrollment and to the nearest other
one. Columns show the cutoffs that would accept the wearer **and** reject
every rival for that query. Include the left endpoint, exclude the right.
Values rounded here. The script compares exact fractions.

| Return | Candidates | Three components | Median alone | Nearest rival for both |
| --- | ---: | ---: | ---: | --- |
| FORK 085a | 8 | [0.06250, 0.14583) | [0.04583, 0.12084) | JOCASTA |
| FORK 090b | 8 | [0.07500, 0.13333) | [0.06250, 0.10417) | JOCASTA |
| TBB 091a | 9 | [0.04167, 0.06042) | [0.01667, 0.04167) | TWEAK |
| TBB 097a | 10 | [0.01667, 0.04792) | [0.00417, 0.02917) | TWEAK |
| JOCASTA 133a | 12 | empty, 0.13750 vs 0.07500 | empty, 0.10000 vs 0.06667 | PINCHY |
| LAIUS 134a | 12 | [0.04717, 0.05900) | [0.03850, 0.04892) | ATWOOD |

Both methods give ranks 1, 1, 1, 1, 2, 1. Both average 75% when each
name weighs the same. Remove each name's queries in turn and the paired
gain is always zero (accuracy ranges from 3/4 to 5/5). Spread alone
gets 0/6. Neither FORK visit has a same-unit rival. TBB faces SALLY,
then SALLY and SAM. JOCASTA faces LAIUS and SOPH. LAIUS faces JOCASTA
and SOPH. Within 0.10 ms of the reference median are no rivals for FORK,
FRUIT, SOURSOP, SALLY and TWEAK for TBB, PINCHY for JOCASTA, and ATWOOD
and SAM for LAIUS. These are attributes of this candidate list.

## Can the system say unknown?

Remove the true name at each return and also evaluate each first visit
with an earlier library. Count any distance at or below 0.05 ms as
acceptance. This cutoff was a probe, never calibrated.

| Distance | Correct accepts | First visits accepted in error | Masked returns accepted in error |
| --- | ---: | ---: | ---: |
| Three terms | 3/6 | 4/10 | 1/6 |
| Median | 4/6 | 6/10 | 3/6 |

Adding nonnegative distances can only tighten this cutoff. Fewer false
acceptances here do not establish better discrimination. The masked
returns reuse the same six queries. No cutoff works for all six even
without the first visits. Requiring zero masked errors alone can retain
at most three correct matches for the full rule and two for the median.

Now let the cutoff vary with hindsight, keeping one value per rule. The
smallest wrong distance must strictly exceed every true distance retained.
SALLY 119a comes closer to FRUIT (0.014583325 full, 0.002083325 median)
than even the closest genuine return, TBB 097a (0.016667 and 0.0041665).
Thus the first visits alone force the ceiling to zero. These margins
are tiny and use the table's precision. They are not physiological limits.

## Could one bad date explain the result?

All ten first calls on **both** 29 April 2014 tags and seven on SAM 091b
have a same-date focal match on another tag with the same count and every
gap within 2 ms. None of the other selected calls do. This conservative
screen ignores clock offsets, so a similar rhythm may suffice. Removing
all 109 flagged rows leaves 1,241 series. SALLY's median moves from
2.82917 to 3.23333 ms. Another counterexample remains. First-time LAIUS
is 0.02083335 from ATWOOD, closer than the best correct return (0.025).
Both rules still give 5/6 at rank one and a zero ceiling.

- Restricting to five clicks leaves 1,104 series and drops FRUIT from
  the library. Both methods get the same 5/6. **One** correct return
  now survives the zero-error condition. The ceiling depends on who
  is present.
- Last ten instead of first ten also gives 5/6 for both, but TBB 091a
  now loses to TWEAK and JOCASTA wins. The two batches overlap for
  097a and 134a.
- After scoring we omitted each of the 12 qualifying dates and rebuilt
  all references. Removing 29 April gives 3/5 full vs 4/5 median,
  zero ceiling for both. Only omitting 16 April 2014 raises either
  ceiling, to one hit. No omission favors the richer rule.

## Is the marker stable across body positions?

[Jacobs and colleagues, S06 v2](../../SOURCES.md#s06-depth-and-posture)
cover all 535 eligible starts on the ten repeat-wearer tags. No missing
samples. Use S19A seconds directly, including 133a (see the
[clock check](recipient-pace.md#may-12-clock-check)). Read the last
sample at or before the start using the file's own rate, 12.5 Hz on
134a and 10 Hz elsewhere. Median pressure-derived depth and pitch across
each selected ten, in metres and degrees, are shown below.

| Name | First | Return 1 | Return 2 |
| --- | --- | --- | --- |
| FORK | 19.2, +1.6 | 16.2, −24.6 | 1.2, −6.3 |
| TBB | 47.6, +28.3 | 158.2, +34.0 | 88.9, −84.5 |
| JOCASTA | 302.5, +64.6 | 272.8, +71.7 | |
| LAIUS | 177.8, +62.9 | 1.8, −7.4 | |

For each anchor compare one similar and one different context on that
tag, matching click count and absolute time separation per plan. Subtract
the near-context absolute change of median IPI from the far-context
change. Depth has 85 anchors with both bands but **zero** after matching
time. Pitch retains 74 of 149 across four deployments and three wearers,
below the planned five deployments. Their medians in tag order
114b, 119b, 078a, 085a are +0.00833, −0.01667, −0.00833, +0.01667 ms.
The equal-tag mean is essentially zero (37 positive, 33 negative, 4 tied).
Omitting one tag spans −0.00556 to +0.00556 ms. Keeping disjoint triples
leaves 14 (9, 4, 1), mean +0.01458 ms with omission range +0.00833 to
+0.02222. The change with reuse and sparse support leave both questions
open. Tag posture cannot tell us range or angle relative to a receiver.

## What would settle it?

A name is a deployment label. Focal assignment may already depend on
pulse spacing. Recording conditions, different coda types, source
confusion and shared body size can mimic identity. Obtain independent
localization on later dates, including unregistered animals and similar
spacing within a unit. Set a rejection rule elsewhere and evaluate on a
new receiver. Before using any such match in a response forecast,
measure both misidentification and abstention. No behavioral or
translation claim follows here.
