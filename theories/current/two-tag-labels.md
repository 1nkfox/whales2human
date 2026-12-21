# Can arrival time on two tags label the caller without loudness?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings · evidence gap

**Not on the public recordings, and we can say why.** The only public
audio from two whales tagged at once is two overlapping clip pairs from
20 May 2018 ([S04](../../SOURCES.md#s04-may-recordings)): sw140a clip 15
with sw140b clip 19, and sw140a 16 with sw140b 21, **290 s** in all.
Matching the same click on both tags by delay consistency raises the
cross-tag sample from 111 annotated click positions to **1,335 matched
clicks** in 68 trains. It still cannot label the calls the two wearers
exchanged:

- **The label-free clock zero is set by other whales.** The plan took
  the midpoint of the two most extreme delay clusters as zero, assuming
  those are the two wearers. In a15/b19 those two persistent tracks are
  16.6–28.5 dB below the level at which each tag records its wearer
  (both tags, all three long trains), so they are other whales. Moving
  the zero by its own uncertainty puts every decided view on one side
  (0/27 or 21/0).
- **The credited calls are too close in delay.** Codas credited to the
  two wearers differ in inter-tag delay by at most 3 ms within 30 s, and
  by 0.2–1.7 ms within 10 s. One source's own delay wanders by a median
  0.3–0.6 ms over 3–25 s, a far tag can time the wrong pulse (about
  3 ms, one pulse interval), and the nose-to-tag distance is a few
  metres. All three are as large as the contrast. That fits wearers
  calling within a few metres of each other, or credits that do not
  separate two sources; these recordings cannot tell which.

Every frozen test is **inconclusive**: the focal flags (S1, 4 decided
focal views in one window, 20 needed across both), the "loudest =
wearer" rule (S2, 4 and 2 decided loud trains, 10 needed) and the
[caller-from-audio tool](https://github.com/DenisSergeevitch/whales2human/pull/PR-AUDIT)
(S3, 8 decided views, not scorable). This is an evidence gap, not a
negative result about the labels. [What data would settle it](#what-would-settle-it).

[Plan and every attempt](../../experiments/two-tag-labels-plan.md) ·
[Script](../../experiments/two_tag_labels.py) ·
[Link recount](../../experiments/two_tag_recount.py) ·
[Replay](../../experiments/README.md#two-tag-arrival-labels)

## Idea

A click from whale A reaches A's tag first and B's tag later; a click
from B does the reverse. After removing the clock offset between the
two clips, the delay `u = (t_b − t_a) − offset` says which tag the
source was nearer, with no reference to level. The plan estimated the
offset without labels as the midpoint of the two most extreme clusters
of delays, assuming those are the two wearers, and labelled each unit
by side (a, b or abstain when `|u|` is under 3σ or 0.5 ms).

## Changes after the plan was frozen

All are in the [plan file](../../experiments/two-tag-labels-plan.md),
with the frozen text unchanged above them.

- **Overlap threshold 3.0 → 2.0** (before scoring, label-free). The
  frozen rule found no overlapping clip pair at all. The two known
  pairs score 2.52 and 2.45, the best other pair 1.41, so 2.0 was set
  in that gap. No label had been compared with anything.
- **Attempt 1 → attempt 2** (after the first score). The first run's
  pulse-slip screen dropped whole tracks of other sources and decided
  one view. Attempt 2 changes only that screen (it counts candidates
  and keeps all trains). Both outputs are kept; both are inconclusive.
- **Recount v1 rejected.** The planned envelope cross-correlation
  recount read the same call up to 35 ms apart on the two tags. It was
  replaced by a link recount that times each annotated mark on its own
  tag and does no cross-tag matching.
- Everything in [Without a clock zero](#exploratory-without-a-clock-zero)
  and [Pulse intervals](#exploratory-pulse-intervals) was added after
  the score and is exploratory.

## Which recordings overlap

A search of all 210 pairs of the 21 sw140 clips by cross-correlating
detected click trains found exactly two overlaps, the ones known from
[T-202](../failed/sensor-shape.md): a15/b19 (offset +1.190 s, score 2.52,
169 s) and a16/b21 (−18.280 s, 2.45, 122 s). b26, listed at launch as an
overlapping view, overlaps no sw140a clip. sw143a (23 May) is a single
tag. No other public tag audio has two whales tagged at once: the S07
120 kHz clips are all sw061b, and the 2015 tag pairs have tables but no
public audio. DominicaCodas has no 2018 rows, so its individual IDs
cannot be compared here.

## What the clicks show

| Clip pair | Clicks a / b | Clipped clicks a / b | Matched clicks | Trains | Windows with two clusters | Drift (95 % bootstrap) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| a15/b19 | 1,521 / 2,804 | 32 / 8 | 921 | 29 | 23 | +19.3 ppm (16 to 43) |
| a16/b21 | 1,263 / 802 | 34 / 12 | 414 | 39 | 9 | 0 ppm (−87 to +147) |

A synthetic pair with 30 ppm drift and a weak far-tag first pulse is
recovered at 29.3 ppm with every side right.

The delays in a15/b19 form two persistent tracks near +2.5 to +2.7 ms
and −2.9 ms (52–144 clicks each), with small trains out to −11 and
+7 ms. After scoring we checked their levels: −16.6 to −23.3 dB on tag a
and −19.3 to −28.5 dB on tag b, relative to each tag's reference, where
wearer-credited clicks sit near 0 dB. They are not the wearers' own
clicks, so their midpoint is not the clock zero, and moving the offset
by ±h puts every decided view on one side (0/27 or 21/0).
Small trains at the extremes behave more like the wearers: −11.3 ms
(9 clicks, −1.6 dB on tag b) and +6.9 to +7.2 ms (4–5 clicks, about
−1.8 dB on tag a) are near wearer level on their nearer tag. They are
too few to set a zero, and their 7–11 dB level difference between tags
is small for a whale's own clicks, so they do not settle it.

### Controls that can land on the same click train

The planned decoy (K1) shifts all b clicks by ±0.73, ±1.71 or ±3.29 s
and expected matches to fall by at least 90 %. On a16/b21 they fall to
0–20 of 414. On a15/b19 they keep 56–117 of 921 (6–13 %), above the
target on three of six shifts. Regular echolocation trains rematch at
another shift, so this control can land on the same click train and is
not a clean null. A control that cannot do that is a clip pair that does
not overlap at all. A post hoc, label-free recheck matched the 16
best-scoring a/b clip pairs at their best lag: the other 14 accept
5–149 pairs, against 921 and 414 for the two overlaps. For a16/b27 the
K1 shifts accept as many as the best lag (107–149 against 149), so that
level is background. Matching therefore finds the two overlaps clearly,
but up to about a third of a16/b21's count could arise between
unrelated clips. Per-pair counts are printed by `--stage recheck`.

## Frozen scores

| Test | Decided units | Result | Verdict |
| --- | --- | --- | --- |
| S1 · focal flag on the other side | 4 focal views, a15/b19 only; a16/b21 decided none | 3/4 | inconclusive (one window, fewer than 20) |
| S2 · loud on a tag, other side | 4 trains on a (3 a15/b19, 1 a16/b21), 2 on b (a15/b19) | 1/4, 0/2 | inconclusive (fewer than 10) |
| S3 · tool vs physics side | 8 views, a15/b19 only | tool 0.333 abstaining, 0.533 forced; level only 0.375 and 0.533 | not scorable |

All four decided focal views contain a clipped click; no unclipped
focal view was decided in either window. The three S1 "contradictions"
are the three clipped both-credited links at 35–45 s (a15 rows 3, 4
and 5). There the detector and the link recount disagree by
2.75–2.94 ms, about one pulse interval: the detector times an earlier
weak arrival on tag b, the recount the annotated strong pulse. With the
recount timing all three move to a's side. The two timings pick different
pulses on tag b. The detector's earlier weak arrival is most likely P0,
the pulse tag a times for the wearer's own click. Pairing P0 on tag a
with a later pulse on tag b biases the delay toward a's side by one
pulse interval, so the recount's move to a's side is expected from the
pulse choice. Clipping, which
[#389](https://github.com/DenisSergeevitch/whales2human/pull/389) found
in the same window, changes these clicks' levels but can move a timed
peak by only a fraction of a millisecond.

## Exploratory: without a clock zero

The offset cancels in the difference between two calls in the same
window, `D = u_X − u_Y`. If X is A's call and Y is B's, D should be
positive unless the whales are closer than the distance from a whale's
nose to its own tag (a few metres). The link recount uses only the 22
calls annotated on both tags and times each mark on its own tag; it
agrees with the detector within 0.5 ms on 15 of the 19 links both
measure (median difference 0.04 ms). The four disagreements are the
three clipped links above and one uncredited link (6.7 ms, another
source).

| Window | Credited A only vs B only, within 10 s | Louder on a vs louder on b (±6 dB), within 10 s | Same, within 30 s |
| --- | --- | --- | --- |
| a15/b19 | 1 expected (+1.43 ms), 1 unresolved | 1 expected, 1 unresolved | 2 expected, 1 unresolved |
| a16/b21 | 2 expected (+0.81, +1.74 ms), 2 reversed (−0.44, −1.37 ms) | 1 expected, 2 reversed | 1 expected, 4 reversed, 4 unresolved |

The detector's own version of the credited contrast (exploratory, same
units where it decides them) gives a15/b19 1 expected and a16/b21
2 reversed. Five of the six credited contrasts within 10 s involve a
call with a clipped click; the only one without is unresolved
(+0.20 ± 0.38 ms).

Every |D| within 30 s is at most 3.0 ms. Within one source's track in
a15/b19 the delay itself changes by a median 0.30 ms over 3 s, 0.44 ms
over 7–10 s and 0.58 ms over 15–25 s (95th percentiles 1.5–1.8 ms),
from movement and timing noise. The nearest pair in time, 0.8 s apart,
has the expected sign. The reversals are 3.3–26 s apart. So loudness
and arrival order disagree in a16/b21 (as in the 6/13 of the
caller-from-audio links), never in a15/b19, and no disagreement is
larger than what movement, body geometry or one pulse slip produces.

## Exploratory: pulse intervals

Audio pulse intervals measured with the caller-from-audio estimator
([#PR-AUDIT](https://github.com/DenisSergeevitch/whales2human/pull/PR-AUDIT))
point the same way (already seen before this plan, descriptive only):
calls credited to A only read 3.30 and 3.25 ms in the two windows,
calls credited to B only 3.36 and 3.33 ms, and for most of these calls
the two tags agree within 0.05 ms. That fits two emitters a few metres
apart, or one emitter. The same PR finds that single-estimator pulse intervals of
non-wearer clicks are unreliable on these 2018 tags, so this is not a
test. It mirrors [T-297](pair-range.md#exploratory-what-the-two-way-delays-imply)
on the 2015 pairs: credited codas from opposite whales with two-way path
differences of 0.4–2.7 m.

## What this means

- The 20 May focal flags can be neither confirmed nor contradicted by
  arrival time. The caller-from-audio links (9/9 and 6/13) were real
  patterns in the marks, and the full click sample does not turn them
  into identity evidence.
- The louder tag and the earlier tag disagree in some a16/b21 pairs, but
  only within the uncertainty set by close range and clipping. This does
  not show that a loud companion was credited as the wearer, and it does
  not show the opposite.
- The caller-from-audio tool cannot be scored against physics on these
  recordings. Its level-only twin scores the same on the eight decided
  views.
- The same limit appears on the 2015 tag pairs, from annotated marks
  only: open [#395](https://github.com/DenisSergeevitch/whales2human/pull/395)
  finds no two shared calls more than 2 ms apart in arrival difference
  in 37 of 41 recordings, and [two tags, one start](two-tag-order.md)
  ([#81](https://github.com/DenisSergeevitch/whales2human/pull/81)) needs
  independently assigned tags for the same reason.

## What would settle it

Any one of these, on two simultaneously tagged whales:

1. **Geometry.** Tag position on the body and orientation (pitch, roll,
   heading) for sw140a/b on 20 May 2018. Each wearer's expected delay
   could then be computed instead of assumed from the extreme clusters.
   No 2018 orientation records are public (the S06 v2 release ends in
   2016).
2. **A third synchronized receiver** (a third tag or an array with a
   known shape) to localize sources instead of using one delay.
3. **Calls exchanged at range.** Two tagged whales calling while at
   least about 10 m apart separate by about 13 ms, far above one pulse
   interval and the 1.5–1.8 ms 95th-percentile wander. The frozen S1
   rule needs at least 20 decided focal views across at least two
   windows.
4. **Pulse-resolved, unclipped first arrivals.** P0 and P1 measured on
   the far tag for every click, so a slip of one pulse interval is
   detected rather than guessed, with clipped clicks set aside.
5. **A control that cannot land on the same train.** Decoys from clip
   pairs that do not overlap, or shifts off the trains' click interval,
   instead of fixed time shifts.

All counts reuse recordings that T-202,
[#389](https://github.com/DenisSergeevitch/whales2human/pull/389),
[#81](https://github.com/DenisSergeevitch/whales2human/pull/81) and the
caller-from-audio check analysed; this is a measurement on one date,
not a new encounter.
