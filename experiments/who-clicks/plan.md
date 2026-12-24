# Plan: can we tell which male sperm whale is clicking, and does another leave with him?

Owner @gulldan. Agent: Claude. Committed before any sound of the 38 test nights was turned into a voice, a direction or a score.
What had been seen by then is under [Already seen](#already-seen).

Every test here on what a listener does next needs to know who clicked. That is still disputed in our own work. Labels taken from the clicks cannot
settle it, because the clicks are what is in doubt ([T-1950](../caller-truth-screen.md) found no open collection of codas with callers known in another way).

A sperm whale's click is a row of pulses. The time between them grows with the whale's head. We call it his **voice**.
Off northern Norway seven hydrophones lay on the sea floor for 52 days of winter. The moment a click reaches each of them gives the
**direction** it came from. The direction uses only arrival times. The voice uses only the sound inside the click. So one can check the other. Only males live this far north.

## The test in short

Two groups of three hydrophones lie 4 km apart, a deep one between them. We take the minutes in which two or more males are heard at one group.

| Question | What we count | By chance | Passes if |
| --- | --- | --- | --- |
| **1. Far ears.** Does the voice belong to the whale? | The same clicks also reach a hydrophone kilometres away, where we measure the voice again. Is it nearer to this male's voice than to the other's? | Half | At least 80% right, lower end of the 95% interval at least 65%, 40 cases on 8 nights |
| **2. Found again.** Does it still tell him after some minutes? | One to three minutes later a whale clicks from the direction of one of the two. Is its voice nearer to his? | Half. Also his pace and his loudness | At least 75% right, lower end at least 60%, and better than both pace and loudness (95% intervals above zero) |
| **3. Not an echo.** | The spacing at a shallow and at a deeper hydrophone, for the same clicks | An echo from the surface comes later in proportion to the depth, 1.45 to 6.8 times | All eight ratios between .98 and 1.02 |
| **4. The same males stay.** | Do voices of nights 1 to 7 apart agree more often than voices of nights 14 or more apart? | The nights in random order | More often, one-sided p ≤ .05 |
| **5. They leave together.** | Two males heard at once. Do both fall silent for good within ten minutes of each other? | Males of different nights at the same hour | Two-sided p ≤ .05, and still so without the night that adds most |

- **"The voice tells which male clicks" needs 1, 2 and 3.** Too few cases in 1 means undecided.
- **4 and 5 are two further questions** and are reported whatever they say. 5 is the one about a listener: does the end of one male's clicks foretell another's next move? A pass
  would be a link in time. Food that moves away or a disturbance could end both, and nothing here can rule that out.
- **Unit.** Nights. A pair of males is counted many times in a night, so every interval draws whole nights, and we also give the share if each pair of males counts once.
- Two males of one size cannot be told apart. Questions 1 and 2 are scored on males whose voices differ by .1 ms or more. Closer pairs are counted beside them.

## Nearest work, shared recordings, and what would tell the explanations apart

**The closest result is [T-2110](../../theories/current/s09-wideband-hear.md).** It used other hydrophones of the same expedition, on drifting buoys. Single clicks of one male stopped being recognisable within 20 to 60 seconds,
and the pulse spacing of single clicks was among the weakest signs. We add up the clicks of a whole minute instead. The same males may be in both, 13 of its 19 dates touch our nights.

| Neighbour | What it found | What is different here |
| --- | --- | --- |
| [T-1940](../../theories/current/cross-view-callers.md) | Two tags give one coda the same caller, but that could not settle who called | Truth from arrival times, hunting clicks, wild males without tags |
| [T-1857](../adeon-spacing/README.md), [T-2222](../../theories/current/adeon-wideband-ipi.md) | In the Atlantic two recorders agree on the spacing, and it repeats within 21 minutes | There nobody asked which of two whales was heard |
| [T-1435](../../theories/current/adeon-click-attribution.md), [T-1858](../../theories/current/adeon-timescale-decay.md) | Loudness tells two whales apart for less than a minute | Loudness and pace are the rivals of question 2 |
| [T-834](../../theories/current/path-profile.md), [T-202](../../theories/failed/sensor-shape.md) | On this array the shape of a click links two recordings of one event, on one to two dates | One number that should last, not a match of two copies |
| [T-2069](../../theories/failed/start-stop.md) | Hunting whales do not start or stop clicking together, to within 3 in 100 | That is about dives. Question 5 is about leaving for 45 minutes or more, by voice |

**Shared recordings.** Of our 1,824 test files, 42 were opened by [#1064](https://github.com/DenisSergeevitch/whales2human/pull/1064) and 68 by [T-1045](../../theories/current/missed-click.md), T-834 and [#70](https://github.com/DenisSergeevitch/whales2human/pull/70),
106 in all, for the pace of clicks. [T-1681](../../theories/current/slow-groups.md) keeps 214 of them unopened to count slow clicks. We count none: trains slower than 2.5 s are dropped. No earlier work here measured a pulse spacing on this array.

**What would tell the explanations apart**

| If the spacing really is | then |
| --- | --- |
| made in the whale's head | it is the same at every hydrophone and stays with the whale |
| an echo from the surface | it is 1.5 to 7 times longer at the deeper hydrophones (question 3) |
| made on the way, by the ground near a hydrophone | the far hydrophones do not repeat it (question 1). Question 2 alone would be fooled, because the way stays the same |
| no better than simple signs | pace or loudness finds him as often (question 2) |

## Nights

Files of ten minutes from [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic), `BottomHydrophones/flac`. A night is 20:00 to 04:00 UTC, 48 files, named after its evening.

| Part | Nights | Files |
| --- | --- | ---: |
| Development, seen | 17 to 27 December 2023, with half a night on each side | 576 |
| **Test** | **21 November to 15 December 2023 and 29 December 2023 to 10 January 2024: 38 nights** | **1,824** |
| Never used | 16 December from 20:00 and 29 December to 04:00, halves of nights shared with development. 21 November to 04:00 and 11 January from 20:00, half nights | 96 |

The split by calendar date was fixed before any click was counted. Eight hours a night is what could be fetched. [files.txt](files.txt) names the test files.
The same males may click on development and on test nights. That does no harm to questions 1 to 3, where nothing about a male is learned. Question 4 uses test nights only.

## What the development nights gave

[Output](development.txt) from [this table](development.csv.gz), 12 dates. These numbers chose the rules, so they prove nothing.

| Question | Development |
| --- | --- |
| 1 | 46 of 49 right (94%), six nights. Closer voices 5 of 10 |
| 2 | Voice 106 of 118 (90%), pace 64%, loudness 75%, eight nights |
| 3 | Ratios .998 to 1.001 |
| 4 | Cannot be scored, no nights 14 apart. Agreement 1.4 times the usual one night apart, 1.1 times 8 to 13 nights apart |
| 5 | 3 of 25 (12%) against 5 of 107 (5%), p = .37. Two of the three on one night |

- **Made-up males.** [planted.py](planted.py) puts three males with known voices and places, surface echoes and stray clicks through the program. It finds all 60 trains, voices within .01 ms and directions within a degree.
- **A net moved hydrophone B3** by about 80 m. Its place is measured only from 11 December 10:00 UTC on. For earlier nights we use that place too, so directions at group B are somewhat wrong there, but wrong in the same way every minute. Moving B3 by 80 m
  to any of four sides on development nights left question 1 at 91 to 94% and question 2 at 88 to 90%.
- **What question 4 can see** ([power.py](power.py), 200 made-up seasons per line, 12 males around at a time). If males stay 5 or 12 days on average and are heard on 45% of nights, it passes in all of them. Heard on 20% of nights, in 94%. If every night brings strangers, in 4%.
  Photographs give a mean stay of 11 to 13 days in winter off Andøya, about 200 km away ([Morange et al. 2024](https://doi.org/10.1111/mms.13219)).
- **What question 5 can see.** With 80 pairs and a usual share of 5%, a true share of 15% would be found in 83% of runs, 10% in 46%. With a usual share of 8% it is 53% and 9%. So only a strong habit would show.

## Exact rules

**Clicks** ([clicks.py](clicks.py)). Seven channels: A1, A2, A3, C, B1, B2, B3.

1. Average pairs of samples from 200 to 100 kHz, and again to 50 kHz. At 50 kHz pass 2 to 18 kHz (Butterworth, order 4, forward only). Square it and take the running mean over 100 samples (2 ms). Keep every fifth value.
2. In every block of 10 s a click is a peak of at least the block's median plus 8 median absolute deviations, 30 ms or more from a higher peak. Its time is the largest running mean within 5 samples of the peak.
   Its level is that value in dB, and the noise is the block's median in dB.
3. A click 18 dB or more above the noise gets a **cut**: 1,600 samples at 100 kHz, unfiltered, from 2 ms before the click, mean removed. No cut within 14 ms of the end of a block.
4. File start from its name (UTC). The archive corrects each recorder's clock by a smooth curve. We add what that curve leaves over at the recorder's own clock checks, on a straight line between checks, taken at the middle of the file.

**Trains** ([voices.py](voices.py)). Minutes from the start of each file. Group A is A1, A2, A3 and group B is B1, B2, B3.

5. *Delay curve* between the clicks t of one hydrophone and u of another. Take all pairs with |u − t| up to the distance / 1465 m/s + 4 ms (B3 before 11 December 10:00 UTC: 60 ms more). For slopes from −4 to 4 ms/s in steps of 1 ms per minute, count the delays in bins of 1 ms
   that start 240 ms below the smallest delay allowed. Take the fullest two neighbouring bins over all slopes, the first if several are equal. Fit three times by least squares to the pairs within 2, 1 and 1 ms of the curve: a parabola if more than 12 pairs spread over more than 30 s, a line otherwise.
   Each click t then gets the u nearest to the curve, if within 1 ms. The delay is read at the middle of the minute, or at the nearest matched click if they all lie on one side.
   Fewer pairs than needed at any step: no curve.
6. From the clicks of the group's first hydrophone find a curve to the second (15 needed), and from the matched ones a curve to the third (15 needed). Clicks matched on both form a **train**. Take them out and repeat, at most eight times. If the second curve fails, take out the clicks
   matched on the first and go on. If the first fails, stop.
7. A train is a hunting sperm whale if fewer than 10% of its gaps are under 0.3 s and the median gap is between 0.35 and 2.5 s. Others are dropped, and so are their clicks.
8. For each of the other four hydrophones a curve from the train's clicks, needing 12 or a quarter of them (rounded down), whichever is more.

**Voice.**

9. Take the cuts of a train's clicks, eight or more. Fade in over 80 samples and out over 150 (raised cosine). Fourier transform over 4,096 points. Logarithm of the power from 1.2 to 9 kHz, minus its mean, times a Hann window over this band. Transform to lags from 2.5 to 11.48 ms in steps of .02 ms, keeping the phase.
10. Divide each click's curve by its root mean square and cut its size at 2. Add the clicks, square the size, divide by their number, then by the running median over 4 ms (at least 1). This is h. Smooth h with a Gaussian of .08 ms.
11. The highest smoothed peak from 3.5 to 10 ms is the voice, read as the mean lag within .3 ms weighted by h. **Quality** is its height over the next best peak more than .3 ms away, or over 3 if that is larger.
12. A voice is **clear** if quality is 2 or more and it is longer than 5.75 ms. (On development nights 20 of 1,139 readings were shorter and none was seen to repeat.) It is measured from all hydrophones together, from each group and from each hydrophone alone.

**Direction.**

13. The angle at which a whale 6 km from the middle of the group and 150 m deep would give the measured delays between its three hydrophones with the least squared error, sound at 1,469 m/s, to .01°.

**Echoes.**

14. For two trains of one minute and group, count the clicks of the second that come at one lag of up to 10 s after a click of the first (fullest two neighbouring bins of 2 ms). If that is 30% or more of the smaller train, the second is an echo and is not used.

**Scores** ([score.py](score.py)). Only trains that are no echoes.

15. *Far ears.* All ordered pairs (i, j) of one minute and group, 3° or more apart, both voices clear at their own group. For each far place (C alone, or the other group) where i has a clear voice too: right if it is nearer to i's voice than to j's. Scored where the two differ by .1 ms or more.
16. *Found again.* All ordered pairs (i, j), 5° or more apart, voices clear. For each train m of the same group 60, 120 or 180 s later with a clear voice, within 2° of i and 3° or more from j: right if m's voice is nearer to i's than to j's. The same with pace (median gap) and
    loudness (median level at the group's first hydrophone). Scored where the voices differ by .1 ms or more.
17. *Pairs of males.* Cases of one night and group belong to one pair of males if both voices lie within .12 ms of its first case.
18. *Not an echo.* For A1–A2, A3–A2, A1–C, A3–C, A2–C, B2–C, B1–C and B3–C: the median of deeper over shallower, over all trains with a clear voice at both hydrophones alone.
19. *Visits.* Go through the clear voices of a night and group by time, then by voice. A reading joins the visit whose median of the last nine readings is nearest, if within .12 ms and its last reading was at most 45 minutes ago. Otherwise it opens a new one. A second reading in the same minute is dropped.
    Visits with four or more readings count. The visit's voice is their median.
20. *The same males stay.* All pairs of visits from different nights. *Agreement* is the share of pairs within .03 ms per ms, over the share between .1 and .25 ms per ms. Score: agreement of nights 1 to 7 apart minus that of nights 14 or more apart. Chance: the nights with visits get each other's dates at random, 10,000 times.
    p = (1 + draws at least as large) / (1 + draws).
21. *Leaving together.* Pairs of visits to one group with voices .25 ms or more apart that have readings in the same minute of the clock. If they are of one night, they must be 3° or more apart in one such minute. Without pairs where either ends at 03:15 or later, because then 45 minutes of silence cannot be seen.
    Score: the share of pairs of one night whose last readings are at most ten minutes apart. Chance: every visit gets the night of another visit to its group at random, 10,000 times, same rules but for the 3°. p = (1 + draws at least as far from the draws' mean) / (1 + draws).
22. *Intervals.* Nights drawn with replacement 10,000 times, 2.5% to 97.5%. All random numbers come from one numpy generator with seed 20231217, in the order of the program.

## Checks that decide nothing

- Every night, the score without its fullest night, each pair of males counted once, closer pairs, C and the other group apart.
- Beginnings together, and ends and beginnings across the two groups. A cause that sweeps the fjord would show there too.
- Noise before and after males fall silent together. A ship could hide both.
- Agreement by nights apart.
- A second program for the scores, written from this text alone, and another way to measure the spacing.

## Already seen

- **Development nights,** many times. Every number in the rules above was chosen there. Earlier versions scored question 2 without the .1 ms rule (84% of 150), and question 5 without asking that both males are heard at once (11 of 50 against 13 of 204).
  That looked strong, but seven of the eleven pairs were never heard at once, so one male read twice could make them. Asking for it left 4 of 24, and one more repair 3 of 25.
- **Test nights:** only lines of the download log for some files (name, size, number of clicks per hydrophone). No train, voice or direction.
- **Tried on development nights and dropped:** whether the smaller of two males leaves first (43 of 86), whether two males are nearer to each other in one minute than an hour apart (4 of 7 nights), whether one's move tells where the other goes next (no better than shifted times). They are not scored on test nights.
- A place in metres was computed on development nights. No question uses it, so it is not in the program.

## Run

```sh
E=experiments/who-clicks D="$HOME/whales2human-inputs/S09"
P=(uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 --with pyyaml==6.0.5 --with soundfile==0.14.0 python)
"${P[@]}" -I $E/clicks.py $E/files.txt "$D/clicks" 20                                  # about 550 GB to fetch, keeps 3 GB
"${P[@]}" -I $E/voices.py "$D/clicks" "$D/bottom_hydrophones.yaml" voices.csv 8 $E/files.txt
"${P[@]}" -I $E/score.py voices.csv
"${P[@]}" $E/planted.py "$D/bottom_hydrophones.yaml"
"${P[@]}" -I $E/power.py
```
