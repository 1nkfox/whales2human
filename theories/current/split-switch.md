# T02 · Does a split opening precede a switch by the tag wearer?

**The test was inconclusive.** Would a whale that had clicked evenly switch to
two long gaps followed by two short ones after another voice used that rhythm?
Neither of the two qualifying split cues preceded a switch. There were none
in five comparisons either. One apparent switch in the excluded calls began
**569 ms before the fifth click arrived**.

In a broader sample, the tagged whale used the split rhythm after 7 of 24
split openings and 10 of 81 other openings. Five of those seven matches
repeated the tagged whale's own last rhythm. Adding the cue to a forecast
based on recent calls and tempo **worsened predictions on both dates where
the two kinds of cue could be compared**. Both tests
reuse the dialogues annotated by Sharma et al., Project CETI and the Dominica
Sperm Whale Project ([S01](../../SOURCES.md#s01-dominica-dialogues)).

Owner @storozhukkk · [PR #16](https://github.com/DenisSergeevitch/whales2human/pull/16) ·
[T02 parent](shared-rhythm.md) · [W03](../../discoveries/paired-starts.md).
OpenAI Codex chose the question, froze the analysis, implemented and scored it,
and independently checked the cases and predictions.

## Prediction before the return

The previous wearer opening was regular by W03's definition. At the arrival of
the fifth click of the first qualifying incoming opening, predict a subsequent
split opening in the wearer's next annotated coda. The split definition uses
two long (200–320 ms) followed by two short (100–200 ms) gaps, with the former
pair at least 1.4 times as long as the latter. Additional clicks are allowed,
so the cue is available at click five. Compare other valid five-click openings.
Require more than 250 ms and no more than 8 s to the observed return start.

The tagged animal's previous rhythm, local repertoire, rhythm of the caller,
and shared activity could account for a subsequent similarity. The history
forecast uses recent wearer and non-focal annotation counts and split fractions,
the wearer's last span, elapsed time, and the incoming span. The second forecast
adds the split indicator. Each is fit using only other recording dates. The
[plan](../../experiments/split-switch-plan.md) was committed as `89bb342` before
outcomes, followed by scorer `06b7efa`. No cutoff was selected on the scores.
We measure the squared error of each predicted probability (Brier loss,
lower is better), average within each date, then give each date equal weight.
The planned minimum improvement was 0.01.

This study asks a different question from [#8](https://github.com/DenisSergeevitch/whales2human/pull/8)
(first-gap adjustment), [#9](https://github.com/DenisSergeevitch/whales2human/pull/9)
(opening tempo) and [#12](https://github.com/DenisSergeevitch/whales2human/pull/12)
(duration and time reversal). The source recordings overlap those studies.
[#17](https://github.com/DenisSergeevitch/whales2human/pull/17) examines
near-simultaneous starts on the six later dates. Here the receiver must start
after the fifth click, and we exclude all six of those dates.

## Coverage and selection

Of 3,030 codas on the seven development dates across all tags, 104 rows were
flagged by conservative timing and cross-tag attribution checks. One fixed tag
per date provided 2,454 codas (13,895 clicks) including 865 wearer starts
and 1,589 non-focal codas. We treat role 1 as the tagged animal following
the local convention in [W02](../../discoveries/dive.md). Other roles may
group different animals. We did not independently reassign the acoustics.
Timing and gap checks help flag disputed calls.
Arrival at the tag approximates receipt by
its wearer, with the 250 ms lead serving as a timing guard on annotation and
propagation uncertainty. We cannot verify a direct sound path, hearing,
or full annotation coverage. The six spent dates were excluded entirely.

| Disposition of each wearer start | Regular prior (planned) | Any valid prior (sensitivity) |
| --- | ---: | ---: |
| Last in REC, no next start in that file | 72 | 72 |
| Prior opening ineligible or invalid | 753 | 19 |
| No qualifying incoming annotation | 23 | 499 |
| Ambiguous prior, cue or target | 0 | 3 |
| Target already started by fifth arrival | 8 | 119 |
| Target starts within 250 ms of fifth arrival | 2 | 19 |
| Return after 8 s | 0 | 28 |
| Target lacks five positive clicks | 0 | 1 |
| Scored | 7 | 105 |
| Total wearer starts | **865** | **865** |

Each interval between consecutive annotated wearer starts supplies at most one
opportunity. The no-cue and no-follow-up rows are abstentions. Missing markings
cannot measure silence. We condition on a positive observed return, with valid
first-five timing, and therefore do not predict the probability of any return.
The attribution checks use complete annotations, including later clicks.
Only the forecast features are limited to what was recorded by click five.
In the tables a dash means no eligible returns in that group.

## Primary result

| Date | Split next after split cue | Split next after other cue |
| --- | ---: | ---: |
| 2014-04-29 | 0/2 | — |
| 2015-03-26 | — | 0/4 |
| 2015-03-31 | — | 0/1 |
| Total on 3 dates, 4 REC | **0/2** | **0/5** |

The equal-date Brier losses are both zero because all observed outcomes are
non-split and all training outcomes are zero. Whole-date sign flips are tied
(8/8). No recording had both cue classes for the planned rotation. Both split
cues came from the same recording. The wearer started more than two seconds
after the fifth arrival and kept a regular rhythm in each case.

| Prior wearer / cue / next wearer (CSV row) | Lag from fifth arrival | Prior / next form |
| --- | ---: | --- |
| 3442 / 3443 / 3444 | 2.049 s | regular / regular |
| 3444 / 3445 / 3447 | 2.558 s | regular / regular |

Those two counterexamples disprove an obligatory switch for those recorded
returns only. The two examples share row 3444. In the second, another
incoming call (3446) had already begun before the wearer returned. The
forecast always uses the first qualifying cue. Raising the margin to one
second removed one comparison and left both misses. All six alternative
same-date tag substitutions had zero split outcomes. The sample falls well
below the planned support of 30 per class and
four dates with both classes.

## Broader sensitivity

The first score motivated the single broader rule in
[`8e58cdb`](https://github.com/storozhukkk/whales2human/commit/8e58cdb)
([sensitivity plan](../../experiments/split-switch-sensitivity.md)). Include any
valid previous wearer opening and add its regular and split indicators to both
models. This admits repetition as well as switching. All other primary settings
were retained. Score once, then check the non-split prior subgroup, one-second
margin, and same-date tag substitutions.

| Date | After split cue | After other cue | Baseline Brier | + cue Brier |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | — | 0/6 | .07243 | .06994 |
| 2014-04-24 | — | 0/4 | .00000 | .00000 |
| 2014-04-29 | 0/2 | 0/1 | .00001 | .00063 |
| 2015-03-02 | 7/22 | 6/33 | .14196 | .14772 |
| 2015-03-19 | — | 3/13 | .06649 | .06781 |
| 2015-03-26 | — | 0/20 | .00647 | .00483 |
| 2015-03-31 | — | 1/4 | .26332 | .25162 |
| Total on 7 dates, 29 REC / equal-date losses | **7/24** | **10/81** | **.07866787** | **.07750676** |

Five of seven exposed successes were repetitions of a previously split wearer
opening (5/6 after a split incoming cue versus 7/11 after other cues). With a
non-split prior the raw comparison is 2/18 versus 3/70. In both apparent
switches after a split cue, rows 581/583/586 and 613/615/616, the first pair
of preceding wearer gaps already lasted much longer than the second pair
(about 2.19 and 2.79 times as long). Those openings met neither the regular
nor the split rule. All seven exposed successes are from March 2.
One counterexample on that day, 994/996/997, increased predicted split risk
from about .33 to .49, but the next opening did not meet the split rule. The
forecast with sound performed worse overall on that date.

The simple previous-form persistence forecast gives Brier .10060. Both fitted
models improve on it, but adding the cue gives only **+.00116111** equal-date
gain despite positive cue slopes in all seven held-date fits. The losses grew
by .00062 on April 29 and .00575 on March 2. Every positive date gain came
from a date with zero split cues. The extra predictor can change the other
fitted coefficients and the intercept even for those forecasts.
The sign-flip tail is 42/128. This is descriptive because the training sets
overlap and there are only seven dates. March 31 contributes the largest
gain (.01170). Omitting its loss gives −.00059587. Refitting after dropping
March 2, March 26 or March 31 individually also reverses the gain.
There are just two dates with both cue classes, and the 19 mixed-block
rotation cases all belong to March 2,
so the prespecified rotation check is unavailable.

| Sensitivity | Scored returns | Split cue vs other | History Brier | + cue Brier | Gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| Non-split prior only | 88 | 2/18 vs 3/70 | .04363 | .04182 | +.00182 |
| More than 1 s margin | 80 | 4/16 vs 8/64 | .07709 | .07982 | −.00272 |

With non-split priors, the sign-flip tail is 26/128. The 16 movable cases are
again a single date. Same-date tag substitutions of the broader sample gave
gains from +.00027 to +.00531, all below .01. These are sensitivity checks on
the same archive. None is independent replication.

## Could shifting the cue produce just as many matches?

After seeing the broader result, we recorded a [descriptive check](../../experiments/split-switch-sensitivity.md#post-hoc-check-of-the-seven-matches)
in [`66a8ed0`](https://github.com/storozhukkk/whales2human/commit/66a8ed0).
We retained the planned groups with both cue types, defined by recording,
annotated caller role and 200 ms opening-span interval. Within each group,
we shifted the sequence of split indicators cyclically against the same
wearer returns. We counted raw matches without fitting a model. The planned
multi-date model check remains unavailable.

Only **one of the seven matches** fell in these groups. The other six had
no alternative cue type in their group. Three groups of 3, 5 and 2 returns
had no split returns at all. Only the fourth group could change the count.
In `sw061b003`, role 2, 800 to under 1,000 ms, six of nine cues were split
and two wearer returns were split. The sole match (1172/1173/1174) repeated
the prior form. The other split return (523/524/526) followed a different cue.

The nine possible alignments gave zero matches once, one match four times
and two matches four times. **Eight of nine tied or beat the observed one**,
equivalently 240 of 270 combinations across the four groups. The expected
count is 6 × 2 / 9 = 1.33. We independently verified the distribution by
shifting the returns and combining the four frequency tables. These shifts
are dependent comparisons on one date. The informative group spans 2,550 s,
so even matching recording, role and tempo may mix different activities.
Neither apparent switch after a split cue was testable by this control.

## Had the return already started?

We [planned this audit](../../experiments/split-switch-sensitivity.md#timing-audit-of-excluded-starts)
in [`3064087`](https://github.com/storozhukkk/whales2human/commit/3064087)
after seeing the scores. We checked the same [S01](../../SOURCES.md#s01-dominica-dialogues)
sequences just before the timing exclusions. Each cell counts split openings
among valid wearer returns. Only the last row enters either forecast.

| Wearer start relative to click five | Regular prior, split cue | Regular prior, other cue | Any prior, split cue | Any prior, other cue |
| --- | ---: | ---: | ---: | ---: |
| By click five | 1/3 | 0/5 | 23/30 | 11/88 |
| More than 0 through 250 ms later | — | 0/2 | 1/6 | 5/12 |
| More than 250 ms through 8 s later | 0/2 | 0/5 | 7/24 | 10/81 |

The only match after a regular opening was the **same March 26 example as
[W03](../../discoveries/paired-starts.md)**. After row 1783, the wearer
started row 1785 just 235.8 ms after row 1784 began. Click five of 1784
arrived 804.57 ms into that call. The return was already 568.77 ms underway
and had even started before click two. W03 flags the source assignment as
weaker here. Given correct roles and direct paths, the wearer could not have
waited for the complete pattern to start. Earlier cues, a shared schedule
or adjustments after starting remain possible.

In the broader sample, 20 of the 23 matches already underway repeated a
split prior. The 23 came from March 2, 19 and 26 (16, 4 and 3 respectively).
One additional target in each time band lacked a valid opening and is omitted
from the broader denominators above. The two samples overlap. Timing groups
can differ in tempo and activity, so these counts cannot measure an effect
of waiting longer. The [replay](../../experiments/README.md#split-switch)
lists the excluded matches and independently checks the timing counts.

## Reproduce and move the question forward

[Replay commands](../../experiments/README.md#split-switch) regenerate the
selection and both fitted forecasts from the checksum-pinned S01 table.
A separate Decimal timestamp search and augmented-matrix least-squares solver
matched all 7 and 105 cases and both sets of probabilities to eight printed
decimal places. It also found no equal-gap, same-tag duplicate rows within
2 ms across different REC labels. The source row locators above were checked
directly. The detailed scorer prints every eligible triple, lag, binary
outcome and both predictions. No source data are bundled.

There is little support for the planned effect in this archive. The small
improvement in the broader evaluation could reflect the prior repertoire or
shared activity, and physical motion was unavailable. An attempted download
of the S06 sensor file returned HTTP 403 and the documented API required
authentication (401). No sensor data were scored. The next decisive test is
to freeze the regular-to-split forecast on new independently assigned paired
tag recordings, with both cue classes occurring in multiple comparable
encounters, direct-path uncertainty, movement history, and independent coverage
of the wearer's positive and absent returns. Retain W03's timing constraint
and its original examples. No new discovery is proposed.
