# When one missed click looks like a pause

[T-1045](https://github.com/DenisSergeevitch/whales2human/pull/1045)
· @Waland2 with OpenAI Codex · [T02](shared-rhythm.md)
· [plan](../../experiments/missed-click-plan.md)
· [replay](../../experiments/README.md#missed-clicks-on-the-bottom-array)

**The 86-file test is pending.** The results below are from
development. Five test files had already been processed, with
their results recorded as unread, before the [full manifest](../../experiments/missed-click.sha256)
was pinned. [Run history and planned checks](../../experiments/missed-click-plan.md#input-audit-before-inspecting-the-new-outcomes).

## How can a real peak disappear?

In [#834](https://github.com/DenisSergeevitch/whales2human/pull/834),
two trains of pulses arrived almost together at one microphone.
The [#70 detector](bottom-pressure.md) keeps the tallest peak
within 25 ms on either side. A peak can be well above background
and still lose. The tracker needs a peak on **all three** receivers.
Losing one can remove a whole return from its record.

We went back to [Rychen et al., WhaleSonic S09](../../SOURCES.md#s09-whalesonic)
on 19 December 2023, file 22:00 UTC, starting at second 300.
At 565.73552 s on A1, train B had a median interval of 739.06 ms.
The next measured gap was **1,480.06 ms**. The earlier candidate
and the next extension of train A were 48.04 ms apart on A1,
**23.04 ms on A2** and 47.94 ms on A3. On A2 the missing peak was
9.56 times background, with a neighbor 5.19 times as strong.

Restoring that one detection gave **729.48 ms**. The run from the
start of the excerpt kept both histories, the competing peak and
A's next three arrival times. B2, a fourth microphone, had one
peak 0.28 ms after prediction. The comparison is reproducible down
to the sample on the 50 kHz detector clock. Absolute arrival times
are less certain.

## What changed in the original forecast?

In all three development excerpts we reproduced 64 paired forecasts,
14 unresolved, one return already underway and 49 scored. A break
is a gap more than 10% off B's previous period, in either direction.
A **pause** is the narrower audit target of at least 1.6 periods.

| What counts as the next click? | Breaks after flag | Other | Baseline loss | Add A | Saving |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original tracking | 5/11 | 9/38 | .183393 | .177500 | +.005893 |
| Two restorations with an extra microphone | 4/11 | 8/38 | .167917 | .165595 | +.002321 |
| All three single-peak restorations | 3/11 | 8/38 | .157202 | .158452 | −.001250 |

Lower Brier loss is better. Give each date equal weight. All eight
paired pauses were audited. A fourth waveform alternative was below
the original amplitude cutoff and still outside 10%. Accepting it
leaves the last row unchanged. The advantage changes sign only when
we also accept a correction without a witness. Even the original
advantage did worse than using B's own change (.175119). The
rotation tail moved from 257/4,095 to 564/4,095 with the two
witnesses. Both exceed the .05 cutoff.

**Timing alone can mislead.** In the second corroborated case,
21 December, 22:00 file, tick 2701790, C missed the predicted time
by only 0.16 ms. Yet none of the six sets of four arrival times fits
a common point at nominal clocks and 1,469 m/s. On December 19 at
tick 28286776 the disputed pulse fits but one earlier pulse does
not. On a grid shifting three clocks by whole milliseconds up to
±7 ms, respectively 38 and 1,635 of 3,375 settings fit all six.
These reproduce [the original geometry check](https://github.com/Waland2/whales2human/blob/9492c5426ca5460dea9ee097b3a5c3bbf07339cb/experiments/path-profile-audit.md).
The grid is a sensitivity test. It does not estimate a probability
or correct the clocks. Fits can include physically implausible
ranges or depths.

## How the independent test works

The units are **opportunities for a tracked return**. A path is a
series of peak triples with two recurring delay differences (changes
≤3 ms). In the primary view we use A1, A2 and A3. A and B below
mean local paths. A does not mean hydrophone A1. Sonar-like pulses
in this mixed-species archive can come from other animals, reflections
or equipment. The archive notes on sperm whales refer to buoy
recordings, with occasional speaker trials. No tags, independent
animal identities, movement history or proof of hearing.

1. Require four B peaks with three gaps of 350–1,500 ms within
   15% of their median. Reserve 2.5 s of file coverage. Take the
   very next extension within 2 s. A missing extension is unknown.
   Keep an all-B audit even if no other train qualifies.
2. For a forecast, require another regular train A whose last click
   falls in B's last interval on the reference microphone. Separate
   delays by ≥12 ms in at least one component, reject shared peaks
   and repeated fixed offsets. Use the latest eligible A. Exclude
   repeated queries and overlapping 24 ms measurement windows.
   Freeze at B4 +250 ms. The largest forward delay allowed by #70
   is 221 ms plus the detector's 25 ms look-ahead and 0.24 ms RMS
   half-width. Reject a return already underway or preceding A on
   any input receiver. No future A peak enters the prediction.
3. Use [#834's rule](https://github.com/Waland2/whales2human/blob/9492c5426ca5460dea9ee097b3a5c3bbf07339cb/experiments/path-profile-plan.md).
   Start at .10 and add .10 each for B uneven by >5%, weak on
   any channel (<5× background) and ≥6 recent reference peaks
   in 2 s. Add .10 if the last A click's envelope autocorrelation
   differs more from its prior three-click mean than any two prior
   profiles differ. Compare B's own change, A's level and circular
   shifts of A flags within file. No model fitting or calibration.
4. For each pause, look for an earlier return on the same delays
   (±0.30 ms), with correlation ≥.70 to B4 on two sensors. The
   search spans 0.65–1.35 periods, leaving at least half a period.
   Require a unique triple with exactly one above-threshold peak
   lost to the maximum filter. Reinstate just that peak and rerun.
   Require identical histories, the precise earlier B triple and
   unchanged next A if paired. Never change a forecast or admit a
   new one because of a recovery.
5. Only then use C and B1–B3. On each receiver require one unique
   shift of B's four earlier pulses and the original later return,
   within 4 ms per peak. Use that offset at the disputed time.
   Require one relaxed peak within 4 ms and none in equal windows
   at ±20 and ±40 ms. One passing receiver suffices. Count the
   event once. Compare the same union at 20 displaced targets
   (±60 to ±150 ms in 10 ms steps). These controls share audio
   and can contain real peaks. They measure accidental agreement,
   not the fraction of supported pulses known to be false.

The [first commit](https://github.com/Waland2/whales2human/commit/8054276d8d46becc6d891b9b3fdf8e01f24ecc01)
fixed the 86 files and primary test. The [frozen analysis](https://github.com/Waland2/whales2human/commit/dfab89768b83797c40af6dfa96d51feea09706a3)
also repeats the measurement using B3/B1/B2 as inputs, withholding
C and A1–A3. The two views share audio and never count as
independent encounters.
