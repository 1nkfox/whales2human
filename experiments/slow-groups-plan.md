# Plan: do slow clicks come in groups of one size?

Frozen before any held-out sound was opened. [Question, development and literature](../theories/current/slow-groups.md). Nothing here is a result.

**Prediction.** Within one whale's train of slow clicks, groups between longer pauses are equal in size more often than when the same gaps come in random order.

## Rule

- **Voice:** one direction in one ten-minute file, at least 8 slow clicks. At least 40% of its gaps up to 25 s lie within a tenth of its usual gap, the *beat*.
- **Group:** clicks with gaps of at most **1.2 beats**. A train ends at a gap over 25 s. Groups cut by the start or end of the file are left out.
- **Score:** pairs of groups of equal size within a voice. Single clicks are left out, because a lost or false click makes them most easily.
- **Chance:** in each train the same clicks are dealt at random among the same number of groups. This is a renewal process with the same gaps.
- **Unit:** the date. D is (seen − expected) / SD over all voices of a date. The test is the mean D against 9,999 random deals, one-sided.

Code: [rule and score](slow_groups.py), [sound to clicks](slow_groups_sound.py), [scorer](slow_groups_score.py).

## Recordings

[S09](../SOURCES.md#s09-whalesonic) bottom recorders, northern Norway. [The list](slow-groups-files.csv) gives every file and its SHA-256.

| Part | Dates | Files |
| --- | --- | --- |
| Development, opened | 16 to 22 December 2023 | 84, one every two hours |
| Held out | 29 dates in 8 runs, 21 November 2023 to 10 January 2024 | 696, the file at minute 50 of every hour |

- Dropped: 6 dates within three days of development, and 10 that we or an earlier page here had opened for slow clicks or bottom sound.
- **Not untouched by others.** #29, #68, #85, #87, #1030, #1064, #1469 and #1624 used S09 for usual clicks, some on these dates. The minute-50 files avoid the list of #1064. [#1439](https://github.com/DenisSergeevitch/whales2human/pull/1439) studied slow-click bouts on other dates and did not ask about group size.
- Neighbouring dates may hold the same whale. The test by 8 runs of dates is reported beside the main one.

## Reading, fixed now

The *sure* test repeats the score using only pauses that a lost click of an even series cannot make. A pause within 0.2 beats of 2, 3, … beats is not sure.

| Outcome | Rule | Reading |
| --- | --- | --- |
| Too few cases | under 12 dates with a voice that can vary | no verdict |
| Not shown | p over .05, or D above 0 on under 60% of dates, or the mean falls to 0 without the best date | no common size shown. The 90% range of D says how large a share is still possible. This is not proof of random grouping |
| Equal sizes, fading not excluded | main rule passes, sure test has p over .05 or under 6 dates | the pattern may be made by regular loss of clicks |
| One preferred size | main rule passes, sure p at most .05 on at least 6 dates | grouping by size in this collection, whales not identified |

Only this p counts. Also reported, without a verdict: groups of three alone, voices of 12 dB or more, recorders A and B apart, breaks at 1.1, 1.3 and 1.5 beats, runs of dates.

## Rival explanations

- **Lost clicks at random.** Made-up even series with 35% lost pass in 2% of studies.
- **Regular fading**, such as a head turning every three or four clicks. This always passes the main rule. It is read as one size in 0 of 200 studies, thanks to the sure test.
- **An unsteady clock** gives alternating long and short gaps, hence fewer single clicks. Chance keeps their number. It passes in 1%.
- **Two whales in one direction** would mix trains and hide a pattern, or break the steady beat.

## Can the test see it?

[Made-up series](slow-groups-power.txt), 200 studies per row, with the pace, pauses and clicks per voice of the development week. The development week gave 28 usable voices in 84 files, so about 8 per date are expected. A preferred size is each voice's own: 3 in most, 2 or 4 in some.

| Share of groups in one size | Clicks missed | Main rule passes | Read as one size |
| --- | --- | --- | --- |
| none | 0 | 3% | 1% |
| 10% | 0 | 51% | 20% |
| 20% | 0 | 100% | 91% |
| 20% | 10% | 76% | 44% |
| 30% | 10% | 99% | 92% |
| 30% | 20% | 56% | 44% |
| 30% | 10%, and 10% false | 72% | 43% |
| 50% | 10%, and 10% false | 99% | 99% |
| 20%, half the voices | 0 | 94% | 71% |

The smallest share found in at least 80% of studies is 20% with every click heard, and 30% with one in ten missed. With one in five missed, or with false clicks as well, 30% is not enough and 50% is.

## What we chose after looking

- The break of 1.2 beats and the score come from 14 July 2023 off New England, where the pattern was seen. The first score, a sum of squares, hung on one group of 14, so we changed it.
- After the first look at the development week in Norway: the least number of clicks went from 10 to 8, and the click finder was changed once, because it lost audible clicks in even trains.
- The window of the sure test went from 0.1 to 0.2 beats. At 0.1 regular fading was read as one size in 65% of made-up studies.
- **The development week does not show the pattern:** D +0.13, p .35, above 0 on 2 of 7 dates. A null outcome is a real possibility.

## Known limits

- In even stretches some pauses of two beats still hide an audible click: 16 of 56 empty places hold a pulse from the right direction, against 5 of 56 at a moment where none is due. Faint clicks are not counted at all.
- A direction is not a whale. One whale may be counted on several dates.
- "Slow click" rests on pace, low pitch and direction. No tag confirms the caller.

## Run

```sh
python3 experiments/slow_groups.py && python3 experiments/slow_groups_sound.py     # self-tests
python3 experiments/slow_groups_aeon.py                                            # 14 July 2023
python3 experiments/slow_groups_power.py 200 3 | diff - experiments/slow-groups-power.txt
E=experiments; L=$E/slow-groups-files.csv
python3 $E/slow_groups_sound.py $L dev DEV 3 && python3 $E/slow_groups_score.py DEV $L --dev
python3 $E/slow_groups_sound.py $L held HELD 6 && python3 $E/slow_groups_score.py HELD $L     # once, after this plan is public
```

Needs numpy, scipy, `curl` and `flac`. The held-out part fetches about 215 GB, one file at a time. The scorer stops if a table is missing.

## Changes before scoring

**22 December 2026, before any held-out sound was opened.** A guard against broken downloads was added. No rule, number, threshold or file of the plan changed.

- Before, a file that failed to download was only printed and the scan ended without an error. The scorer looked for missing tables, but not whether a table was whole or came from the listed recording.
- Now the scan ends with an error if any file fails. Run it again and it fetches only what is missing. Each table carries the SHA-256 of its recording.
- The scorer stops unless its list is [slow-groups-files.csv](slow-groups-files.csv) and every listed file has a table made from the recording with the listed SHA-256.
- The self-test of `slow_groups_sound.py` breaks a download on purpose and checks both refusals, without network. It needs `flac`.
- The development week, fetched again with the new program, gives the same 84 tables and the same score. A folder with 6 of its 84 tables is refused.
