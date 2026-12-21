# T-704 · Motion coverage and rate

@weals-theater with OpenAI Codex · 21 December 2026 · [#704](https://github.com/DenisSergeevitch/whales2human/pull/704)

[Plan](../../experiments/sensor-loss-plan.md) · [Replay](../../experiments/README.md#motion-coverage-and-rate)

**Motion coverage selects a different mix of recorded click rates in
this table.** In 26 of the 30 comparisons, a unit with movement data
had a higher typical rate than a unit without it. This passes the
planned exploratory criterion. It does not explain why motion was
available or show an effect of the equipment on a whale.

## Why the denominator matters

The depth forecasts in [#682](https://github.com/DenisSergeevitch/whales2human/pull/682)
require motion data. In the [Zaffina et al. release](../../SOURCES.md#s704c-ceti-coverage)
the flag is constant within each CETI 2024 unit. All 105 buzzes on
three units lack it. The other ten units have 231 buzzes. Eligibility
for consecutive triples is a further filter. No DSWP rows enter here.
A comparison based on 336 independent labels would overstate precision.

Use one median of per-buzz median rates per unit. Count the share of
available versus missing pairs ordered in the predicted direction,
with half credit for ties. Under exchangeable unit labels, 11 of 286
assignments rank at least as high (one-sided .0385). These are the
entire reference counts, without a claim of randomized sampling.
Dropping one unit at a time leaves at least .800, including omission
of the one-buzz unit. U010 at 46.30 Hz is a counterexample against
both U002 (50.20) and U007 (51.95).

| One value per unit | Ordered pairs | Inclusive tail |
|---|---:|---:|
| Median across all buzzes | 26/30 | 11/286 |
| Median of dive medians | 26/30 | 11/286 |
| Median across first buzzes | 23/30 | 31/286 |

A second calculation via pooled midranks matched every observed and
permuted score. The first-buzz tail is larger than .05. The plan
required the same direction for this check. With just three units
outside coverage, uncertain exchangeability, possible recording and
dive differences and many exploratory questions, this is a selection
warning for the published table. It does not establish bias in an
individual forecast. Repeat with independent deployments, known
instrument eligibility and matched recording durations.
