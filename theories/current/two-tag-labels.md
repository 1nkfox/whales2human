# Can arrival time on two tags label the caller without loudness?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings

**Not on the public recordings, and we can say why.** The only public
audio from two whales tagged at once is two overlapping clip pairs from
20 May 2018 ([S04](../../SOURCES.md#s04-may-recordings), 290 s in all).
Matching the same click on both tags by delay consistency raises the
cross-tag sample from 111 annotated click positions to **1,335 matched
clicks** in 68 trains. But the codas credited to the two wearers reached
the two tags with delays that differ by **at most 3 ms** (4.5 m of
two-way path) within 30 s, and by 0.2–1.7 ms for credited calls less
than 10 s apart, while one source's own delay wanders by a median
0.3–0.6 ms over 3–25 s and a far tag can time the wrong pulse by one pulse interval
(about 3 ms). Arrival order therefore cannot replace loudness as a label
for the calls these two whales exchanged. The frozen tests of the focal
flags, the "loudest = wearer" rule and the
[caller-from-audio tool](caller-audio.md) are all **inconclusive**: too
few units leave the abstention band, and the clock zero they rely on
turned out to come from two other whales.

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

## Which recordings overlap

A search of all 210 pairs of the 21 sw140 clips by cross-correlating
detected click trains found exactly two overlaps, the ones known from
[T-202](../failed/sensor-shape.md): a15/b19 (offset +1.190 s, score 2.52)
and a16/b21 (−18.280 s, 2.45). The next best pair scores 1.41. b26,
listed at launch as an overlapping view, overlaps no sw140a clip. No
other public tag audio has two whales tagged at once
([inventory](caller-audio.md#which-public-audio-can-be-joined-to-labels)).

## What the clicks show

| Clip pair | Clicks a / b | Matched clicks | Trains | Windows with two clusters | Drift (95 % bootstrap) |
| --- | ---: | ---: | ---: | ---: | --- |
| a15/b19 | 1,521 / 2,804 | 921 | 29 | 23 | +19.3 ppm (16 to 43) |
| a16/b21 | 1,263 / 802 | 414 | 39 | 9 | 0 ppm (−87 to +147) |

Moving all b clicks by ±0.73, ±1.71 or ±3.29 s keeps 6–13 % of the
a15/b19 matches (regular echolocation trains rematch) and 0–5 % on
a16/b21. A synthetic pair with 30 ppm drift and a weak far-tag first
pulse is recovered at 29.3 ppm with every side right.

The delays in a15/b19 form two persistent tracks near +2.7 ms and
−2.9 ms (52–144 clicks each), with other sources out to −11 and +7 ms.
After scoring we checked their levels: both tracks are **16–28 dB below
each tag's loud reference on both tags**, so they are not the wearers'
own clicks. Their midpoint is not the clock zero, and moving the offset
by ±h puts every decided view on one side (0/27 or 21/0).

## Frozen scores

| Test | Decided units | Result | Verdict |
| --- | --- | --- | --- |
| S1 · focal flag on the other side | 4 focal views, one window | 3/4 | inconclusive (one window, fewer than 20) |
| S2 · loud on a tag, other side | 4 trains on a, 2 on b | 1/4, 0/2 | inconclusive (fewer than 10) |
| S3 · tool vs physics side | 8 views, one window | tool 0.333 abstaining, 0.533 forced; level only 0.375 and 0.533 | not scorable |

The first run, with a pulse-slip screen that removed whole tracks of
other sources, decided **one** view; that version is kept in the plan.
The three S1 "contradictions" are the three clipped links at 35–45 s on
which the two implementations disagree by 2.75–2.94 ms, about one pulse
interval: the detector times an earlier weak arrival on tag b, the
recount the annotated strong pulse. With the recount timing all three
move to a's side.

## Without a clock zero

The offset cancels in the difference between two calls in the same
window, `D = u_X − u_Y`. If X is A's call and Y is B's, D should be
positive unless the whales are closer than the distance from a whale's
nose to its own tag (a few metres). The recount uses only the 22 calls
annotated on both tags and times each mark on its own tag; it agrees
with the detector within 0.5 ms on 15 of the 19 links both measure
(median difference 0.04 ms).

| Window | Calls credited to A only vs B only, within 10 s | Louder on a vs louder on b, within 30 s |
| --- | --- | --- |
| a15/b19 | 1 expected (+1.43 ms), 1 unresolved | 2 expected, 1 unresolved |
| a16/b21 | 2 expected (+0.81, +1.74 ms), 2 reversed (−0.44, −1.37 ms) | 1 expected, 4 reversed, 4 unresolved |

Every |D| within 30 s is at most 3.0 ms. Within one source's track in
a15/b19 the delay itself
changes by a median 0.30 ms over 3 s, 0.44 ms over 7–10 s and 0.58 ms over
15–25 s (95th percentiles 1.5–1.8 ms), from movement and timing noise.
The nearest pair in time, 0.8 s apart, has the expected sign. The
reversals are 3.3–26 s apart. So loudness and arrival order do disagree
in a16/b21, which matches the 6/13 of wave 0, but no disagreement is
larger than what movement, body geometry or one pulse slip produces.

The audio pulse intervals measured in [caller-audio](caller-audio.md)
point the same way (already seen, descriptive): calls credited to A
only read 3.30 and 3.25 ms in the two windows, calls credited to B only
3.36 and 3.33 ms, and for most of these calls the two tags agree within
0.05 ms. Two emitters, a few metres apart. This is also what
[T-297](pair-range.md#exploratory-what-the-two-way-delays-imply) found
on the 2015 pairs: credited codas from opposite whales with two-way path
differences of 0.4–2.7 m.

## What this means

- The 20 May focal flags can be neither confirmed nor contradicted by
  arrival time. Wave 0's 9/9 and 6/13 were real patterns in the marks,
  and the full click sample does not turn them into identity evidence.
- The louder tag and the earlier tag disagree in some a16/b21 pairs, but
  only within the uncertainty set by close range. This does not show
  that a loud companion was credited as the wearer.
- The caller-from-audio tool cannot be scored against physics on these
  recordings. Its level-only twin scores the same on the eight decided
  views.

## What would settle it

1. **Geometry.** Tag placement and orientation for sw140a/b (pitch, roll,
   heading) would give each whale's nose-to-tag vector, so the expected
   delay of each wearer's click can be computed. No 2018 prh files are
   public.
2. **A third synchronized receiver** (a third tag or an array) to
   localize sources instead of using one delay.
3. **Calls exchanged at range.** Two tagged whales calling while at
   least about 10 m apart would separate by about 13 ms, far above one
   pulse interval and above movement over a few seconds.
4. **Pulse-resolved first arrivals.** Measure P0 and P1 on the far tag
   for every click, so a slip of one pulse interval is detected rather
   than guessed.

All counts reuse recordings that T-202, T-389, T-81 and caller-audio
analysed; this is a measurement on one date, not a new encounter.
