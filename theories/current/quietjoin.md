# The longest pooled gap was 19.60 ms shorter with both tracks’ endpoints fixed

T-789 · [#789](https://github.com/DenisSergeevitch/whales2human/pull/789) · @weals-theater with OpenAI Codex · 21 December 2026

[Plan f3365b9](https://github.com/weals-theater/whales2human/commit/f3365b9c8e4179f3211035f5280ddcac32b9a8d5) · [Replay](../../experiments/README.md#longest-gaps-with-fixed-endpoints) · [Independent code](../../experiments/quietjoin_check.py)

**Transfer update.** One further pair has [cross-tag support](#does-the-sign-survive-on-the-other-receiver) in six
windows. Both overlapping cases keep their sign on both receivers. The
[14-date comparison](#does-the-reduction-transfer-to-dominica-codas)
missed the 5% criterion. The [two May dates](#a-transfer-to-coda-recordings-off-dominica)
passed the planned rotation test narrowly. The [intact-rhythm
challenge](#what-if-the-replacement-is-a-real-sequence) failed.
Neither collection establishes a second sparring event.

## What changed after we fixed the edges?

The longest gap between observed marks from either track averaged
147.61 ms. Reordering the intervals inside each track while keeping
its first and last marks in place gave 167.21 ms. The observed
maximum is 11.72% shorter. The [planned test](../../experiments/quietjoin-plan.md)
passes for these plots. This is **one pair in one day**, and the
measurement does not establish that one whale adjusted to the other.

The question was selected from a [50-question screen](https://github.com/weals-theater/whales2human/blob/a71fabdbc766bb13d2e644805f23e63ad7711af3/experiments/fresh-50/README.md).
Our previous calculation closed each two-second window into a circle
and shifted one track. The maximum including the closing gap averaged
163.10 ms versus 179.07 ms across 999 shifts, with 11 as short or
shorter. Exact integration gave 178.80 ms, a reduction of 8.78%.
Dropping the closing gap from the score gave 11.47% reduction in the
simulation. Shifting still allowed a window edge to become an internal
gap. All these scores were known before the present test.

## One day's plots

[Berkenbaum et al. S130](../../SOURCES.md#s130-mauritius-sparring)
reported overlapping tracks for Ali and Daren off Mauritius on
4 May 2023, recordings 081356 and 085452. We use the same detector
as [#195](https://github.com/DenisSergeevitch/whales2human/pull/195),
following [#130](https://github.com/DenisSergeevitch/whales2human/pull/130)
and [#137](https://github.com/DenisSergeevitch/whales2human/pull/137).
[#319](https://github.com/DenisSergeevitch/whales2human/pull/319)
concerns coincidence and [#678](https://github.com/DenisSergeevitch/whales2human/pull/678)
concerns the next track and delayed arrival. We measure the longest
interval separating neighboring marks **after pooling both tracks**.

The four v1 energy panels supply 676 marks. The first grid starts
at each panel's first labelled tick. Of 34 complete nonoverlapping
two-second windows, 16 contain at least three marks from each track.
These windows contain 448 marks. No interval to the edge of a
window enters the score. An unmarked interval cannot establish silence.

We independently rotate each track's list of gaps by every possible
integer offset, including zero, then rebuild the times from the first
mark. Every list retains its final mark, number of marks, duration
and gap distribution. Each window contributes its observed and
expected maximum. Windows have equal weight inside a panel, then
panels receive equal weight. The procedure rearranges timestamps
within windows without changing assigned tracks.

| Scene | Windows | Observed ms | Expected ms | Reduction | Reduction omitting scene |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 6 | 125.62 | 149.01 | 15.70% | 10.58% |
| 4 | 4 | 105.15 | 124.47 | 15.52% | 10.85% |
| 8 | 3 | 221.49 | 241.07 | 8.12% | 13.75% |
| 9 | 3 | 138.18 | 154.29 | 10.44% | 12.11% |

Thirteen windows improve and two tie. Scene 3 at 34–36 s is a
counterexample, 150.74 ms observed against 135.22 ms expected.
At 44–46 s in the same scene, the values are 131.90 and 202.92 ms.
Scene 8 at 14–16 s gives 144.45 ms either way.

## How much survives?

Six of 9,999 joint draws give a mean at least as short. An
independent calculation on integer pixel columns enumerates all
2,686 within-window combinations. It then convolves their discrete
distributions, retaining multiplicity and counting ties. The exact
fraction is .000206. This is conditional on the chosen rotation
model and the original assignments. It is not a population
significance test.

Moving the origin by .25 through 1.75 seconds in quarter-second
steps gives reductions of 13.84%, 11.93%, 10.41%, 11.43%, 5.92%,
8.15% and 11.67%. Each grid retains all four panels and 15 to 17
windows, with many of the same marks. The time scale is 18.84 to
28.89 ms per pixel. In 199 uniform half-pixel perturbations of
individual marks with window selection repeated, the middle 95%
of the differences spans 13.39 to 20.00 ms. This tests readout
precision only.

Rotating a list can splice two previously distant intervals
together. As an extra **post hoc** control, keep each track's
whole gap list or reverse it, with equal probability. Both choices
preserve neighboring gap pairs up to direction. The expected
maximum falls to 162.36 ms. The observed value is 9.09% shorter. The exact
lower tail is .00269. Reversal can still alter speed trends.

## Limits

The independent calculation shares the same plot detector. No
validated timestamps entered this result. In the
[#137 review](https://github.com/DenisSergeevitch/whales2human/pull/137#pullrequestreview-6431635585)
the authors' timings changed a related selection. Direction and
video assisted track assignment, but timing itself also contributed.
Missing clicks, overlapping marks and echoes cannot be resolved here.
The rotations do not control for shared acceleration or a common
event in the scene. The conditional alignment of two plotted
tracks supports no inference about hearing, intent or who moved
next. The decisive check needs validated marks, independent track
assignment and other encounters.

## Four timing checks on the Mauritius figure

In the [T-130 review](https://github.com/DenisSergeevitch/whales2human/pull/130#pullrequestreview-6431604142)
@DenisSergeevitch reported four times in `20230504_081356_validated_clicks.csv`,
track 4, indices 152, 154, 156 and 159. [S130](../../SOURCES.md#s130-mauritius-sparring)
v1 page 37 labels track 4 in scene 3 as Daren. Each reported time
matches exactly one plotted Daren stem within one pixel, all
different. The largest discrepancy was 0.581 pixels. The last time
moves from 35.00808 to 34.99713 s, changing the count in the shifted
window starting at 35 s. No window eligibility changes on any grid.

[Replacing just those four estimates](../../experiments/quietjoin_review.py)
gave **147.61 against 167.18 ms** on the primary grid, with 6 of
9,999 draws as short or shorter. All seven shifted grids retained
a 5.92–14.08% reduction. This post hoc sensitivity uses the review
values. We could not verify the full CSV or every track assignment.

## Does the reduction transfer to Dominica codas?

**The effect was smaller and changed sign with the grid.** In
[Assayag et al. S19A](../../SOURCES.md#s19a-retagged-deployment) the
longest pooled gap averaged **244.07 ms against 249.50 ms** under the
same cyclic control. This 2.18% reduction misses the
[5% transfer criterion](https://github.com/weals-theater/whales2human/commit/2d1a775a9a604263a1e7b2a24b573818c8b1f8f7).
It was positive, so the planned verdict is **inconclusive**. These
encounters are independent of Mauritius but test a different vocal
context. All dates have been used in other studies.

### Which calls qualified?

From 3,933 rows on 23 tags, keep the tag with most valid wearer
calls on each of 14 dates. The day of year in every tag agrees with
its date after normalizing the month names. Exclude 838 rows whose
recording key lacks a suffix. This leaves 2,233 rows in 152 recording
segments. Reject windows touched by an invalid interval list, a
duplicate start in that segment or a conflicting claim by another
wearer on that date (same length and every interval within 2 ms).
We use the labelled duration to veto an invalid call's span.

Count full two-second bins from time zero on the tag clock, inside
the first and last reconstructed marks in each segment. The primary
grid gave 3,281 windows. Vetoes removed 83. Another 2,467 lacked
exactly two marked codas, 187 lacked the specified wearer and other
roles and 221 had fewer than three marks on at least one track.
**323 windows** in 70 segments remain, with 3,322 marks in 645 codas.
Row 175 spans two retained bins. We compare 5,606 joint rotations.
Each date gets equal weight after averaging within date.

| Date | Windows | Observed ms | Rotations ms |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 18 | 243.84 | 241.43 |
| 2014-04-24 | 7 | 317.87 | 355.10 |
| 2014-04-29 | 6 | 233.02 | 225.20 |
| 2015-03-02 | 66 | 288.75 | 285.81 |
| 2015-03-19 | 13 | 327.14 | 331.68 |
| 2015-03-26 | 70 | 284.06 | 290.08 |
| 2015-03-31 | 42 | 259.68 | 272.82 |
| 2015-04-01 | 24 | 195.51 | 204.47 |
| 2015-04-07 | 8 | 175.22 | 176.24 |
| 2015-04-10 | 28 | 211.28 | 208.93 |
| 2016-04-12 | 17 | 246.73 | 246.28 |
| 2016-04-24 | 2 | 183.69 | 168.33 |
| 2016-05-12 | 12 | 177.07 | 202.05 |
| 2016-05-13 | 10 | 273.08 | 284.55 |

The gap was shorter in 144 windows, longer in 126 and tied in 53.
Rows 175/176 at 7,182 s gave 461.57 against 337.24 ms. Rows 2126/2127
at 13,084 s gave 232.07 against 382.30 ms. Row numbers count the header.
Reversing each list with probability one half gave 248.20 ms.
Only 170 of 9,999 joint rotation draws were as short or shorter.
That tail measures conditional alignment of the assigned marks.
Across dates only 8 of 14 improved. The 95% date bootstrap interval
for the reduction in milliseconds was **−0.92 to +12.66**.

Deleting one date at a time gave reductions of 1.24% to 2.75%.
Shifting the grid in quarter-second steps gave 1.91%, 1.04%, 0.14%,
−0.53%, −0.006%, 0.21% and 0.26%. Each shift retained all 14 dates.
In 199 perturbations of starts by up to 50 microseconds, all retained
323 windows. The middle 95% of reductions was 5.430 to 5.436 ms.
This checks rounding only.

### When can we identify the pair?

- Requiring overlapping marked spans leaves 278 windows on 14 dates,
  227.38 against 232.26 ms. For non-overlapping spans the longest
  gap cannot change under these rotations.
- With at least three 1–10 ms pulse spacings in each full coda and
  medians separated by at least 0.1 ms, 217 windows on 13 dates give
  254.75 against 261.82 ms. Pulse spacing can vary with aspect and
  propagation path. It cannot establish individual identity.
- Six windows on **1 April 2015** support opposite focal credits on
  sw091a and sw091b, with wearer IDs 5759 and 5726. We matched each
  coda uniquely across tags using at least four marks, every interval
  within 1 ms and both copies within 1.5 s of the modal whole-second
  clock offset supported by at least five matches. Only sw091a enters
  the score, 211.56 against 216.32 ms. Four windows tie. The two
  overlapping cases are S19A rows 2615/2614 and 2684/2685 on A,
  2706/2705 and 2754/2755 on B. Two tags still give one encounter.

There are ten named wearer IDs plus the unknown code 9999. Some
wearers recur. The other local role can pool animals. Recorded marks
and pulse intervals do not verify direct arrivals or exclude echoes,
missing marks, shared acceleration or annotation effects. The
calculation establishes neither silence nor a listener response.
An [independent recount](../../experiments/quietjoin_audit.py)
agrees on all 2,658 window selections and 46,393 rotations over eight
grids. A replication still needs other identified sparring pairs.

## A transfer to coda recordings off Dominica

In two days of [Gubnitsky et al. S04](../../SOURCES.md#s04-may-recordings)
the selected overlapping codas also had shorter pooled gaps. They
passed the [planned comparison](../../experiments/quietjoin_may_plan.md)
by a narrow margin. **Two additional checks weaken the evidence.**
These recordings are independent of Mauritius. The 2018 tag
excerpts were already studied in this repository. Focal and nonfocal
marks distinguish local roles. They cannot establish the identities
or number of pairs, or reproduce the setting of male sparring.

| Date or comparison | Clips | Windows | Observed ms | Rotations ms | Reduction |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20 May 2018 | 8 | 33 | 216.61 | 233.44 | 7.21% |
| 23 May 2018 | 4 | 7 | 296.34 | 311.01 | 4.72% |
| Equal dates, equal clips per date | 12 | 40 | 256.47 | 272.23 | 5.79% |
| Replace times by nearby audio peaks | 12 | 40 | 256.31 | 272.14 | 5.82% |
| Interpulse intervals differ by ≥0.50 ms | 6 | 11 | 261.00 | 278.86 | 6.40% |

The 27 clips contain 758 rows and 4,421 marks. Of 1,849 complete
two-second windows, we excluded 1,607 without exactly two rows, 84
without opposite roles and 78 without three marks each. The 80
remaining windows gave a 1.43%
reduction. Excluding disputed sheets as in [T-11](../failed/overlap.md)
left 65 windows and a 2.45% reduction. Six full rows matched
other-tag gap patterns, none among these windows. Seventeen windows
lacked overlapping spans. Two had a different row's mark within
5 ms. Six more lacked acoustic support at one or more marks.

The FLAC peak test passed at 428 of 435 tested marks. Searching
30 ms later passed at 16, with no whole window passing. The 40
retained windows contain 377 marks. Peaks support the presence
of local energy but cannot settle source assignment or direct paths.
The longest pooled gap was shorter than the rotation mean in 27
windows and longer in 13. In sw140b clip 11 at 98–100 s, rows
27 and 28 gave 399.18 against 278.27 ms. Conversely in clip 13
at 58–60 s, rows 19 and 20 gave 183.03 against 345.93 ms.

Of 9,999 joint draws, 444 gave a mean as short or shorter (plus-one
tail .0445). Omitting any clip left a 3.71–10.95% reduction. Shifting
the grid by .25 through 1.75 s gave 3.88%, 8.03%, 6.51%, 3.60%,
5.71%, 1.34% and 3.96%. Each grid retains both dates.

A [second calculation](../../experiments/quietjoin_may_check.py)
matched all 40 windows and both score sets, checking the totals
over 553 local rotation combinations. With 999,999 fresh draws the tail was .0483.
The following diagnostics were **post hoc**.

- Some rotations bring the tracks closer than the 5 ms guard
  permits in the observations. Retaining the 469 qualifying
  combinations gave 270.42 ms and a tail of .0681.
- Retaining or reversing each gap sequence, preserving adjacent
  intervals up to direction, gave 268.79 ms and a tail of .1109.
- Equal window weights within each date gave 273.42 versus 292.10
  ms, tail .0090. The planned clip weighting gives a single window
  in three different clips on 23 May one eighth of the total weight
  apiece.

All these tails are conditional on the chosen rearrangements.
Two dates cannot supply a population interval. Structural rhythm
within a coda, overlap-dependent detectability and assignment
remain plausible explanations.

## What if the replacement is a real sequence?

Our [post hoc challenge](https://github.com/weals-theater/whales2human/blob/ff9670debe3c948ea4f1abb9b37c82a9af52d2dd/experiments/interval-atlas/paired/protocol.md)
reuses the two Dominica collections after seeing the rotations.
A rotation can break the natural order of a coda. We kept the
wearer sequence and both endpoints of the other track. We replaced
the interior of the latter with an actual sequence of the same
in-window count from another recording segment that day, linearly
rescaled to the original span. Require overlapping spans in both
target and donor windows on the zero grid. Use all eligible donors,
then average by window within segment, by segment within day, and
equally by day. This changes the eligible subset and the S19A
weighting, so compare within rows only.

| Sample and donor | Windows | Segments | Dates | Links | Observed ms | Replacement ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S19A same date | 225/278 | 58 | 10 | 2,660 | 228.64 | 228.26 |
| S04 same date | 40/40 | 12 | 2 | 224 | 256.47 | 266.00 |
| S19A other date | 275/278 | 65 | 14 | 17,972 | 227.99 | 228.58 |
| S04 other date | 21/40 | 12 | 2 | 86 | 259.73 | 251.39 |

**The prediction of a shorter maximum in both collections fails.**
For S19A the same-day advantage is −0.38 ms and ranges from −1.07
to +0.67 ms on omitting each date. S04 gives +9.52 ms with +0.43
and +18.62 on separate dates. Using other-day donors changes
the sign on the smaller eligible May sample. These comparisons
keep observed rhythms intact up to scaling. They still borrow
the endpoints from the actual pairing. Repeated donors do not
add encounters. Synthetic positions may violate the original
close-mark or signal criteria. We verified the means by a
second calculation using integer cross-products and exact
fractions. The difference on the original Mauritius panels
remains descriptive. A convincing transfer requires other
identified sparring pairs with timing-independent assignment.

## Does the sign survive on the other receiver?

**Yes for the two witnessed overlaps in this one encounter.**
We [fixed this diagnostic](https://github.com/weals-theater/whales2human/commit/e92ea0a49a2dfc1f84be5d62d9f0c43945a96545)
after seeing the S19A result on sw091a. On 1 April 2015 the two
wearer IDs in the retagged table are 5759 (TBB, sw091a) and 5726
(SAM, sw091b). We used only the six pairs with matching patterns
and opposite credits described above. We kept the click ordinals
selected in the first recording when scoring their counterparts
in the second. The second recording has its own times. No alignment
of clocks or reselection on its grid enters the score.

| A rows | B rows in corresponding order | Marks | A observed / control ms | B observed / control ms | Spans overlap on both |
| --- | --- | --- | --- | --- | --- |
| 2615 / 2614 | 2706 / 2705 | 5 + 3 | 73.950 / 93.289 | 73.957 / 93.337 | Yes |
| 2673 / 2674 | 2743 / 2744 | 4 + 5 | 297.658 / 297.658 | 297.167 / 297.167 | No |
| 2684 / 2685 | 2754 / 2755 | 5 + 5 | 64.700 / 73.919 | 60.400 / 70.514 | Yes |
| 2689 / 2688 | 2759 / 2758 | 5 + 5 | 353.149 / 353.149 | 357.933 / 357.933 | No |
| 2691 / 2690 | 2761 / 2760 | 5 + 5 | 248.523 / 248.523 | 253.617 / 253.617 | No |
| 2695 / 2694 | 2765 / 2764 | 5 + 5 | 231.357 / 231.357 | 236.150 / 236.150 | No |

The two overlaps retain the direction on both receivers. In the
other four, the order of the within-track intervals cannot affect
the longest gap, so these four ties provide no evidence of alignment.
Matching the entire interval pattern across tags favors agreement
between receivers. This checks sensitivity to the second recording
geometry. It adds no independent observations to the 14 dates,
does not resolve the failed donor test and does not replicate the
Mauritius sparring context.
