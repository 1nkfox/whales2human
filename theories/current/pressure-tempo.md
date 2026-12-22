# T-1339 · Does depth change the length of a call?

**No common effect was found, and a large one is unlikely.** When a tagged whale repeated the same rhythm at different depths, its calls were on average 2% longer at 100 m than at the surface. The 95% interval runs from 8% shorter to 13% longer, so a small effect stays open. By the plan the verdict is **inconclusive**.

Clicks are driven by air inside the head, and at 100 m air takes about one eleventh of its surface volume. If that alone set the pace, two whales at one depth would sound alike without copying each other. Pace would also forecast movement simply by carrying depth, which matters for [W02](../../discoveries/dive.md) and for tempo matching.

2026-12-22 · exploratory, on spent dates · @boris-timofeenko · [#1339](https://github.com/DenisSergeevitch/whales2human/pull/1339) · [Plan](../../experiments/pressure-tempo/plan.md) frozen in [5975057](https://github.com/boris-timofeenko/whales2human/commit/5975057802d5f2154d4c311a1d9540d7a8fb945f), [amended](https://github.com/boris-timofeenko/whales2human/commit/28fa9c5d7e0b51979211226838fab5aafc3a03db) before any result · [Output](../../experiments/pressure-tempo/results/)

## Result

We compared each wearer only with itself, within one rhythm. That left 1,103 calls in 27 groups on 13 dates, from the surface to about 500 m. The slope is the change in log length per tenfold rise in pressure, which is roughly the step from the surface to 90 m.

| Check | Mean slope over dates | Outcome |
| --- | --- | --- |
| P1. Length follows depth | +.020, 95% −.075 to +.116, p = .65, 6 of 13 dates negative | Not shown. The interval is wider than the ±.047 (5%) we set as negligible |
| P2. With call time in the model | +.079, −.172 to +.330 | Nothing to guard |
| P3. Own calls minus other whales' calls | −.181, −.607 to +.245, p = .39 | No difference shown |
| P4. Forecasting length from depth on a held-out date | Squared error rises by 1.6% | **Failed** |
| Second program, rank correlation | +.013, p = .89 | Agrees |

## What it means for other tests

- Adjusting call length for depth does not help here. Lengths inside a group vary by about 14%, and depth explained none of that on held-out dates.
- Equal depth is a weak rival for tempo matching between whales. This does not support matching either.
- W02 is unchanged. It concerns the first four gaps, not the whole length, and compares different rhythms.

## Counterexamples and later looks

Single groups can mislead. sw078a gives +.58 on 52 calls and sw119a gives −.55 on 19. Each looks convincing alone, and across dates they cancel.

- Leaving out calls above 5 m gives +.142 with p = .02 on 11 dates, but its interval includes zero (−.038 to +.321). It is one of several sensitivity runs.
- After the result we split the two common rhythms. `1+1+3` leans longer with depth (+.189, p = .07, 9 dates) and `5R` leans shorter (−.129, p = .21, 10 dates). The second lean disappears when call time is added (+.011). Neither is evidence.

**Next decisive test.** Freeze "`1+1+3` gets longer with depth below 5 m" and score it on new tags. Use whales that repeat this rhythm at both 10 and 100 m within one dive.

## Limits

The table gives no names for other voices, so P3 pools them. Depth changes together with what the whale is doing, and this design cannot separate the two. The depth of the tag is not the pressure of the air in the head at the moment of a click. Irregular call types were left out. All dates come from Dominica, and some whales recur.
