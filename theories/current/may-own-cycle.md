# T-PRNUM · The own-cycle reply shortage on the May 2018 tags

**Status: supported (transferred, exploratory; underpowered design, one dominant tag).** @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [frozen plan](../../experiments/may-own-cycle-plan.md) · [scorer](../../experiments/may_own_cycle.py) · [independent check](../../experiments/may_own_cycle_check.py) · parent: [#465](https://github.com/DenisSergeevitch/whales2human/pull/465) (own-cycle shortage on the 2014–2016 tags)

## The question in plain words

A sperm whale carrying a tag (the *wearer*) makes codas, short patterns of
clicks. Earlier work found that the wearer seldom starts a coda in the
first 2 s after another whale's coda ends
([#104](https://github.com/DenisSergeevitch/whales2human/pull/104),
[#124](https://github.com/DenisSergeevitch/whales2human/pull/124)). Part of
that "shortage" can be the wearer's own pause: if other whales tend to
call right after the wearer, their codas end while the wearer is still
resting after its own coda.
[#465](https://github.com/DenisSergeevitch/whales2human/pull/465) compared
moments at the **same time since the wearer's own last coda** on the
2014–2016 Dominica tags. Most of the shortage disappeared there (0.46× under
rotation became 0.86×), and a residual hazard ratio of 0.78 remained.

This page applies the **same model, unchanged**, to other whales on other
days, annotated by another team. These are the May 2018 worksheets of
Gubnitsky et al. ([S04](../../SOURCES.md#s04-may-recordings)): sw140a and
sw140b on 20 May 2018, and sw143a on 23 May 2018.

## What was measured

- **Case:** a wearer silence interval. It runs from the last click of a wearer
  coda until the wearer's next coda starts (an *event*). It is censored at
  60 s, at the end of the annotated activity cluster, or at a duplicate-flagged row.
- **Cue:** a non-wearer coda (`Focal` = 0) whose last click fell in the
  last 2 s. Only codas that had finished by that moment are used.
- **Control:** a stratified Cox model whose clock is the time since the
  wearer's own last coda ended. Each tag gets its own free baseline. It also
  adjusts for recent non-wearer calling (a) and the wearer's own recent
  calling (w).
- **Comparisons:** E_own, the cue events expected at equal elapsed time if
  the cue did nothing, and E_rot, the cue events expected when non-wearer
  codas are rotated within each activity cluster (499 seeded rotations).

## Result

| | Value |
| --- | --- |
| Cases (intervals) / wearer starts (events) | 258 / 248 |
| Starts within 2 s of a non-wearer end (O) | **31** |
| Expected under rotation (E_rot) | 60.87 → **O/E_rot 0.51** |
| Expected at equal own elapsed time (E_own) | 42.16 → **O/E_own 0.74** |
| Hazard ratio for the cue (full model) | **0.640** (profile 95% interval 0.429–0.929, model-based) |
| Rotation p for HR this low or lower (predicted direction) | **0.002** (499 rotations; p for the opposite direction 1.000) |
| Held-out gain, leave one date out | **+0.0092** nats per start (20 May +0.0141, 23 May +0.0026) |
| HR fitted on 20 May alone / 23 May alone | 0.604 / 0.745 |
| Approximate power at the S19A value HR 0.78 | 0.35 |

| Stratum | Cases | Starts | O | E_own |
| --- | ---: | ---: | ---: | ---: |
| 20 May 2018 | 152 | 143 | 21 | 29.64 |
| 23 May 2018 | 106 | 105 | 10 | 12.52 |
| sw140a | 36 | 33 | 0 | 5.52 |
| sw140b | 116 | 110 | 21 | 24.11 |
| sw143a | 106 | 105 | 10 | 12.52 |

The frozen gates for "supported (transferred)" were β_cue < 0, rotation
p ≤ 0.05, pooled held-out gain > 0 and β_cue < 0 on each date fitted
alone. **All four passed. Verdict: supported (transferred, exploratory).**

Side by side with the earlier result:

| | 2014–2016 tags (#465) | May 2018 tags (this page) |
| --- | --- | --- |
| O/E_rot (raw shortage) | 0.46 | 0.51 |
| O/E_own (after own cycle) | 0.86 | 0.74 |
| HR | 0.78 (jackknife 0.63–0.96) | 0.64 (profile 0.43–0.93) |
| Held-out gain | +0.0014 | +0.0092 |

In both collections the own cycle explains a large part of the raw
shortage, and a residual below 1 remains.

## What weakens it

- **Low power and a small sample.** The design had only about 35% power
  to detect the S19A value. A significant estimate from a low-powered test
  tends to overstate the effect, so 0.64 is probably too strong. Read the
  transfer as "a residual below 1 is present again", not as "the residual is
  larger in 2018".
- **One tag dominates.** sw140b supplies 110 of 248 starts and 21 of 31 cue
  events. Without it, the refitted HR is 0.52 (10 cue events vs E_own
  18.05). In a post hoc check, the held-out gain without sw140b was negative
  (−0.028: +0.043 on 20 May, −0.051 on 23 May). The 23 May score was then
  trained on only 33 sw140a starts. The forecast gain is therefore not robust to
  the dominant tag, although the sign of the effect is.
- **sw140a shows the pattern only as an absence:** 0 cue events against 5.5
  expected.
- **Two dates and three tags.** These are cases, not animals. sw140a and
  sw140b were on the same day and may record the same whales.
- **Non-wearer voices are not separated** in S04, and a non-wearer end
  annotated on the wearer's tag need not be what the wearer heard.
- **Coverage.** The worksheets are annotated excerpts. An interval with no
  annotated wearer start is not silence, so follow-up stops at cluster ends.
  [#404](https://github.com/DenisSergeevitch/whales2human/pull/404) found no
  loud unmarked wearer codas in the S04 audio in the 2 s after another coda,
  which supports treating these wearer starts as reasonably complete.

## Competing explanation

The residual is **consistent with** the wearer holding back after another
whale's coda. It does not identify that mechanism. The non-wearer whales
could equally time their codas to end when the wearer is about to stay
quiet, beyond what the elapsed-time clock captures. A third whale could
also drive both. Timing alone cannot separate these. The progress bar does
not move: this is a timing association on reused recordings, and its
parent (#465) is not yet merged.

## Sensitivity (frozen in the plan, no gate)

| Variant | HR | Note |
| --- | ---: | --- |
| Cue window (0.25, 2] s | 0.600 | O 26, E_own 37.79, gain +0.0129 |
| Without w (own recent calling) | 0.646 | gain +0.0078 vs base (a) |
| Without sw140b (refitted) | 0.517 | 138 starts, O 10, E_own 18.05 |
| Earlier duplicate rule (wearer vs wearer only) | 0.663 | 0 flags, 259 cases, 249 starts, O 32 |

## Accounting

There are 27 worksheets with 758 rows. 8 sheets (all sw140b: 7, 8, 28, 30, 31,
33, 36, 38; 243 rows) carry no role labels. They supply no case and no
covariate, and their rows count only for the duplicate flags. The 19 sheets
with roles contain 274 wearer rows, and every row is accounted for:

| Reason | Wearer rows |
| --- | ---: |
| Unknown end | 0 |
| Duplicate flag | 1 |
| Own overlap (next coda starts before this one ends) | 1 |
| Origin blocked | 0 |
| No follow-up (last row of its cluster) | 14 |
| **Retained** | **258** |

With the 243 rows of unlabelled sheets, the total is 517 candidates, and the scorer
checks this reconciliation. The **cross-view duplicate rule** compares a wearer coda
with a coda of any role on the other tag of the same day: equal click count,
every gap within 2 ms. It flags 2 rows, sw140a_Coda_16 line 21 (a wearer
coda) and sw140b_Coda_27 line 58 (a non-wearer coda). The rule **removed
1 case and censored 1 other case** at the flagged row's first click. The
wearer-only rule of our earlier May run flags nothing. All 241 non-wearer
rows passed the shared-click and echo screens, and no row had a click-count
mismatch.

## Independent check

A separate agent wrote
[may_own_cycle_check.py](../../experiments/may_own_cycle_check.py) from
the frozen plan alone, without reading the scorer. It has its own reader,
its own screens and interval builder, and its own Cox fit, using exact integer time
units. It implements the same model, objective, penalty (λ = 1, not
scaled) and covariates. The two case tables agree on all 258 intervals
(sheet, line, origin, follow-up, event). Every count, coefficient, gain,
per-date fit, profile bound, power and sensitivity agrees to all 8 printed
decimals.

The rotation null had one reading difference. The plan says draws go "then
sheet (sorted)". The scorer draws for the 19 sheets with roles, and the
checker by default draws for all 27 sheets. The unlabelled sheets have no
non-wearer rows, so this only changes which random offsets each cluster
receives. Under the scorer's order the checker gives E_rot 60.87174349 and
p 0.002 / 1.000, identical to the scorer. Under its own default it gives
E_rot 60.99, O/E_rot 0.508 and the same p values. Both are draws of the
same null, and no gate depends on the difference. The checker read the
sensitivity window "(0.25, 2] s" as a lag, so the last click falls in
[t − 2, t − 0.25). The scorer uses (t − 2, t − 0.25]. No end falls on either
edge, so both give the same numbers.

## Reproduce

See [experiments/README.md](../../experiments/README.md#may-own-cycle-shortage).
Every number on this page is printed by
`python -I experiments/may_own_cycle.py "$D"`, which takes a few minutes. The
exceptions are the checker's own-order rotation values (E_rot 60.99, O/E_rot 0.508),
which `experiments/may_own_cycle_check.py` prints.

## Next decisive test

Find a third collection with wearer starts and separated other voices, ideally one
not dominated by a single tag, and score the same model unchanged. Then
ask which whale moves: whether the residual is the wearer holding back or the
other whales timing their endings. That needs the other voices' own
cycles measured on their own tags.
