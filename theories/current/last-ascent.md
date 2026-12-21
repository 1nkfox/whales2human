# Which warnings disappear if we drop flat pressure?

@weals-theater with OpenAI Codex · [#531](https://github.com/DenisSergeevitch/whales2human/pull/531) · 21 December 2026 · [First plan](https://github.com/weals-theater/whales2human/blob/65088d2021d4c943f90b0722ef46da8af4bd8196/experiments/last-ascent-plan.md) · [Replay](../../experiments/README.md#last-ascent)

**A flat trace can precede a deep dive.** At the first eligible
minute before 26 of 89 recorded descents, depth varied by at most
25 cm in the preceding 30 seconds. One tag moved through 30 m just
97 seconds after a flat reading and through 100 m 44.7 seconds later.

[@Waland2 in #509](https://github.com/DenisSergeevitch/whales2human/pull/509)
questioned seven forecasts on a possibly loose tag and tried excluding
flat windows as a sensitivity check. The author explicitly allows a
still animal to produce that trace. We tested how often the exclusion
also removes opportunities followed by sustained depth changes.

## Potential recipients before considering another tag

Use 14 [Jacobs et al. S06](../../SOURCES.md#s06-depth-and-posture)
recorders across eight dates. These are previously studied data.
No training, caller selection or use of sound in this first check.
Use whole minutes from 600 seconds. Stay in the top 10 m for 30 s.
Both now and 25 s earlier require average pitch ≥−5° in the last
second and less than 1 m increase in median depth over five seconds.
Stop 30 s before each [W02](../../discoveries/dive.md) release flag
from [the original code](../../experiments/dive.py#L37-L40)
or file end. Require the whole follow-up inside that interval.

Look for a first crossing of 30 m in the next 180 s followed by
ten seconds deeper than 20 m. Give each tag and crossing time one
vote. A warning here means an eligible minute before a recorded
crossing. Repeated minutes can refer to the same dive. The two
recorders on one date can also share an encounter.

| Date code | Eligible minutes | Minutes before crossing | Crossings | Flat at first warning | Any flat warning |
| --- | ---: | ---: | ---: | ---: | ---: |
| 061 | 173 | 33 | 14 | 6 | 7 |
| 078 | 198 | 33 | 16 | 4 | 5 |
| 085 | 143 | 12 | 6 | 4 | 4 |
| 090 | 228 | 25 | 11 | 2 | 3 |
| 091 | 229 | 35 | 15 | 6 | 8 |
| 106 | 211 | 27 | 12 | 3 | 4 |
| 114 | 37 | 11 | 5 | 0 | 0 |
| 119 | 66 | 20 | 10 | 1 | 2 |
| Total | 1,285 | 196 | 89 | 26 | 33 |

Five other shallow minutes lacked full follow-up. Of 476 flat
minutes, 59 led to a crossing within three minutes. Dropping any
date leaves 20–26 crossings with a flat first warning. Repeating at
100 m within ten minutes gave 1,278 eligible minutes, 12 too short,
624 warnings and 93 crossings. The first warning was flat for 15,
and at least one was flat for 46. On 061c the range at 3,600 s was
0.237 m. Crossings came at 3,697.0 and 3,741.7 s. This earlier
observation cannot settle what happened near the end of 061c.

## Does the motion record help?

For each suspected W02 release, use the last sample deeper than 30 m
in the full trace. Require its preceding 300 s to be entirely beyond
the flag. Use the first eligible shallow minute after that ascent.
Compare with earlier ascents on the same tag, using the first eligible
minute before a subsequent 30 m crossing per ascent. This retrospective
diagnostic deliberately looks beyond the forecast cutoff. It never
uses those samples as outcomes for the earlier minutes.

Compare the square root of summed variances of the three tag-frame
acceleration axes over the ascent window, pitch SD there and pressure
range in the 30 s before the shallow minute. The terminal value gets
one point for each earlier value it falls below, half for ties.
Only 061b, 090b and 119b qualified, with 8, 4 and 7 controls.
106a, 106b, 114b, 119a, 078a and 085a lacked a qualifying terminal
minute. All three measures ranked the terminal value lowest on each
qualifying tag, as did acceleration over the last 60 s. Every
date deletion leaves a tie. **No advantage over pressure** and only
three of five required tags. The comparison remains inconclusive.

On the separate disputed 061c episode, the acceleration measure
(0.01335 in source units) was below all six earlier controls, as
were pitch SD (0.598°) and the shorter acceleration measure.
The first pressure range exceeded all six. One episode, seven
decisions. These sensors share an instrument, and acceleration
contributes to pitch. Neither the flag nor these rankings verify
a release time.

## Which of the actual forecasts lost coverage?

[Additional plan after seeing the broader result](https://github.com/weals-theater/whales2human/commit/d3a98e00e28239207aab27db421cd3ae5a83efc1).
Reconstruct [#509's original minutes](https://github.com/Waland2/whales2human/blob/ec87e784771ac92645f314f6af04aee2b113fd36/experiments/shallow-search/plan.md)
using the other tag's depth and [Marques et al. search-click times](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales).
Use both directions, including the 5 s cutoff, at least eight
0.25–1.50 s gaps in 20 s, the shared-run veto and original clock
offsets. We also apply the development exclusion to the April replay
separately. These minutes overlap the first check.
No change to forecasts, thresholds or the scores in #509.

| Sample | Flat / all minutes | Flat with any later crossing | Positive minutes removed | Crossings affected | Lost every warning |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 17/68 | 11/17 | 4/23 | 2/12 | 1 |
| April replay | 40/66 | 40/40 | 4/11 | 3/6 | 1 |

- The 11 flat development minutes with later crossings lead to five
  distinct first crossings before the cutoff. The six others are on
  061c from 22,620 through 22,920 s. Its first disputed minute,
  **22,560 s**, survives the exclusion. The preceding 30 s span
  3.294 m, even though pressure varies little between the seven
  decision times. The ascent through 30 m ended at 22,434 s.
- On 078c at 14,065.1 s, both warnings (13,920 and 13,980 s)
  disappear. The influential crossing at 24,465.4 s loses 24,300
  and 24,360 s but keeps 24,420 s.
- April's 40 flat minutes lead to six distinct later crossings.
  On 091a at 21,141.6 s both warnings (21,000 and 21,060 s)
  disappear. The crossings at 23,966.9 and 26,898.3 s lose one
  warning each. A later crossing can lie beyond the forecast horizon.

A second implementation rebuilt both panels, using decimal click
times and a separate crossing search. It agreed on the counts,
affected crossings and rankings. This verifies the arithmetic on
the same recordings. The screen changes which dives contribute,
so the filtered forecast score cannot isolate the effect of a loose
tag. Lack of a later dive does not demonstrate release. A release
log or a second view of the attachment is needed before interpreting
these observations as behavior of a known recipient.
