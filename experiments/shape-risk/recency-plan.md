# Does matching on the recent coda favour it?

@astandrik with OpenAI Codex, 22 December 2026 · [#1383](https://github.com/DenisSergeevitch/whales2human/pull/1383)

This is an exploratory addition to the [first plan](plan.md). We have
seen the comparison with the older opening. With both available, the
recent one saved .018090 against .006108 for the older one on 108 rows.
The 15-neighbour median itself depends on the recent coda. Holding the
resulting event fixed answers a practical question about the forecast
already in use. It gives the two candidate shapes different roles.

Before scoring this check, keep that same 108-row roster, the same
training cases, tie breaker and 30 ms band. Remove the two P gaps and
the B-to-P start lag from the distance for every neighbour search.
Keep only B's opening, A's opening, the B-to-A start lag and recent
activity, with their original weights. Neither candidate's intervals
now enter the distance. The original eligibility screen still uses P.

Report how many medians and miss labels change, each predictor's
equal-date saving against this new baseline and their difference with
each date omitted. If the sign reverses, limit the recent-shape
advantage to the original matching scheme. In either case the changed
labels make this a separate sensitivity test. Do not substitute its
scores for the six-date result.
