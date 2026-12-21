# Does a familiar fourth click predict quieter movement?

**The fourth click helped distinguish two Caribbean dialects. Using
that clue to predict less movement by another whale made forecasts
worse on both sets of EC1 dates.** The forecast improved on one EC2
date, but simply repeating the last two seconds of movement did better.

T-1026 · @Waland2 with OpenAI Codex · exploratory ·
[PR #1026](https://github.com/DenisSergeevitch/whales2human/pull/1026) ·
[First plan](https://github.com/Waland2/whales2human/blob/224ddb0dc88a50f92eff40d76635a00e35677d97/experiments/clan-pause-plan.md) ·
[Decisions](../../experiments/clan-pause-plan.md) ·
[Replay and all misses](../../experiments/README.md#t-1026-clan-dialect-and-movement)

## What changed at click four?

Sperm whales make short click sequences called codas. Two vocal clans
off Dominica use different rhythms, including a pattern of two longer
gaps followed by shorter gaps in EC1
([Gero et al.](../../SOURCES.md#s24g-identity-cues),
[Vachon et al.](../../SOURCES.md#s28v-caribbean-repertoires)).
An opening can fit both repertoires until the next click arrives.

I compared the first two gaps, then the first three, with 4,873 of
4,930 historical codas from 2005–12 in
[Sharma et al.](../../SOURCES.md#s01-dominica-dialogues).
The other 57 lacked three usable gaps. Give each social unit equal
weight within its clan and each date equal weight within its unit.
The local score is the share of similarity going to that clan.
Call the change in score **x**.

Holding out each unit and all its dates, the fourth click reduced
mean squared distance from a local score of one for **all 11 units**.
The average fell from .22571 to .09282 in EC1 (nine units, 78 dates)
and .08593 to .04286 in EC2 (two units, five dates). Clan labels
themselves reflect repertoires. This checks the cue against the
catalogue. It cannot show how a whale recognizes a caller.

## What happened to the tag wearer?

At the fourth click attributed to a nonwearer A on B's tag, predict
how much B's acceleration vector will change **two to four seconds
later**. Measure the root mean square of successive changes per
sample, multiply by sample rate and take the natural log, adapting
[T-37](../current/entry-motion.md) with the
[three tag axes](../../SOURCES.md#s18-tag-fields). Rotation, vibration and tag
movement can all contribute. This does not measure attention.

Shared activity could explain both whales' behavior. The history
forecast H uses B's earlier movement, depth and pitch, both roles'
recent calling, all three gap lengths, total span and the local
score at click three. Subtract `ln(1.25) × x` from H. For example,
a score rising from .3 to .8 predicts about 11% less movement.
Repeat uses B's last two seconds unchanged.

| Reused dates | Windows better / scored | Dates better / scored | Repeat | H | H with cue | Change in error vs H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EC1 development | 327/664 | 2/7 | .41194 | .43009 | .44201 | +2.77% |
| EC1 later | 87/162 | 3/5 | .43662 | .34574 | .35633 | +3.06% |
| EC2 | 27/43 | 1/1 | .50104 | .54113 | .51607 | −4.63% |

Lower mean squared log error is better. Average within date, then
give dates equal weight. Leave out each development date for fitting
and scaling. Fit on all seven for the other two sets after the
[freeze](https://github.com/Waland2/whales2human/commit/92d216ddf58e5a4a654520b8dd0e08016528903c).
The six [spent dates](../../experiments/README.md#which-recordings-count)
were a fixed replay. One lacked usable roles. Neither replay informed
the rule. A nonpositive saving in either EC1 set with ≥40 windows
on ≥4 dates retires it. Both failed, even though most later windows
improved. Some misses were much larger than the gains.

| Date · tag | Windows | Lowered forecast | Improved | H | With cue |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 · 106a | 10 | 8 | 4 | .35663 | .37615 |
| 2014-04-24 · 114b | 14 | 14 | 6 | .60604 | .62844 |
| 2014-04-29 · 119b | 27 | 19 | 10 | .38276 | .37441 |
| 2015-03-02 · 061b | 328 | 242 | 181 | .43896 | .43152 |
| 2015-03-19 · 078a | 52 | 46 | 24 | .31726 | .33075 |
| 2015-03-26 · 085a | 87 | 73 | 53 | .32943 | .32958 |
| 2015-03-31 · 090b | 146 | 135 | 49 | .57952 | .62320 |
| 2015-04-01 · 091b | 48 | 47 | 27 | .38770 | .38127 |
| 2015-04-07 · 097a | 15 | 15 | 9 | .18321 | .18287 |
| 2015-04-10 · 100b | 60 | 59 | 26 | .34370 | .36964 |
| 2016-04-24 · 115b | 23 | 22 | 19 | .28114 | .28076 |
| 2016-05-12 · 133b | 0 | — | — | — | — |
| 2016-05-13 · 134a | 16 | 15 | 6 | .53296 | .56713 |
| 2016-04-12 · 103a, EC2 | 43 | 42 | 27 | .54113 | .51607 |

Two calls in the same section on 10 April illustrate the problem.
At [S19A](../../SOURCES.md#s19a-retagged-deployment) row 3048,
the local score rose .521 → .990. The update predicted .90 times
the history estimate, but the measured activity was **3.33 times**
that estimate. At row 3072 the score rose .446 → .898. A similar
adjustment helped because activity was only .45 times the estimate.
Row numbers count the header as one.

## Did the particular call matter?

On the EC2 day, **42/43 updates lowered the forecast**. The first
one (row 3094) lowered it by 15%. Keeping just that adjustment all
day, with a fresh H each time, gave .49952 versus .51607 using each
call's own adjustment. The current cue won on 19 of 42 subsequent
windows. On row 3119 it moved the forecast down 4% when measured
activity was over four times the history estimate.

This first-call check was added after seeing EC2. It also beat the
current adjustment on both EC1 sets (.43442 and .34908), though H
alone beat both. Applying the same cue directly to Repeat instead
gave .40289, .44188 and .49202. That helped early and on EC2 but
hurt on the later EC1 dates.

The failure on EC1 cannot be fixed by just shrinking the adjustment.
For any strength k ≥ 0, the saving from H − kx is
`2k mean[x(H − observed)] − k² mean[x²]` using the same date
weights. The first mean was **−.01105 and −.01898**. Every positive
k raises error for these fixed H forecasts. On EC2 even choosing k
in hindsight gave .50017 at best, barely below Repeat.

| Check · positive savings favor the cue | Early EC1 | Later EC1 | EC2 |
| --- | ---: | ---: | ---: |
| H error minus updated error | −.01192 | −.01059 | +.02506 |
| Drop one date, fixed predictions | −.01530 to −.00662 | −.01485 to −.00469 | — |
| Omit largest training day, 061b, and refit | −.01238 | −.01079 | +.02544 |
| Hold out wearer names together | −.01938 | −.01063 | +.02506 |
| Activity in last 2 s ≥ previous 2 s (396, 99, 19) | −.02099 | −.01223 | +.03799 |
| Actual saving minus exact mean over section shifts | −.00088 | −.00079 | +.00600 |
| Random shifts matching or beating actual, of 999 | 650 | 688 | 160 |
| Replace K and P with another pair, as good or better out of 54 | 54 | 54 | 2 |
| Same comparison matching RMS adjustment size | 50 | 48 | 8 |

Cyclic shifts move x within recording section while keeping history
and outcomes fixed. They preserve the sequence around the cycle but
can break relationships with H. Removing each section on 103a left
+.01216 to +.03153. Eight sections cannot give uncertainty between
EC2 dates. Resampling whole date scores 10,000 times gave central
95% ranges of −.02516 to +.00051 and −.02561 to +.00280 on EC1.
Both include zero. Wearers repeat and fits share training dates. This
rejects the forecast under its rule, without establishing a general
harmful effect.

## Who was recorded?

Use [Assayag et al.](../../SOURCES.md#s19a-retagged-deployment)
local roles and starts, one tag per date. B is the wearer. A pools
other roles. These labels are independent of our movement score but
remain retrospective. We assume the same file origin for
[Jacobs et al.](../../SOURCES.md#s06-depth-and-posture) tag
measurements and marked arrivals. Use 10 Hz except 12.5 Hz on 134a.
Omitting it still gave −.00469 later. End 30 seconds before known
release flags. Other dates lack that protection. The sampling grid,
processing and travel time limit timing precision.

Following [T-366](local-turn.md), treat the clan as known recording
context. The catalogue links 2,311/2,423 and 580/589 rows to EC1,
and 134/134 on 103a to EC2. Among linked rows no other clan appears.
The remaining rows inherit the day's context. This cannot assign an
individual's clan. The EC2 day and its recording conditions are
inseparable.

| In order | Early EC1 | Later EC1 | EC2 |
| --- | ---: | ---: | ---: |
| Sections / rows / reconstructed clicks | 101 / 2,423 / 13,854 | 42 / 589 / 3,292 | 14 / 134 / 659 |
| Invalid fields or disputed credit | 57 | 169 | 0 |
| Wearer anchors | 801 | 137 | 47 |
| Short opening or gap under 15 ms | 53 | 2 | 8 |
| Competing start / blocked history | 354 / 20 | 50 / 8 | 11 / 0 |
| Competing click / possible earlier copy | 61 / 2 | 14 / 0 | 2 / 0 |
| B mark in last half second | 160 | 22 | 12 |
| Within four seconds of a kept cue / sensor coverage | 231 / 20 | 25 / 0 | 11 / 0 |
| Scored sections / windows | 70 / 664 | 25 / 162 | 8 / 43 |

All 157 rows on 133b lack focal flags. No substitute tag. Require
complete positive intervals, agreement of role and focal flag, and
block conflicting wearer credits on simultaneous tags in either
table, including in histories. Check equal counts ≥4 with all gaps
within 2 ms. Screen for competing clicks within 2 ms by click four
and earlier matching openings within a second. Missing marks do not
establish silence. A return call is never required.

All 826 EC1 cues matched a nonwearer opening in S01. The
[T-297](../current/pair-range.md) two-tag check found a complementary
wearer label for 46 early cues. The update lost on each date (5 on
119b, 2 on 078a, 39 on 090b), saving −.02962 on average. On 14 later
links, all on 091b, it saved .00089. EC2 had no second view. Matching
two annotations of one call cannot verify the caller or the direct
path. We cannot infer that B heard A.

Codex chose the question and wrote both calculations. A separate
[reconstruction](../../experiments/clan_pause_check.py) using decimal
timestamps, scalar vector distances and augmented least squares
recovered all 869 windows, local scores and forecasts within 10⁻¹².
This checks the arithmetic on reused observations. A decisive new
test needs multiple dates per clan, prior group assignments,
independently localized callers and both directions of change within
a bout at comparable movement. Compare each call with the first
adjustment of the bout and with simply repeating movement.
