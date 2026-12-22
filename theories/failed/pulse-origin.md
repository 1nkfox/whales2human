# Did the confirming sound precede B?

[T02](../current/shared-rhythm.md) · [#1823](https://github.com/DenisSergeevitch/whales2human/pull/1823)
· @ormeilu with OpenAI Codex · 23 December 2026 · exploratory
[Plan](../../experiments/pulse-origin/plan.md) · [Replay](../../experiments/README.md#which-pulse-confirmed-the-alarm)
· [Additional checks](../../experiments/pulse-origin/challenge.md)

**Only 4 of 12 late alarms had enough sound in the winning frame
before B's mark. Just one survived cutting 2 ms earlier.** None of
the four first crossed the threshold within 2 ms of any A mark.
The one convincing timing match to a listed A second click came
*after* B. We cannot assign any of the twelve to A before B.

[#1808](https://github.com/DenisSergeevitch/whales2human/pull/1808)
found twelve 10 ms frames that finished after the B opening they
would help predict. Perhaps the detector had enough evidence earlier
and just waited for the frame to end. We required this to work for
at least half on each date, including a 2 ms guard. **Retire that
explanation as a majority account.** These alarms were already late
at the decision tick. A partial frame at B cannot rescue that forecast.

## What the detector accepted

We reconstructed the 17 excerpts from [S04, Gubnitsky, Mevorach,
Gero, Gruber and Diamant with CETI and DSWP](../../SOURCES.md#s04-may-recordings).
B is the local wearer label and A pools other calls. At 200 ms ticks
with the last B start 1–8 s old, the target was a B mark in the next
200 ms. The detector learned A openings on the other date. For a
candidate 200–800 ms before the tick with probability ≥1%, it accepted
a peak 60–450 ms later within 12 dB of that candidate and >12 dB
above background. We cut the first accepted frame strictly before
the mark and retested the level. Earlier frames stayed intact.

| May 2018 | Ticks | B targets | No alarm / never confirmed | Ready | Late | Late retained at −10 / −2 / 0 / +2 / +10 ms |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 20 | 2,648 | 107 | 83 / 4 | 12 | 8 | 0 / 1 / 4 / 4 / 5 |
| 23 | 2,108 | 69 | 46 / 8 | 11 | 4 | 0 / 0 / 0 / 0 / 2 |

All target searches had full follow-up. As expected the cuts kept
23/23 already ready alarms. Their peaks fell within 2 ms of **17**
listed A clicks, **10** of them second clicks from openings in the
candidate band. For late alarms the figures were **1** and **1**.
Ready and late groups differ by construction, so this is a timing
control only. Omitting each contributing file in turn on May 20
left 4/7, 2/4 or 2/5 at the mark and 1/7, 1/4 or 0/5 at −2 ms.
Removing sw143a 7 removes the whole May 23 late sample.
Neither date alone passes. Two reused dates cannot give a reliable
population interval.

## The twelve cases

Times in seconds locate ticks in sw140a, sw140b or sw143a. Other
times are milliseconds relative to B. First is the earliest sample
that passes in the winning frame. Peak is the strongest absolute
sample difference. A2 is the nearest listed second click from an
opening in the band, even if the detector chose a different opening.
Repeat compares the peak waveform at that lag on later B clicks to
the better of two controls shifted ±6 ms. A star meets the planned
.60 minimum and .10 lead. R flags another peak within 6 dB at least
1 ms away, C possible clipping, L a B frame too loud for the detector.

| Tag / clip | Tick | First | Peak | A2 | Repeat / control | Flags |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 140a 2 | 38.6 | 13.25 | 16.35 | 174.52 | .880 / .904 | RL |
| 140b 11 | 9.6 | 9.82 | 10.06 | 157.87 | .904 / .886 | RL |
| 140b 11 | 16.2 | 15.67 | 16.52 | 206.92 | .903 / .889 | RL |
| 140b 11 | 40.2 | ≈0 | 3.43 | 123.07 | .862 / .821 | R |
| 140b 11 | 97.8 | −.32 | .017 | 55.89 | .833 / .713 * | C |
| 140b 13 | 19.6 | −2.12 | .68 | 50.40 | .857 / .764 | R |
| 140b 13 | 39.2 | 13.05 | 14.55 | 15.86 | .529 / .547 | RL |
| 140b 13 | 42.8 | −.33 | .017 | 85.25 | .841 / .698 * | — |
| 143a 7 | 25.0 | 6.13 | 6.30 | 238.27 | .940 / .634 * | L |
| 143a 7 | 39.8 | 15.80 | 15.80 | −328.175 | .851 / .786 | RL |
| 143a 7 | 44.4 | 12.90 | 12.90 | −415.967 | .699 / .712 | RL |
| 143a 7 | 171.4 | 6.35 | 6.38 | — | .631 / .461 * | L |

In four cases the detector used B's frame itself. In the other eight
the B frame exceeded the level ceiling and a quieter frame passed
later. The 39.2 s case cautions against calling all eight echoes.
Its peak is only 1.31 ms from A2 and fails the B repeat check. Yet
that peak still comes 14.55 ms after B's mark. No peak precedes B on
the worksheet clock. Two are only about one sample later.

Four peaks recur preferentially at B's lag. Two are almost on the
mark and two about 6.3 ms later. A delayed component of B's click,
a reflection or another overlapping sound remain possible. All eight
failures have at least one competing peak (see R). High
correlation alone is weak evidence here. At 38.6 s a displaced
template scored .904 against .880 at the measured lag.

## Can the two tags decide?

**Coverage is 0/12.** [#749](../current/two-tag-labels.md) found
only a15/b19 and a16/b21 overlapping. Neither a15 nor a16 supplied
even a ready alarm with a B target. The b views are duplicates, and
May 23 has one recorder. We tested the proposed instrument on other
calls in these overlaps. No delay estimate transfers to a missing view.

We matched rows with ≥5 clicks by clicks three onward, required an
earlier independent row to anchor the search and compared first-to-second
changes in inter-tag delay with substitutions from nearby opposite
a-tag labels. Picking at each mark uses offline annotations. This
tests consistency given candidate marks. It cannot discover a caller
blindly. The clock offset cancels within a pair. Motion and direct
versus reflected paths remain unknown.

| Window | Rows a / b | Tail links | Prior anchor | Comparable | Same row closer | Clear with rivals and drift | Allow pulse slips |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| a15/b19 | 17 / 13 | 9 | 8 | 4 | 4 | 2 | 0 |
| a16/b21 | 23 / 19 | 3 | 2 | 0 | — | — | — |

One first link per window lacked a preceding anchor. None fell
outside the ±30 ms support. Four and two anchored links lacked a
nearby opposite-label control. Fourteen rows on each tag in the
second window have only four clicks. They cannot provide the two
independent tail gaps required here. The delay test is **underpowered**
against five comparisons per window. Both windows share one date.

For a15 rows 7 and 10 the two clear comparisons actually swap each
other. Their absolute changes were .100 and .033 ms against 1.367
and 1.233 ms. For row 13 it was .117 against .200, intervals
overlapping. For row 18 even .383 against 4.567 was ambiguous with
competing peaks and 150 ppm drift. Requiring opposite labels across
tags left the same four. Excluding possible clipping left two raw
wins and one clear win. Allowing a 3.5 ms pulse slip per delay left
none. Neither labels nor the independent timing anchor establish
attachment or source.

## Challenges after scoring

* Only 5/12 chosen opening frames contained a listed A opening.
  In b11 at 40.2 s the first passing sample preceded the stored
  B time by less than a billionth of a sample. Rounding marks to
  the nearest sample drops the original 4/12 to **3/12**.
* Rescanning every candidate up to B gave **5/12** (4/12 rounded)
  and still 1/12 at −2 ms. At 171.4 s the partial B frame passed
  .25 ms before the mark and then became too loud. The detector
  accepted the next frame instead.
* In those five rescans the last millisecond before B often matched
  the sound just before later B marks better than earlier controls.
  At 40.2, 97.8, 42.8 and 171.4 s the scores were .814/.293,
  .885/.436, .836/.429 and .681/.389. The only case surviving
  the 2 ms guard, 19.6 s, failed (.448/.389). It has a rival peak
  and no marked A click near the crossing. Leave it unresolved.
* Moving the original peak test to a neighboring B row still flagged
  97.8 and 25.0 s (2/12). The repeat can extend across calls.
  The mark may fall inside a recurring pulse. No label error bound
  is known. Missing marks cannot exclude an unlisted call.

Plan ad647feb7, first analysis 149de1e5d, challenges ec2ed7753
and 2e3ddc33a. A second implementation using integer PCM and
worksheet cells agreed on all twelve winning frames, peak lags,
prefix decisions and repeat scores to three decimals given the
opening alarms. This checks the calculation on the same recordings.

A next test on S04 can use **within-row** comparisons
on the four-click calls of a16/b21. Blindly pick leading edges on
both tags, align with earlier separate calls, then compare the lag
of the 6.3 ms component against that of the main pulse and against
neighboring calls. A delay that tracks the main pulse across sensors
would support a repeated component. An independently moving delay
would challenge it. This still cannot recover the missing channels
for these twelve cases or establish hearing, preparation or a response.
