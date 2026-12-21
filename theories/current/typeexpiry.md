# Widespread types returned 16 points more often in five qualifying clan-years, one short

T-782 · [#782](https://github.com/DenisSergeevitch/whales2human/pull/782) · @weals-theater with OpenAI Codex · 21 December 2026

[Plan 25c62ac](https://github.com/weals-theater/whales2human/commit/25c62acdd5288942da36ad5d7833184a44c8e480) · [Replay](../../experiments/README.md#repeat-registration-in-other-areas) · [Independent code](../../experiments/typeexpiry_check.py)

## One clan-year short

A coda type recorded in several areas appeared more often in
another sample than one recorded in just one area. But the
[planned comparison](../../experiments/typeexpiry-plan.md)
requires six clan-years and only five qualify. Four are from
the same clan. **The result stays open.**

## What we already knew

This question was chosen after a [50-question screen](https://github.com/weals-theater/whales2human/commit/fe888dd707a4eeca0e4e3319fcd95381affeb6ca).
The target is another catalogue entry in the next observed year
of the same clan, even when separated by years. [#680](https://github.com/DenisSergeevitch/whales2human/pull/680)
and [#690](https://github.com/DenisSergeevitch/whales2human/pull/690)
used the same archive for comparisons of call openings. Neither
the screen nor the new comparison has independent recordings.

From 24,237 [Hersh et al. S02 v2](../../SOURCES.md#s02-pacific-codas)
records we removed 36 without usable dates, 682 with missing clan
and 112 with insufficient click counts or initial intervals. The
remaining 23,407 include 614 untyped calls counted toward effort.
Of 1,835 combinations of clan, year and known type,
842 had fewer than three calls and another 85 lacked follow-up.
The original 908 candidates were stratified within clan and year
by count (3–5, 6–10, 11–20 or 21+). Types recorded in multiple
locations and those recorded in one were both present in only
23 of 182 strata, covering 185 candidates.

For each stratum we compared the fractions detected in the
next sample. The equal-stratum difference was +20.47 percentage
points. Just 2 of 9,999 permutations of range status within strata
did as well. A cap of 20 next-year calls gave +20.22 points.
Stratifying instead by exact starting frequency left 21 strata
with 82 candidates, giving +22.54 points in the full sample and
+8.19 after the cap. All four results preceded the new test.
These exploratory shuffles treat types as exchangeable within a
stratum and ignore use of the same types across years.

## Can survey coverage explain it?

Match every multi-area type with every single-area type in the
same original stratum. Of 349 pairs, 275 have counts within a
factor of 1.5, then 211 have numbers of observed dates within one.
Remove both types' starting locations from the follow-up pool.
Require at least 20 remaining calls. This leaves 112 pairs in five
clan-years across four starting years and two clans.

For a type with h hits among N eligible calls, the chance of at
least one hit in 20 calls sampled without replacement equals
1 − choose(N−h,20)/choose(N,20). We give pairs equal weight
within each clan-year, then average the five clan-years equally.
A type may occur in several pairs. Pair counts do not measure the
number of independent observations.

| Clan | Start | Next | Pairs | Pool | Multiple areas | Single area | Difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FP | 1992 | 1993 | 6 | 516 | .609391 | .341016 | +.268376 |
| SH | 1992 | 1993 | 26 | 541 | .150157 | .024172 | +.125985 |
| SH | 1993 | 2000 | 13 | 1,085 | .310160 | .134318 | +.175842 |
| SH | 2000 | 2001 | 61 | 37 | .345324 | .262021 | +.083303 |
| SH | 2013 | 2014 | 6 | 517 | .155697 | .006447 | +.149249 |
| Equal clan-years | | | 112 | | .314146 | .153595 | +.160551 |

The geographic filter changes membership of the comparison.
**For all 112 retained pairs, the follow-up pool already contains
no calls from either starting set of locations.** Reinstating all
locations on these pairs gives exactly the same contrast. We have
no matched before-and-after location comparison among them.

In SH in 2000, type 42 was recorded ten times across three dates
and type 52 seven times across three. In the next sample their
detection probabilities are zero and .912484 respectively, a large
miss. Types 310 and 610 on two dates each give the opposite result,
.963964 against zero. Sixty-one pairs share that same 37-call pool.

## Remaining uncertainty

Matching exact call counts gives +7.84 points (40 pairs in four
clan-years), and exact numbers of dates gives +9.62 points
(32 in three). Both checks retain only SH. Omitting FP gives
+13.36 points and omitting SH gives +26.84. Leaving out starting
years 1992, 1993, 2000 and 2013 in turn gives +13.61, +15.67,
+17.99 and +16.34 points. A 10,000-draw bootstrap of starting
years gives a 95% interval of +10.64 to +19.03 points. With just
four years and shared follow-ups it understates broader uncertainty.

A separate implementation reconstructs all 112 pairs and uses
successive conditional probabilities of no detection. It confirms
all three matched contrasts. More surveyed clans and years with
independently measured effort are needed. Survey selection, unequal
opportunities to record a type and repertoire-based clan assignment
may account for the pattern. These data establish neither individual
persistence nor an animal's response to another call.
