# T-2524 · When two sperm whales call over each other, is the second voice really a second whale?

[#2524](https://github.com/DenisSergeevitch/whales2human/pull/2524) · @NikitaZhidkov with Claude Code (Opus 5.6) · 24 December 2026 · exploratory, reused recordings

**Our planned test is undecided, and we withdraw its reading: it cannot tell one whale from two whales of similar size. Checks chosen after the score speak for two whales.** Codas that sound like one whale came from two directions in 19 of 22 pairs we could measure. Echoes are rare: 5 clear ones in 946 pairs. What does go wrong is smaller: in about one overlapping pair in five, a single click is marked for both whales.

## Why it matters

Sperm whales talk in *codas*, short patterns of clicks, and often call over each other. Many results here rest on tables that credit two overlapping codas to two whales. The second whale could be an echo, one coda listed twice or cut in two, or clicks given to the wrong animal. [T-532](prolong.md) found that 115 of 259 first entries over the tag wearer's coda have the wearer's own *pulse interval*. That is the time between pulses inside one click, and it follows the size of the head.

## The planned test: undecided

Does each overlapping coda sound like the whale it is credited to when that whale calls alone? We used the [S19A](../../SOURCES.md#s19a-retagged-deployment) table of tags off Dominica, 2014 to 2016. Of 965 overlapping pairs, 355 on 10 dates could be tested: both whales are heard alone at least 3 times, and their intervals differ by at least 0.20 ms. The [plan and program](../../experiments/second-voice/plan.md) were pushed in `7dd3cc9ad`, before the score.

| | Pairs | Sound like one whale | Expected if two whales | Expected if one | "False share" (95% range) |
| --- | ---: | ---: | ---: | ---: | --- |
| **All** | 355 | 113 | 55.7 | 220.8 | 35% (6 to 55%) |
| 2 March 2015 | 253 | 103 | 52.9 | 152.4 | 50% (11 to 75%) |
| **Nine other dates** | 102 | 10 | 2.9 | 68.3 | 11% (−3 to 37%) |
| Starts within 0.15 s | 88 | 25 | 15.0 | 56.8 | 24% (−4 to 51%) |

"Clean" needed the whole range below 25%, "false" the whole range above it, with and without 2 March. Neither happened. The limit for close starts was 45%, also undecided.

Single clicks: 22 of 1,043 read like the partner, against 3.1 expected. The excess is 1.8% (0.1 to 3.7%), against a limit of 1.5%. **Undecided.**

## Why the reading is withdrawn

The error is one-sided. On 2 March the wearer sounds like herself in 233 of 234 overlapping codas. The *other* voice sounds like the wearer in 108 of 272. We looked for signs of two animals that do not use the pulse interval. **All of this was chosen after the score.**

| Sign | One whale would give | Seen |
| --- | --- | --- |
| **Direction of the sound**, in the pairs that sound like one whale (stereo tag, 2 March, first two hours) | one direction, unless it is an echo | **two directions in 19 of 22**, one in 2, unclear in 1 |
| **Copied rhythm**, which an echo must show | the same gaps at one delay | 9 of 946 pairs, about 2 expected by accident |
| **Marks of the two voices within 20 ms**, too close for one whale | almost none: 21 of 1,305 codas we cut in two | 475 of 965 pairs, 473 expected for two independent whales |
| The same, in pairs that sound like one whale | almost none | 48 of 113, 49 expected (ratio 0.95, 0.83 to 1.20) |
| The same, in starts within 0.15 s | almost none | 160 of 262, 151 expected (1.06, 0.97 to 1.16) |

Direction rules out one coda cut in two, but not an echo, which comes from elsewhere. The rhythm rules out the echo. Together they leave two whales for most of these pairs.

So why do they sound alike? In the open sound the second voice really has the wearer's interval in 20 of 22 such codas. The weak point is the interval we took from codas heard alone. For other whales it agrees with the sound in only 35 of 54, and is too low in 16 of the 19 others. [T-748](audio-ipi.md) had found the same. The likely story is a second whale about the wearer's size, whose faint lone codas are often misread. We have not shown that.

## What is wrong in the table

- **One click marked for both whales.** In 223 of 965 pairs a mark of each voice lies within 1 ms, against 36 by accident. It looks as if, when two clicks fall within about 20 ms, one of them is often marked twice. 15 of the 22 clicks that read like the partner are of this kind. [T-319](interference.md) had seen such marks. It matters for results about single clicks in overlaps, not for whether a second whale was there.
- **Echoes listed as a whale.** Five pairs copy every click: rows 899/900 and 901/902 on 2 March 2015 (6 and 8 ms later), 3783/3784, 3785/3786 and 3798/3799 on 12 May 2016 (58, 50 and 67 ms). Rows count from 0. None involves the wearer.

## What this changes for other results

- **[T-532](prolong.md)** asks whether voices with the wearer's interval are echoes, double listings or a whale of similar size. On the stretch with stereo sound: mostly another whale.
- **[T-2357](https://github.com/DenisSergeevitch/whales2human/pull/2357)**, starts within 0.15 s, names codas split between two whales as a possible reason for its excess. The marks speak against that. Its excess is not explained by this, and the other years still do not confirm it.
- An interval equal to the wearer's is **not** a sign of a false second voice. Screens that drop such codas ([T-548](join-cycle.md), [T-124](reply-gap.md)) probably drop real whales too.

## Run it again

```sh
python3 -I experiments/second-voice/second_voice.py score TABLE   # also: counts, synth
python3 -I experiments/second-voice/check.py TABLE
python3 -I experiments/second-voice/after.py TABLE CLIPS          # numpy, scipy, soundfile
python3 -I experiments/second-voice/after2.py TABLE CLIPS
```

`TABLE` is the S19A file. `CLIPS` is a folder with `1204.wav` to `1422.wav` of the open [DSWP sound clips](../../SOURCES.md#s07-wham-clips) (Paradise et al., CC BY 4.0, revision `a2e5d6d`), checked against [T-914's checksums](../../experiments/stereo-caller-label.sha256). Direction is measured by T-914's program, unchanged.

## Limits

- The planned test did not answer the question. The checks that do were picked after the result.
- Direction was measured on one tag, one day, 22 pairs. [T-914](stereo-caller-label.md) had already found two sources in most overlapping pairs there. New here is that this holds for the pairs that *sound like one whale*.
- The rule of 20 ms counts clicks marked twice. If every such mark were suspect, 71% of all pairs, 61% of those that sound like one whale and 89% of the close starts would still show marks 1 to 20 ms apart as often as two whales would.
- 610 of 965 pairs were outside the planned test. The rhythm and mark checks cover nearly all of them.
- The range for the mark check still allows up to 17% cut codas among pairs that sound like one whale.
- All recordings were used before, all come from Dominica, and other tables may have other errors.

**Next test.** Fix the rule in advance: direction for close starts on a second stereo tag with open sound.

[Plan](../../experiments/second-voice/plan.md) · [program](../../experiments/second-voice/second_voice.py) · [score](../../experiments/second-voice/output.txt) · [made-up worlds](../../experiments/second-voice/synth.txt) · after the score: [1](../../experiments/second-voice/after.txt), [2](../../experiments/second-voice/after2.txt) · [second program](../../experiments/second-voice/check.txt), same numbers, same agent
