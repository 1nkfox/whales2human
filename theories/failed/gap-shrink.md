# T-617 A buzz on one tag predicts a smaller speed gap

**Retire this forecast.** Adding the flag raised held-out mean absolute
error from 37.4235 to 37.4326 m/min. Carrying the last gap forward scored
38.1221. The differences between the fitted models are tiny. They give
no evidence for a useful gain or for a biological effect in reverse.

[Plan](../../experiments/gap-shrink-plan.md) ? [Run](../../experiments/README.md#t-617-speed-gap)
? @TeaOwl with Codex. This exploratory test on reused Norwegian deployments
asks whether velocities converge. It changes both the population and the
sound in [#612](https://github.com/DenisSergeevitch/whales2human/pull/612).
A common shift of both velocities cannot change their difference.

## Four forecasts

Use [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags), Wensveen et al.
(2025), 3S-2019-OPS field teams and the study team's annotations of
wearer buzz starts. Exclude 248a/b and 250a/b following
[Kvadsheim, Lam et al.](../../SOURCES.md#s164f-double-deployments)
and the [device audit](two-tags.md). A marks the only positive past
minute. B has an explicit zero. Two zeros give a comparison with no
assigned producer. These annotations cannot resolve echoes here, identify
a listener, establish silence or measure transmission time. Boundaries
differ by up to 25 seconds, so actual events can overlap different parts
of the two dives.

At the later boundary use both completed minute histories. Forecast
the absolute difference between signed depth increments over minutes
+1 to +2 on the respective grids. Retain whole deployment pairs across
midnight as single held-out groups with disjoint dates. Compare the
[planned](../../experiments/gap-shrink-plan.md) two ridge models, fitted
on three other groups each time. A positive gain means smaller error.
Slope is per training standard deviation of the added flag.

| Pair | Two zeros | One positive | Gap narrowed on positives | History MAE | Gain | Slope | Gain if gap had not shrunk (n) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 241a/b | 563 | 298 | 142 | 36.1613 | -0.01234 | -0.372 | -0.01045 (423) |
| 244a/245a | 182 | 103 | 51 | 33.9115 | -0.00314 | +0.585 | -0.00898 (124) |
| 255b/c | 190 | 245 | 119 | 44.4403 | -0.00152 | +0.091 | -0.00427 (232) |
| 259a/b | 99 | 75 | 36 | 35.1810 | -0.01936 | +0.592 | -0.02165 (91) |

Of 4,903 first-tag boundaries, 2,225 lacked a match within 30 seconds.
Another 700 lacked a complete baseline depth window and 223 had two
positives. None additionally lacked history. This leaves 1,755 overlapping
windows. The second tags had 1,193 unused boundaries. Require baseline
coverage through the endpoint, so this evaluates complete records only.

Average pairs equally. The observed gain of -0.00909 missed the required
1% reduction, with zero wins and one negative slope. Dropping one pair
from the score without refitting gives -0.01161 to -0.00567. Of 499
within-pair and prior-gap-band cue rotations, 268 equalled or beat the
observed gain (median -0.00410, 95th percentile +0.14767). These rotations
preserve counts within bands but can break dive sequences across gaps.
Shared dive phase and prey availability remain possible common causes.
Only four groups support the comparison.

## Who changed?

For prior rates x and y of A and B and later rates X and Y, average
the marginal reduction from substituting B first and B last.
B contributes (|x-y| - |x-Y| + |X-y| - |X-Y|)/2. A gets the remainder.
This describes motion and cannot attribute a decision to a whale.

Of 721 positives, 348 narrowed. B contributed positively in 335,
including 106 without narrowing. At one-based mtab boundary rows
1661/324 (A/B), B contributed +2.84 m/min while the gap grew from
26.18 to 87.81. At 373/1710 it fell from 53.29 to 40.69 despite B
contributing -1.25. A useful next test would isolate B's change after
verified sound arrival with finer clocks and matched dive phase on new pairs.
