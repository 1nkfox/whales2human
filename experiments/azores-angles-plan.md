# Does an incoming coda predict a longer break between deep dives?

2026-12-20 · exploratory · @vezmenov · [T01](../theories/current/dive-intention.md).
Oliveira et al. (2016), [DOI](https://doi.org/10.1121/1.4949478),
[SDU copy](https://findresearcher.sdu.dk/ws/portalfiles/portal/135435999/Sperm_whale_codas_may_encode_individuality_as_well_as_clan_identity.pdf#page=6),
SHA-256 `0c24f8835adbbc5a5c73762085f49cc46cf619824b666e0412337443b8b694e4`.
Five Azores tags on four dates in 2010. Independent of the Dominica
departure data (#2 and #362) and the 2020 Azores turn test (#117).
Keep both August 10 tags on one date. No assumption that the same
animal cannot recur. Use the images locally. No redistribution.

## What is already known

I read the paper and inspected the full embedded figures. Recurring
dives, many calls near shallow periods and some extended interruptions
are visible. No case extraction or forecast scoring yet. Figure 1 has
arrival angles and labels for wearer B and neighboring A codas, based
on the authors' acoustic attribution. A can pool different animals.
The labels may use later usual clicks as reference. Figure 2 has B's
depth and its own codas. The time axes both say hours but the full
widths, Table I and roughly corresponding orange marks suggest a
factor of **five**. This could invalidate a literal join.

## First try to disprove the clock

Match orange wearer marks across figures. Use horizontal clusters,
independent of black incoming marks and dive outcomes. Compare the
literal units, factor five and ±30 min offsets at five. Fix zero at
the left frame of each panel, use the tick spacing. Count a hit
within 10 min. Take at most one hit per cluster in each figure,
in order. Require at least 70% of Figure 1 clusters matched overall
and at least half per included tag, and a pooled lead of at least
20 percentage points over every alternative. Check all five panels.
If this fails, document the clock limitation. Never tune alignment
to the behavior score.

## One decision per return from depth

Use Figure 2's plotted 500 m line. After at least ten minutes of
deep activity, take the last deep column as the ascent reference
and wait 15 min. Require the recipient has remained above 500 m
and is not visibly descending through 300 m at issue (exclude
depths ≥300 m then). Require a visible trace to the horizon within
the joint recording. Exclude an ongoing terminal diagonal with
no further activity if it is unclear whether the tag is attached.
Use the shorter of the Table I duration and plotted clock support.
Record edge losses. Freeze exact pixel rules separately before scoring.

Predict **no return to 500 m** by 30 min after the reference
(15 min ahead). Use the nearest plot columns at boundaries.
A cue is a visible black nonwearer cross in Figure 1 in the 30 min
ending 6 min before issue. Include only center times in that window.
No mark means no visible mark. No claim of silence. The buffer
allows plotting error, not proof of receipt or precise timing.

- Motion forecast .20, decrease to .10 if B is already at least
  100 m deep at issue. Add .15 if the preceding deep phase lasted
  at least 40 min. Shared adds .15 if there is an orange wearer
  coda in the same window. The proposed forecast adds .20 to
  Shared for the incoming cue. Social contact might delay a return.
  Own calling, dive phase, time spent deep or shared conditions
  could explain this without a cross-whale effect.
- Score mean squared probability error equally across dates. No
  fitting. Require a .01 improvement over both baselines, positive
  savings over Shared on at least three dates and when omitting
  any one, and at least three dates with both cue states. Failure
  on error retires this update. Thin coverage limits conclusions
  regardless of sign. Report unadjusted counts and individual misses.
- Compare to adding the increment every time and rotating cue flags
  within each tag in decision order. Check ±5 min cue shifts, removal
  of cases already ≥100 m, a 25 and 35 min horizon from reference,
  and an independent reading of clock and outcome counts. Preserve
  failed checks. Shared recordings, glyph overlap and animal identity
  limit interpretation. These figures cannot separate rapid replies.

## Pixel lock before extraction

Both embedded images are 1,403 pixels wide. Use the approximate
frame and tick coordinates below, zero-based, in table order.
Horizontal units on Figure 1 use the printed numbers.

| Tag | Fig 1 x0 | y bounds | px/unit | Fig 2 y at zero | last x |
| --- | ---: | --- | ---: | ---: | ---: |
| 211b | 88 | 33–193 | 222 | 12 | 791 |
| 222a | 797 | 33–198 | 483 | 99 | 474 |
| 222b | 88 | 262–422 | 200 | 186 | 790 |
| 226a | 797 | 262–426 | 168 | 273 | 1055 |
| 228a | 88 | 490–650 | 150 | 360 | 1265 |

Use x0 = 104 and 52.8 px/h in Fig 2. Depth increases 500 m
per 31 pixels. Use color centers with red minus blue >100 and
red minus green >45 for orange. Require three pixels per column
and combine runs separated by ≤2 empty columns. Include orange
at the edges. For incoming crosses require a dark pixel with
every RGB component below 130 in a column, ≥6 px from frame
lines, excluding the center tick at left. Combine runs separated
by ≤2 empty columns. Take midpoint of occupied width in each
case. Overprinted marks can merge. Audit visually after extraction.

Use the median y of ink (any channel <190) in each profile column,
y from zero minus two through zero plus 74, inside horizontal
limits by six pixels. Exclude terminal diagonal on 226a after
x=1005. No interpolation. Group consecutive deep columns. Require
at least ten columns and an observed crossing at each end. Use
13 columns after the last deep column for issue and 26, 22 or 31
after for horizons. Require visible depth through the horizon.
Count the most recent prior mark by midpoint in the closed window.
Compare 999 independent within-tag rotations with zero allowed,
seed 365. Show all the clock, exclusion and case counts.

## Clock test before behavioral extraction

Literal 8/39, factor five 36/39 with 8/8, 6/6, 10/12, 5/5,
7/8 by tag. Moving the fivefold conversion by half an hour in
either direction gives 3/39. Keep all five tags. The largest
absolute paired residual of 9.52 min exceeds the six-minute buffer.
Add a 10 min buffer with unchanged left boundary as a sensitivity
check. No manual time shifts. Use 600 px width per angle panel
(consistent to four pixels), 6 px interior clearance, issue time
at the sampled column. Where clock support runs out before depth,
keep only forecasts with full coverage through the outcome.
