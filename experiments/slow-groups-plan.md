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

[Made-up series](slow-groups-power.txt), 200 studies per row, with the pace, pauses and clicks per voice of the development week. The development week gave 28 usable voices in 84 files (29 after the repair), so about 8 per date are expected. A preferred size is each voice's own: 3 in most, 2 or 4 in some.

| Share of groups in one size | Clicks missed | Main rule passes | Read as one size |
| --- | --- | --- | --- |
| none | 0 | 3% | 1% |
| 10% | 0 | 51% | 20% |
| 20% | 0 | 100% | 91% |
| 20% | 10% | 76% | 44% |
| 30% | 10% | 99% | 92% |
| 30% | 20% | 56% | 43% |
| 30% | 10%, and 10% false | 72% | 43% |
| 50% | 10%, and 10% false | 99% | 99% |
| 20%, half the voices | 0 | 94% | 71% |

The smallest share found in at least 80% of studies is 20% with every click heard, and 30% with one in ten missed. With one in five missed, or with false clicks as well, 30% is not enough and 50% is.

## What we chose after looking

- The break of 1.2 beats and the score come from 14 July 2023 off New England, where the pattern was seen. The first score, a sum of squares, hung on one group of 14, so we changed it.
- After the first look at the development week in Norway: the least number of clicks went from 10 to 8, and the click finder was changed once, because it lost audible clicks in even trains.
- The window of the sure test went from 0.1 to 0.2 beats. At 0.1 regular fading was read as one size in 65% of made-up studies.
- **The development week does not show the pattern:** D +0.33, p .19, above 0 on 3 of 7 dates (+0.13, p .35, 2 dates before the [repair](#changes-before-scoring)). A null outcome is a real possibility.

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

**22 December 2026, later the same day, before any held-out sound was opened.** A second scorer was written from the words above alone. It did not reproduce our program: on 14 July D was +8.88 instead of +9.07, with other groups in 5 of 22 voices, and in planted studies the verdict differed in 29 of 210. In the development week its own click finder, guessed because the words gave none, met only 1,731 of our 12,734 slow clicks. The words left steps open. They are stated below as the program does them. No rule, number, file or reading changed.

One error was repaired. Values exactly on a limit were decided by floating-point rounding: a delay step of exactly 6 ms could be refused although the program describes its rule as "at most 6 ms", and 2.2 beats mostly counted as sure although 1.8 mostly did not. Times are now compared in whole samples (sound) and whole ticks of 1/80,000 s (groups). New self-tests put values on each limit.

- **It changes the development week.** Slow clicks differ in 20 of 84 files, because one refused click can start a new voice. D goes from +0.13 (p .3491, 28 voices, above 0 on 2 of 7 dates) to **+0.33 (p .1907, 29 voices, 3 of 7 dates)**. The sure test stays at +0.74 on 3 dates. The pattern is still not shown.
- 14 July keeps every group, D and p. One beat prints as 4.63 instead of 4.64, and 5 of its gaps move to the next column of the printed histogram.
- Three last digits of the [planting table](slow-groups-power.txt) change. One is in the table above: 30% of groups with 20% missed is read as one size in 43%, not 44%.
- A second program following the steps below agrees with the repaired one: the same slow clicks in all 84 development files, the same D and p, and the same verdict in 210 of 210 planted studies. Its writer had read our code, so a scorer written by someone who has not is still needed before the held-out part.

### Steps the text left open, now stated

**Sound to pulses**, each of the seven channels, 200 kHz brought to 16 kHz (`resample_poly` 2/25):

1. Band 0.8 to 4.5 kHz, Butterworth of order 3 run both ways, squared. *Energy* is its mean over 128 samples (8 ms), *fine energy* over 32 (2 ms).
2. Noise is the median of the energy, taken every 160 samples, over 301 such values (3 s).
3. A pulse is a sample whose energy is over 4 times the noise and the highest within 800 samples (50 ms) on both sides. The first 1,600 and last 2,400 samples of a file are not used.
4. Its time is the onset. From the highest fine energy within 160 samples of the pulse, go back at most 240 samples to the last value under a quarter of that height or under twice the noise, whichever limit is higher. The next sample is the onset, or the one 240 back if there is none. Its level is energy over noise in dB.
5. Its lowness is mean power at 0.7 to 3.5 kHz over that at 5 to 7.5 kHz, in dB. It uses 640 samples (Hann) from 16 before the onset, less the same window from 1,100 before, floor 1e-12.

**Pulses to voices**, for cluster A (channels 0, 1, 2) and cluster B (4, 5, 6) apart. Channel 3 is not used. The first channel is the reference. A and B are never joined, so one whale can be a voice in both.

6. A match is a reference pulse with one pulse on each other channel. Each of the three delays is at most distance / 1,470 m/s + 4 ms, and the horizontal slowness that fits the two delays, times 1,470 m/s, is at most 1.1. Its level is the lowest of the three.
7. Pulses are taken in time order, the matches of one pulse from loud to faint. A match can join a voice if the voice's last match is at most 60 s earlier and each of the two delays differs by at most 6 ms. If several can, the pulse goes to the voice with most matches so far, and on a tie to the first found. If none can, each of its matches starts a voice.
8. *Lone* sounds of a voice: drop a sound 0.6 s or less after the one before it, kept or not. Then drop each sound with two or more others under 2 s away that are stronger or at most 6 dB fainter, all judged at once. Then drop each sound with a stronger one under 2 s away (equal levels: the later one stays).
9. Voices are taken from most matches to fewest, ties in the order found. One is skipped if it has under 5 lone sounds or their median lowness is under 0 dB.
10. Filling: the delays of the lone matches are joined by straight lines and held flat outside them. Every reference pulse less than 30 s before the first or after the last lone match belongs to the voice if at least one other channel has a pulse within 10 ms of its delay. Step 8 is repeated on these, with levels of the reference channel. What stays are the slow clicks.
11. A voice is dropped if more than 30% of its slow clicks are in one voice already taken from the same cluster.

**Voice**

12. The beat: of the gaps over 2.5 s and under 8 s, at least 5 of them, take the median of those under 1.5 times the lower quartile (linear between neighbours). The 8 clicks are counted after step 11. With fewer than 5 such gaps there is no beat and the voice is left out.
13. The 40% rule counts gaps of at most 25 s. The limits belong to the rule: exactly a tenth of a beat, exactly 40%.

**Groups and trains**

14. A gap of exactly 1.2 beats stays in the group. A gap of exactly 25 s does not end a train.
15. The first group is left out only if its first click is under 1.2 beats after the start of the file, the last only if its last click is under 1.2 beats before the end.
16. Groups of one click are removed. A train counts only if it then has two or more groups and not all are pairs. Other trains enter neither the seen nor the expected count. A voice *can vary* if a train is left.

**Score and chance**

17. Equal pairs are counted across all trains of a voice, not only inside one train.
18. The clicks of a train's groups of two or more are dealt again among as many groups, at least two to each, every ordered way equally likely. The number of single clicks is thereby kept.
19. Expected value and SD (divided by the number of draws) come from the 9,999 deals of that date. A date with SD 0 or no voice that can vary is not counted. The same deals, turned into D, are averaged over dates for chance. p = (1 + deals with a mean at or above the seen mean) / 10,000, equality within 1e-9.
20. Seed 20261222 for each reported test, drawn in the order date, file, cluster A then B, voice in the order taken, train. The random numbers are numpy's `default_rng(seed).random((9999, m))`, m = clicks − groups − 1. The places of the k − 1 smallest in a row are the bars between k groups. The date is that in the file name.

**Sure test**

21. A pause of at most 25 s within 0.2 beats of 2, 3, … beats, limits included, is not sure. It ends the train, and the groups on both sides are left out. A pause over 25 s is sure. Steps 16 to 20 then run anew, so dates and voices can differ from the main test.

**Reading**

22. First "too few cases", then "not shown", then the sure test. "Best date" is the one with the highest D. The mean of the others must be above 0. Exactly 60% of dates passes, and D of exactly 0 is not above 0.
23. The 90% range is mean D ± 1.645 × SD (n − 1) / √n over dates. It is printed for three dates or more and decides nothing.
24. The level of a voice is the median level of its slow clicks on the reference channel. A run of dates is an unbroken row of calendar days.
