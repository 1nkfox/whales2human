# Can millisecond rounding change the order we hear in a coda?

T-975 · [#975](https://github.com/DenisSergeevitch/whales2human/pull/975)
· @weals-theater with OpenAI Codex · 21 December 2026 · exploratory

[Plan and all definitions](https://github.com/weals-theater/whales2human/commit/caeb5cca6b7244ef57fb2a42a781fcc71a2626a8)
· [Replay](../../experiments/README.md#rounding-and-order)
· [Recount](../../experiments/round_order_check.py)

**Nine of 17 descriptions changed on more than 1% of calls under
both rounding procedures in both archives, including all lower
limits and date omissions.** The primary question, the set of
longest positions, is unresolved. Six predictions of change fall
below the threshold on at least one comparison. These are properties
of annotated intervals. They establish no perceptual threshold.

## Why order can change

[#962](https://github.com/DenisSergeevitch/whales2human/pull/962)
found extra equal intervals when rounding to milliseconds. Describing
a rhythm as rising or falling might avoid needing an exact match.
But a tie can break a rising run or remove a strict local maximum.
Rounding each gap separately is monotone. It can turn unequal gaps
into a tie, but cannot reverse them. Rounding click times first
also moves a shared endpoint, so one neighboring gap can gain
time as the other loses it. Neither procedure reveals the original
sample clock or the precision of the acoustic picks.

Here a change means the **whole statistic differs**, even if one
extra position joins a tie. It need not reverse a strict ordering.
For example, the inversion count is the number of gap pairs in
which the earlier gap is strictly longer. Under direct rounding
only ties can change it. Effects in the table share input values.
A stable total duration does not guarantee a stable local pattern.

## Archives and exclusions

Reuse [T-968](https://github.com/DenisSergeevitch/whales2human/pull/968)
timings. No unseen observations. Read the first six intervals of
calls with at least seven marks, with valid dates, positive gaps
and no evaluated gap below 1 ms. Keep dates with two eligible calls
or more. Exclude any date appearing anywhere in the other file,
including on a shorter row. No training, no comparison of whales
or roles, and no inference about missing clicks or later behavior.

| Catalogue | Rows | Short | Invalid | Sub-ms | Singleton | Shared date | Kept | Dates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Sharma et al. S01](../../SOURCES.md#s01-dominica-dialogues) | 8,719 | 7,747 | 2 | 3 | 9 | 30 | 928 | 61 |
| [Hersh et al. S02](../../SOURCES.md#s02-pacific-codas) | 24,237 | 17,704 | 36 | 0 | 12 | 0 | 6,485 | 206 |

Use DominicaCodas (2005–2012) and the Pacific v2 table. Preserve
original decimals and all tied indices. Sign includes zero. For
each call round the six gaps independently to the nearest millisecond
with exact halfway cases rounded up. For the second reading add
gaps cumulatively from zero. Use the same uniform grid offset for
all seven marks. Round the marks and difference them. Integrate
over one millisecond by partitioning at every half-millisecond
crossing and summing the widths where the statistic changes.
An offset fraction is a sensitivity measure. The true offset is
unknown.

## Which descriptions move?

Each pair gives **gap / click** rounding in percent. Average calls
within each date then weight dates equally. L is the lower end of
a two-sided 95% interval from 9,999 date resamples (seed 45962).
Support requires all four point rates ≥1%, all four L and every
omitted-date average strictly above 1%. A point below 1% fails this
specific instability prediction. The replay prints upper limits,
omission ranges and case counts. No adjustment for selection among
these related questions in the wider 50-question search.

| Description | Dominica | L | Pacific | L | Decision |
|---|---:|---:|---:|---:|---|
| longest | 2.219 / 2.776 | 0.887 / 1.616 | 1.112 / 1.258 | 0.662 / 0.798 | open |
| shortest | 5.234 / 5.590 | 3.011 / 3.713 | 2.033 / 2.331 | 1.403 / 1.721 | supported |
| largest-step | 3.384 / 4.283 | 1.839 / 2.618 | 1.767 / 2.430 | 1.215 / 1.829 | supported |
| smallest-step | 11.318 / 12.371 | 7.788 / 9.015 | 4.927 / 6.451 | 3.603 / 5.106 | supported |
| maxima | 3.328 / 4.435 | 1.536 / 2.735 | 1.498 / 1.986 | 0.993 / 1.436 | open |
| minima | 4.448 / 6.076 | 2.448 / 4.000 | 2.100 / 2.670 | 1.513 / 2.049 | supported |
| rise | 2.763 / 4.458 | 1.104 / 2.559 | 1.875 / 2.688 | 1.267 / 2.020 | supported |
| fall | 5.057 / 5.611 | 2.930 / 3.595 | 1.759 / 2.334 | 1.214 / 1.722 | supported |
| inversions | 11.323 / 12.907 | 7.635 / 9.477 | 4.836 / 5.830 | 3.616 / 4.581 | supported |
| bends | 5.644 / 8.367 | 3.391 / 5.758 | 2.849 / 3.699 | 2.066 / 2.823 | supported |
| half-time | 0.929 / 0.973 | 0.000 / 0.176 | 0.199 / 0.146 | 0.051 / 0.062 | fail |
| half-median | 0.803 / 1.103 | 0.211 / 0.596 | 0.668 / 0.703 | 0.388 / 0.456 | fail |
| half-range | 1.124 / 1.069 | 0.352 / 0.445 | 0.582 / 0.821 | 0.298 / 0.569 | fail |
| parity | 0.883 / 1.101 | 0.242 / 0.585 | 0.502 / 0.601 | 0.239 / 0.385 | fail |
| paired | 0.648 / 2.067 | 0.207 / 1.151 | 0.738 / 0.870 | 0.428 / 0.579 | fail |
| curvature | 4.032 / 4.963 | 2.154 / 3.240 | 1.861 / 2.748 | 1.354 / 2.139 | supported |
| trend | 0.177 / 0.436 | 0.000 / 0.106 | 0.242 / 0.151 | 0.067 / 0.068 | fail |

Longest and shortest retain every index attaining that extreme.
Step measures absolute change between consecutive gaps. Maxima and
minima count strict interior peaks and troughs. Rise and fall give
the longest run in gaps, with ties ending the run. Bends are the
turning positions, keeping no ties. Half comparisons take the sign
of the difference in sum, median or range between the last three
gaps and the first three. Parity uses the sign of odd minus even
sums. Paired counts how often gap i+3 exceeds gap i for i from 1
through 3. Curvature selects all largest absolute second differences.
Trend uses the sign of the fitted slope on positions 1 through 6.

## What happens to the longest position?

On Dominica 17 of 928 change under gap rounding. Under click rounding
55 change for some offsets and none for every offset (24.058 expected).
In the Pacific the corresponding counts are 88 of 6,485, 222 for some
but not all offsets and three for every offset (99.264 expected).
These case totals weight large days more than the main rate does.

- Dominica gap rounding 2.219% (95% interval 0.887–3.857), click
  rounding 2.776% (1.616–4.182). Omitting a date leaves 1.700–2.256%
  and 2.378–2.822%.
- Pacific gap rounding 1.112% (0.662–1.646) and click rounding
  1.258% (0.798–1.803). Omitting a date leaves 0.955–1.117%
  and 1.120–1.264%. The first can drop below threshold.
- On 2 June 2012, Dominica CSV line 4519, gap one stays the sole
  longest under gap rounding. In 90% of click offsets gap five
  joins it. On 6 April 1991, Pacific line 215, gap four joins gap
  one under gap rounding but does so for just 29.21% of click
  offsets. Lines count the header. The replay locates two more
  discordant examples selected after scoring.

The other unresolved case is the number of local maxima. The Pacific
lower limit under gap rounding is 0.993%, short of 1%. For contrast,
inversion counts change in 107 and 324 calls under direct rounding
and an expected 118.956 and 384.444 under click rounding. Only 2 and
11 calls change overall slope sign under direct rounding. Failing
the sensitivity criterion does not establish exact invariance.

Codex checked all 126,021 descriptor comparisons separately by
positional CSV parsing, bit masks for ties, an alternative slope
contrast and a shifted floor clock evaluated at Decimal midpoints.
Exact changed widths agreed. Repeating the date analysis via direct
draws agreed within 5 × 10⁻¹⁷ in rate units. The two checks reuse
calls, sheet conventions and potentially shared animals across dates.

**Next test.** Retain native sample times on independently picked
calls from new dates. Distinguish tied ranks from strict reversals
before comparing the same longest-position and maxima statistics.
Repeat both clocks with the same 1% floor on each new archive.
