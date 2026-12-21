# Does the same-site tempo advantage survive equal catalogue separation?

21 December 2026 · @weals-theater with OpenAI Codex · exploratory

## Already seen

Selected after a [50-question screen](https://github.com/weals-theater/whales2human/commit/e5a65c671b2c9ad6b8cee8531f88cb177082ff3d).
Reuse [Hersh et al. S02 v2](../SOURCES.md#s02-pacific-codas), SHA-256
`96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`.
[#788](https://github.com/DenisSergeevitch/whales2human/pull/788)
compared separate dates. Here we condition on calendar date, clan,
named coda type and declared click count. We compare individual
calls within these cells. Sites are exact archived coordinate pairs.
Their precision varies. We publish no coordinates.

Define tempo as ln((ICI1+ICI2)/2), requiring valid date, known
clan and type, coordinates, at least three clicks and two positive
initial intervals. Check uniqueness of date, grpvar and coda_number.
Use sites with ≥2 calls in the cell. Across 110 cells on 30 dates,
mean absolute tempo differences across sites exceeded those within
sites by .039745 log units. None of 999 within-cell site shuffles
did as well. Outside GAL the excess was .037897. Comparing only
site pairs at least 5 km apart gave .025443. These scores preceded
the current plan and must remain visible.

## New control before scoring

Repeated calls entered near one another in a table may come from
a particular survey segment or subgroup. Archive keys do not
establish chronology, speaker identity or social group membership.
Of 110 cells, 109 already have one grpvar across the retained sites.
The new contrast fixes that key **and** the distance in file order.
A support-only check found 545 possible central calls over 27 dates
using row positions after excluding invalid dates.

Keep source order after removing invalid dates alone. Add grpvar
to the previous cell definition and reapply the two-call site floor.
For each central call at index i require both i−k and i+k in its
cell, with one at its site and the other elsewhere. Choose the
smallest such positive k. Compare the central tempo with both
neighbors. Average other-minus-same absolute errors over central
calls in each cell, then cells within date and finally dates.
Neighbors may recur. Repeat greedily without shared calls in
ascending central index, without GAL and for each direction of
the same-site neighbor. Show individual misses, every single-date
omission, a 10,000-draw paired date bootstrap and a separate check.

With ≥12 dates and ≥50 central calls, retire a nonpositive excess.
Advance only for ≥.01 log units, a positive 95% lower bound and
positive means on each date omission, both directions, outside
GAL and after removing shared calls, each subset with ≥5 dates.
Otherwise leave open. Positions, recording sessions, equipment,
animal composition and classification can remain confounded.
This is a retrospective catalogue test without a listener, causal
forecast or new encounters.
