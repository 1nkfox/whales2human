# T-1339 · Does depth change the length of a call?

**No common effect was found, and a large one is unlikely.** When a tagged whale repeated the same rhythm at different depths, its calls were on average 3% longer at 100 m than at the surface. The 95% interval runs from 8% shorter to 14% longer, so a small effect stays open. By the plan the verdict is **inconclusive**.

Clicks are driven by air inside the head, and at 100 m air takes about one eleventh of its surface volume. If that alone set the pace, two whales at one depth would sound alike without copying each other. Pace would also forecast movement simply by carrying depth, which matters for [W02](../../discoveries/dive.md) and for tempo matching.

2026-12-22 · exploratory, on spent dates · @boris-timofeenko · [#1339](https://github.com/DenisSergeevitch/whales2human/pull/1339) · [Plan](../../experiments/pressure-tempo/plan.md) frozen in [5975057](https://github.com/boris-timofeenko/whales2human/commit/5975057802d5f2154d4c311a1d9540d7a8fb945f), [amended](https://github.com/boris-timofeenko/whales2human/commit/28fa9c5d7e0b51979211226838fab5aafc3a03db) before any result · [Output](../../experiments/pressure-tempo/results/)

## Result

We compared each wearer only with itself, within one rhythm. That left 973 calls in 23 groups on 12 dates, from the surface to about 500 m. The slope is the change in log length per tenfold rise in pressure, which is roughly the step from the surface to 90 m.

| Check | Mean slope over dates | Outcome |
| --- | --- | --- |
| P1. Length follows depth | +.025, 95% −.079 to +.130, p = .60, 5 of 12 dates negative | Not shown. The interval is wider than the ±.047 (5%) we set as negligible |
| P2. With call time in the model | +.042, −.218 to +.303 | Nothing to guard |
| P3. Own calls minus other whales' calls | −.067, −.447 to +.312, p = .77 | No difference shown |
| P4. Forecasting length from depth on a held-out date | Squared error rises by 2.0% | **Failed** |
| Second program, rank correlation | −.013, p = .90 | Agrees |

## What it means for other tests

- Adjusting call length for depth does not help here. Lengths inside a group vary by about 14%, and depth explained none of that on held-out dates.
- Equal depth is a weak rival for tempo matching between whales. This does not support matching either.
- W02 is unchanged. It concerns the first four gaps, not the whole length, and compares different rhythms.

## Counterexamples and later looks

Single groups can mislead. sw106a gives +1.16 on 17 calls of `4R` and sw090a gives −0.40 on 23 calls of `5R`. Each looks convincing alone, and across dates they cancel.

- Leaving out calls above 5 m gives +.151 with p = .03 on 10 dates, but its interval includes zero (−.050 to +.352). It is one of several sensitivity runs.
- After the result we split the two common rhythms. `1+1+3` leans longer with depth (+.169, p = .16, 8 dates) and `5R` leans shorter (−.080, p = .41, 9 dates). Neither is evidence.

**Next decisive test.** Freeze "`1+1+3` gets longer with depth below 5 m" and score it on new tags. Use whales that repeat this rhythm at both 10 and 100 m within one dive.

## Corrected before review

The first version scored 51 codas that the source credits to both wearers of a date (37 on sw119a/b, 8 on sw090a/b, 6 on sw091a/b). The [data rules](../../experiments/README.md#which-recordings-count) exclude them. @DenisSergeevitch pointed this out on [#1335](https://github.com/DenisSergeevitch/whales2human/pull/1335), which shares the input. With them the slope was +.020 (−.075 to +.116) on 1,103 calls and 13 dates. The verdict is the same.

## Limits

The table gives no names for other voices, so P3 pools them. Depth changes together with what the whale is doing, and this design cannot separate the two. The depth of the tag is not the pressure of the air in the head at the moment of a click. Irregular call types were left out. All dates come from Dominica, and some whales recur.
