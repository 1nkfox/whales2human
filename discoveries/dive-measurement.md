# W02 · Could measurement error change the two March 31 forecasts?

A second recorder puts the five-click opening in row **2552 at 511.19 ms**,
against **507.15 ms** on the caller's tag. Both exceed the 500 ms boundary.
The likely match would have been missed by requiring all four gaps to agree
within 2 ms. The last gap differs by 3.27 ms.

This [exploratory check](../experiments/w02-measurement-plan.md) keeps the
[45 W02 decisions](../experiments/dive-events.csv) fixed. We knew the five
disagreements and the individual margins before testing these two. No new
encounter enters the score. A second recorder can corroborate a timing
classification without identifying the caller or measuring sensor error.

## Find the other opening without using its duration

Use [Sharma et al., S01](../SOURCES.md#s01-dominica-dialogues) row numbers
including the header. For each target on sw090b, leave it out before pairing
other openings with sw090a. Follow the [paired descent](../theories/current/paired-descent.md)
timing check. Each of four gaps must agree to under 2 ms. Keep one-to-one
pairs in the unique most populated one-second offset bin with at least five
matches. Take the median offset of the three closest pairs within 120 s.

Project the target start onto sw090a. Require exactly one annotated start
within 100 ms, counting short calls too, then require at least five clicks.
Only now compare the target gaps. Both matches are provisional. This is a
retrospective check and uses neighbors that can come after the target.

| Target on b | Local pairs | Three reference pairs, a/b | Offset b − a (s) | Unique a row | Start residual (ms) | Span b → a (ms) |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 2472 | 11 | 2185/2473, 2186/2474, 2187/2475 | −1449.7137 | 2184 | +0.3 | 191.9750 → 191.8024 |
| 2552 | 9 | 2265/2553, 2266/2554, 2263/2551 | −1449.6632 | 2264 | −0.3 | 507.1500 → 511.1917 |

For 2552 the four differences (a minus b) are +0.7917, −0.0083, −0.0084
and +3.2667 ms. Their sum is **+4.0417 ms**. Substituting either or both
second spans at the original b onset and checking depth and return again
leaves both forecasts unchanged. Clock behavior, travel paths, annotation
choices and a wrong match could contribute to the differences. The other
wearer's motion never replaces the caller's.

The onset, click count and four gaps on b also agree with
[Assayag et al., S19A](../SOURCES.md#s19a-retagged-deployment) rows 2438 and
2517 and [Gero and DSWP, S81A](../SOURCES.md#s81a-april-annotations) rows
2450 and 2529. These are related annotations. Agreement across copies cannot
bound errors shared by the original marks.

## Move the pressure clock

[Jacobs et al., S06](../SOURCES.md#s06-depth-and-posture) provide processed
10 Hz pressure. Reproduce [W02](dive.md) with the trailing five-sample
median. Move both endpoints of the speed estimate, the fifth click and the
entire return window together on all three sw090b trips. No eligibility,
speed classification or outcome changes at any of 21 integer shifts from
−10 to +10 samples. These are stress tests. Their frequency gives no
probability of a timing error.

| Row | −0.1 s | Original speed | +0.1 s | Range on ±1 s grid (m/s) |
| --- | ---: | ---: | ---: | ---: |
| 2398 | 0.92761 | 0.92946 | 0.92720 | 0.90641–0.94558 |
| 2472 | 0.86093 | 0.85988 | 0.86141 | 0.82515–0.88754 |
| 2552 | 1.21205 | 1.21791 | 1.21957 | 1.18302–1.23469 |

Both targets stayed away for at least 20 minutes. For each of the 12,000
possible return starts before the deadline, take the deepest filtered
sample in the next 50 samples including that start. Even the smallest
such maximum exceeds 10 m by 42.88 m (2472) and 195.52 m (2552).
At fixed timing, a uniform downward correction of the depth readings
would first lose eligibility at click five, after 38.31 and 189.00 m.

## What would change the score?

The speed boundary is 4.5 m of descent between six and one seconds before
the first click. Constant additive depth bias cancels. If each pressure
sample can be wrong by at most ε, each median can move by at most ε,
and their difference by at most 2ε. Shifting both five-sample windows
in opposite directions attains this bound. The replay checks both sides
of it. A common shift of all click times cancels from the opening span.

| Row | To switch speed | To switch sound |
| --- | --- | --- |
| 2472 | Increase the 4.299391 m difference to at least 4.5 m (about +20.06 cm, or 10.03 cm each in opposition) | Lengthen by at least 308.025 ms |
| 2552 | Reduce the 6.089547 m difference to below 4.5 m (about 79.48 cm each in opposition) | Shorten by **more than 7.15 ms**, or more than 3.575 ms per endpoint in opposition |

Exactly 500 ms still predicts a short trip. If each printed gap was rounded
to the nearest last displayed digit, the summed rounding bounds are 0.00020
and 0.00515 ms. Both onsets have a half-unit of 0.05 ms. Even together these
cannot reach the nearest pressure index boundary (5.475 ms across these two
calls). Printed precision does not measure physical accuracy.

| Scenario on the same 45 trips | Speed correct | Sound correct | Speed − sound, pooled (pp) | Equal weight per date (pp) |
| --- | ---: | ---: | ---: | ---: |
| Original, second spans or clock grid | 43 | 42 | +2.22 | +1.59 |
| Only 2472 speed switches | 44 | 42 | +4.44 | +2.78 |
| Only 2472 sound switches | 43 | 41 | +4.44 | +2.78 |
| Only 2552 speed switches | 42 | 42 | 0 | +0.40 |
| Only 2552 sound switches | 43 | 43 | 0 | +0.40 |
| Both original misses corrected | 44 | 43 | +2.22 | +1.59 |

The last five rows are counterfactuals. We have no deployment-specific
bound on pressure error, synchronization or the underlying click marks
in these files. Both candidate second views preserve the original classifications.
A calibrated pressure trace and blind, direct-path marking of synchronized
audio could test whether either original call was actually mismeasured.

[Run the check](../experiments/README.md#w02-measurement-check) ·
[Original finding](dive.md) · [PR #918](https://github.com/DenisSergeevitch/whales2human/pull/918)
