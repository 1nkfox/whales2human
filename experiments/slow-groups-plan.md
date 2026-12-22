# Plan: do slow clicks come in groups of one size?

Frozen before any held-out sound was opened. [Question, development and literature](../theories/current/slow-groups.md). Nothing here is a result.

**Prediction.** Within one whale's train of slow clicks, groups between longer pauses are equal in size more often than when the same gaps come in random order.

## Rule

- **Voice:** one direction in one ten-minute file, at least 8 slow clicks. At least 40% of its gaps up to 25 s lie within a tenth of its usual gap, the *beat*.
- **Group:** clicks with gaps of at most **1.2 beats**. A train ends at a gap over 25 s. Groups cut by the start or end of the file are left out.
- **Score:** pairs of groups of equal size within a voice. Single clicks are left out, because a lost or false click makes them most easily.
- **Chance:** in each train the same clicks are dealt at random among the same number of groups. This is a renewal process with the same gaps.
- **Unit:** the date. The claim rests on dates: at least 12, not one that is rich in clicks. D is (seen − expected) / SD over all voices of a date. The test is the mean D against 9,999 random deals, one-sided.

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

**The rule over dates**, the same for both tests: at least 12 dates with a voice that can vary, p at most .05, D above 0 on at least 60% of them, and a mean above 0 without the best date.

| Outcome | Rule | Reading |
| --- | --- | --- |
| Too few cases | the main test has under 12 dates | no verdict |
| Not shown | the main test fails the rule | no common size shown. The 90% range of D says how large a share is still possible. This is not proof of random grouping |
| Equal sizes, but fading or a few dates may make them | the main test meets the rule, the sure test does not | inconclusive: regular loss of clicks, or a few dates, may make the pattern |
| One preferred size | both tests meet the rule | grouping by size across dates in this collection, whales not identified |

Only this verdict counts. Also reported, without a verdict: groups of three alone, voices of 12 dB or more, recorders A and B apart, breaks at 1.1, 1.3 and 1.5 beats, runs of dates.

## Rival explanations

- **Lost clicks at random.** Made-up even series with 35% lost pass in 2% of studies.
- **Regular fading**, such as a head turning every three or four clicks. This always passes the main rule. It is read as one size in 0 of 200 studies, thanks to the sure test.
- **An unsteady clock** gives alternating long and short gaps, hence fewer single clicks. Chance keeps their number. It passes in 1%.
- **Two whales in one direction** would mix trains and hide a pattern, or break the steady beat.

## Can the test see it?

[Made-up series](slow-groups-power.txt), 200 studies per row, with the pace, pauses and clicks per voice of the development week. The development week gave 28 usable voices in 84 files (29 after the repair), so about 8 per date are expected. A preferred size is each voice's own: 3 in most, 2 or 4 in some.

| Share of groups in one size | Clicks missed | Main test passes | Read as one size | Before the change of rule |
| --- | --- | --- | --- | --- |
| none | 0 | 3% | 0% | 1% |
| 10% | 0 | 51% | 6% | 20% |
| 20% | 0 | 100% | 67% | 91% |
| 30% | 0 | 100% | 99% | 100% |
| 20% | 10% | 76% | 25% | 44% |
| 30% | 10% | 99% | 74% | 92% |
| 40% | 10% | 100% | 94% | 100% |
| 30% | 20% | 56% | 31% | 43% |
| 40% | 20% | 93% | 69% | 87% |
| 50% | 20% | 100% | 93% | 98% |
| 30% | 10%, and 10% false | 72% | 27% | 43% |
| 40% | 10%, and 10% false | 97% | 65% | 88% |
| 50% | 10%, and 10% false | 99% | 87% | 99% |
| 30%, half the voices | 0 | 100% | 74% | 98% |
| 40%, half the voices | 0 | 100% | 97% | 100% |

**The smallest share found in at least 80% of studies**, of the shares tried, is 30% with every click heard, 40% with one in ten missed, and 50% with one in five missed or with false clicks as well. A 20% share would mostly be read as inconclusive.

**Is that enough?** For a pattern as strong as on 14 July 2023, yes. A made-up date with as many voices reaches that day's D and sure D at a share of about 30% with every click heard, or 50 to 60% with one in ten missed. For a weaker habit, no.

**One rich date.** The other 28 or fewer dates hold voices with regular fading and voices with random groups, so the main test always passes.

| Dates with a real preferred size | Voices on each | Read as one size | Before the change of rule |
| --- | --- | --- | --- |
| 0 | | 0 to 1% | 1 to 8% |
| 1 | 8 | 0 to 3% | 35 to 40% |
| 1 | 24 | 0 to 3% | 60 to 80% |
| 1 | 48 | 0 to 3% | 69 to 95% |
| 2 | 24 | 0 to 7% | 86 to 100% |
| 3 | 24 | 1 to 10% | 94 to 100% |

The ranges run over one to four random voices in eight, 200 studies each. Every study has its own background.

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
python3 experiments/slow_groups_power.py 200 6 | diff - experiments/slow-groups-power.txt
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

**22 December 2026, later the same day, before any held-out sound was opened.** A second scorer was written from the words above alone. It did not reproduce our program: on 14 July D was +8.88 instead of +9.07, with other groups in 5 of 22 voices, and in planted studies the verdict differed in 29 of 210. In the development week its own click finder, guessed because the words gave none, met only 1,731 of our 12,734 slow clicks. The words left steps open. They are stated below as the program does them (steps 4, 5, 6, 15 and 24 were made exact on 23 December). No rule, number, file or reading changed.

One error was repaired. Values exactly on a limit were decided by floating-point rounding: a delay step of exactly 6 ms could be refused although the program describes its rule as "at most 6 ms", and 2.2 beats mostly counted as sure although 1.8 mostly did not. Times are now compared in whole samples (sound) and whole ticks of 1/80,000 s (groups). New self-tests put values on each limit.

- **It changes the development week.** Slow clicks differ in 20 of 84 files, because one refused click can start a new voice. D goes from +0.13 (p .3491, 28 voices, above 0 on 2 of 7 dates) to **+0.33 (p .1907, 29 voices, 3 of 7 dates)**. The sure test stays at +0.74 on 3 dates. The pattern is still not shown.
- 14 July keeps every group, D and p. One beat prints as 4.63 instead of 4.64, and 5 of its gaps move to the next column of the printed histogram.
- Three last digits of the [planting table](slow-groups-power.txt) change. One is in the table above: 30% of groups with 20% missed is read as one size in 43%, not 44%.
- A second program following the steps below agrees with the repaired one: the same slow clicks in all 84 development files, the same D and p, and the same verdict in 210 of 210 planted studies. Its writer had read our code, so a scorer written by someone who has not is still needed before the held-out part.

**23 December 2026, before any held-out sound was opened. The reading rule changed**, because of the [review](https://github.com/DenisSergeevitch/whales2human/pull/1681#pullrequestreview-6467996770) by @RenatBogdanov.

- **The fault.** "One preferred size" asked the sure test for p at most .05 and six dates *with a case*. It did not ask those dates to agree. In made-up studies one rich date earned that reading in 35 to 95% of cases.
- **The change.** The sure test must now meet the whole rule over dates, as the main test does: 12 dates, p, 60% above 0, and a mean above 0 without the best date. If it does not, the reading is inconclusive. That outcome has a new name.
- **How we chose.** We compared rules on made-up studies only, first by false readings, then by power (400 studies a row, not in the table). The two checks named in the review work when about 18 dates have a sure case. With 6 to 8 such dates they still pass one strong date in 5%, two in 15% and three in 31%. The minimum of 12 dates closes most of this and costs no power, except up to 1 point with one click in five missed. A p that must hold without the best date keeps more power, but passes two strong dates in 40 to 60% of studies once 12 dates have a case, so we did not take it.
- **The cost.** The smallest share found in 80% of studies goes from 20% to 30% with every click heard. With one in ten missed it goes from 30% to 40%.
- **What is left.** Three rich dates among 29 can still pass, in up to 10% of made-up studies. In the development week 3 of 7 dates had a sure case. At that rate about 12 of 29 dates would have one, just the minimum, though the held-out part has twice as many files a date. A real pattern may end as inconclusive.
- **Checks.** The self-test of `slow_groups.py` holds a study where one date carries the sure p. It fails the strongest reading, and the same groups on most dates pass it.
- **Development data before and after:** the same in every number and in the verdict. The Norway week gives D +0.33 (p .1907, 7 dates), sure +0.74 (p .1385, 3 dates), "too few cases". 14 July gives D +9.1 and sure +6.4.

**The same day, words only.** A second reader, who had not read our program, scored from the steps below. All 210 planted verdicts agreed, but the development week did not: 12,057 slow clicks against 12,818, D +0.40 against +0.33. Steps 4, 5, 15 and 24 left something open, and the three limits of step 6 were easy to misread. They are now exact. With them that reader's own program gives the same clicks in all 84 files, D +0.33 and p .1907, and D +9.07 on 14 July. No number or file changed by this. That reader has now seen our program, so the new words are not yet tested by a fresh one.

**Later, words only, nothing scored.** A third scorer, new to the program, matched everything that is read: the Norway week with D +0.33, p .1907 and 29 voices, 14 July with D +9.07, and 70 of 70 planted verdicts. It found 12,820 slow clicks against 12,818, with 19 of 84 files differing, because step 2 did not say what the noise is between its points. It now does. The program, every number and every file are unchanged.

### Steps the text left open, now stated

**Sound to pulses**, each of the seven channels, 200 kHz brought to 16 kHz (`resample_poly` 2/25):

1. Band 0.8 to 4.5 kHz, Butterworth of order 3 run both ways, squared. *Energy* is its mean over 128 samples (8 ms), *fine energy* over 32 (2 ms).
2. Noise is the median of the energy, taken every 160 samples, over 301 such values (3 s). Each value holds for the 160 samples that start at its own; the row is mirrored at both ends for the median, the end value itself repeated (… c b a a b c …).
3. A pulse is a sample whose energy is over 4 times the noise and the highest within 800 samples (50 ms) on both sides. The first 1,600 and last 2,400 samples of a file are not used.
4. Its time is the onset. Find the *peak*, the highest fine energy within 160 samples of the pulse. The limit is a quarter of the fine energy at the peak or twice the noise **at the peak** (not at the pulse), whichever is higher. From the peak go back at most 240 samples to the last fine energy under the limit. The next sample is the onset, or the one 240 back if there is none. Its level is energy over noise in dB.
5. Its lowness compares two spectra of 640 samples (Hann, `numpy.hanning`), one starting 16 samples before the onset, one, the noise, starting 1,100 before. **In every frequency bin** (25 Hz apart) the power of the second is subtracted from the first, and a result under 1e-12 is set to 1e-12. Only then is the mean taken over the bins above 700 and below 3,500 Hz, and over those above 5,000 and below 7,500 Hz. **The four edge bins are left out.** Lowness is the first mean over the second, in dB.

**Pulses to voices**, for cluster A (channels 0, 1, 2) and cluster B (4, 5, 6) apart. Channel 3 is not used. The first channel is the reference. A and B are never joined, so one whale can be a voice in both.

6. A match is a reference pulse with one pulse on each other channel. There are **three limits on delays**, one for each pair of channels: reference to second, reference to third, and **second to third**. Each delay, without its sign, is at most the distance of that pair / 1,470 m/s + 4 ms. Also the horizontal slowness that fits the two delays from the reference, times 1,470 m/s, is at most 1.1. Its level is the lowest of the three.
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
15. The first group is left out only if its first click is under 1.2 beats after the start of the file, the last only if its last click is under 1.2 beats before the end. The length of a file is its number of samples over its sampling rate: about 600 s in S09, where each table carries it as `seconds`, and 533 s for the 17 files of 14 July 2023 (532.996 s in their FLAC headers, which gives the same groups).
16. Groups of one click are removed. A train counts only if it then has two or more groups and not all are pairs. Other trains enter neither the seen nor the expected count. A voice *can vary* if a train is left.

**Score and chance**

17. Equal pairs are counted across all trains of a voice, not only inside one train.
18. The clicks of a train's groups of two or more are dealt again among as many groups, at least two to each, every ordered way equally likely. The number of single clicks is thereby kept.
19. Expected value and SD (divided by the number of draws) come from the 9,999 deals of that date. A date with SD 0 or no voice that can vary is not counted. The same deals, turned into D, are averaged over dates for chance. p = (1 + deals with a mean at or above the seen mean) / 10,000, equality within 1e-9.
20. Seed 20261222 for each reported test, drawn in the order date, file, cluster A then B, voice in the order taken, train. The random numbers are numpy's `default_rng(seed).random((9999, m))`, m = clicks − groups − 1. The places of the k − 1 smallest in a row are the bars between k groups. The date is that in the file name.

**Sure test**

21. A pause of at most 25 s within 0.2 beats of 2, 3, … beats, limits included, is not sure. It ends the train, and the groups on both sides are left out. A pause over 25 s is sure. Steps 16 to 20 then run anew, so dates and voices can differ from the main test.

**Reading**

22. First "too few cases", then "not shown", then the sure test. "Best date" is the one with the highest D. The mean of the others must be above 0. Exactly 60% of dates passes, and D of exactly 0 is not above 0. The sure test counts its own dates, its own 60% and its own best date.
23. The 90% range is mean D ± 1.645 × SD (n − 1) / √n over dates. It is printed for three dates or more and decides nothing.
24. "Groups of three alone" replaces the score of step 17 by the **number of groups of three** in a voice, not the number of equal pairs among them. Everything else is as in the main test.
25. The level of a voice is the median level of its slow clicks on the reference channel. A run of dates is an unbroken row of calendar days.
