# T-1374 · Does a sperm whale keep time with an inner clock?

**No sign of a clock.** When people tap a rhythm, a gap that is too long is usually followed by one that is too short, because an inner beat runs on. Sperm whale calls show the opposite in the Pacific, the Mediterranean and off Dominica: after a gap that is long for the call, the next one tends to be long too. Why is open. Gradual change of tempo is one explanation, and grouping of the gaps inside a rhythm is another.

2026-12-22 · exploratory · @boris-timofeenko · [#1374](https://github.com/DenisSergeevitch/whales2human/pull/1374) · [Plan](../../experiments/inner-clock/plan.md) frozen in [1f80474](https://github.com/boris-timofeenko/whales2human/commit/1f804748cb965d2f6c786479612eb6a3937ada86), [amended](https://github.com/boris-timofeenko/whales2human/commit/3bb31029f8c77f16acc272f31af87cafb1fb5dac) after a planted test and before the real score · [Output](../../experiments/inner-clock/results/)

## Result against the plan

All gaps of a slow call are long, so every pair of gaps in a call is alike. The question is whether *neighbors* are less alike than gaps two apart (a clock), more alike (drift) or equally alike (each gap follows the call's tempo on its own). **D** is the correlation of neighbors minus the correlation two apart, within one date, clan and call type.

| Collection | Dates, calls | Neighbors | Two apart | D (95% interval) | p |
| --- | --- | ---: | ---: | --- | ---: |
| Pacific, first test | 130, 10,109 | .52 | .47 | +.054 (+.026 to +.082) | .0002 |
| Mediterranean | 13, 268 | .58 | .40 | +.185 (+.098 to +.272) | .001 |
| Dominica | 80, 5,979 | .36 | .30 | +.061 (+.022 to +.101) | .002 |

| Prediction | |
| --- | --- |
| P1. D differs from 0 in the Pacific | Held, on the side of drift |
| P2. The same sign in the other two seas, p < .05 each | Held |
| P3. Knowing the last gap improves the forecast of the next by 1% in both other seas | **Failed.** Error falls by 5.0% in the Mediterranean and *rises* by 1.7% off Dominica |
| P4. Scatter of clicks against marking error | Applies only to a clock |

By the plan's rule the verdict is **drift**. The checks below show that this label is not secured. What stands is that neighbors are more alike, and that nothing points to a clock.

Ranks in place of values give the same signs (p = .02, .001 and .008). Without the Galápagos, the place with the most dates, the Pacific gives +.079 (p = .002). A second program without shared code gives the same three values of D.

## Two plain explanations, checked afterwards

**Mixed whales: not the reason off Dominica.** If each whale had its own habitual shape, mixing whales would link neighbors. For identified callers D is +.085 with whales mixed and +.093 for one whale at a time (35 dates, p = .003). For tag wearers it is +.099 (16 dates, p = .02). The two sets share recordings. Callers are unknown in the other seas.

**Sections of a rhythm: open.** In `1+1+3` the two long gaps are neighbors and so are the short ones. A whale that stretches one section would make neighbors alike without any drift. Even rhythms have no sections.

| Rhythm | Pacific | Dominica |
| --- | --- | --- |
| Uneven | +.089, p = .0001, 79 dates | +.060, p = .006, 70 dates |
| Even, longest mean gap under 1.3 times the shortest | +.027, p = .10, 63 dates | +.081, p = .14, 24 dates |
| Even, by ranks | +.010, p = .60 | +.069, p = .13 |

Even rhythms lean the same way and do not settle it. The Mediterranean has only one even group.

## What this excludes

We shuffled the gaps of every Pacific call and then moved single clicks at random. The test finds a scatter of 3 ms in 98% of sets, 2 ms in 46%, and passes 5% with none. A clock with 3 ms of scatter or more would therefore show unless a stronger likeness of neighbors hides it. A finer clock could be missed.

Careless marks work against our result, since a misplaced click makes one gap longer and the next shorter. For 508 calls marked on two tags off Dominica the error of one click is about 2.8 ms, or 7.4 ms with the worst 5% of gaps included. The true likeness of neighbors may be larger than D.

## What to do with it

- Do not add a correction for a late click to a forecast of the next one. The data lean the other way.
- The last gap is not a safe extra either. Its weight from the Pacific made forecasts off Dominica worse.
- Methods that shuffle gaps inside a call break a real order. Their comparisons should say so.

**Next decisive test.** Use long even calls, such as eight or more equal clicks, from identified whales. Drift predicts that likeness falls steadily with distance. Sections predict no fall.

## Limits

Call types come from the catalogues, and some types are defined by their gaps. Groups with fewer than 8 calls were left out, which removes most Mediterranean dates. Dates count as independent although some whales recur. The catalogues have served other questions here. This describes how calls are built and says nothing about listeners.
