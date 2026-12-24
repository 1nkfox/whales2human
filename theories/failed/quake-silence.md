# T-2694 · Do sperm whales click less after an earthquake is heard under water?

**No sign of it.** In the five minutes after 18 earthquakes, recorders off Hawaii Island and in the Mariana Islands caught 1.20 times the clicks per second they caught after made-up times (95% interval 0.90 to 1.61). By the rule fixed before the count, **a halving is excluded**. That is how much sperm whales cut intense hunting in published trials with sonar and killer whale sounds.

**This does not show that whales ignore sudden sounds.** An earthquake is a rumble mostly below 100 Hz, where the toothed whales tested so far hear badly. Our whales may hardly have heard it. It says nothing about calls.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2694](https://github.com/DenisSergeevitch/whales2human/pull/2694) · 24 December 2026 · [plan, public before the count](../../experiments/quake-silence/plan.md) · [output](../../experiments/quake-silence/score.txt) · no person has listened to the sound

## Why earthquakes

Most evidence here is about things that happen together, and a whale's own state can always be the hidden cause. Nobody chose the moment of an earthquake. If clicks change after one and not after made-up times, the earthquake did it. So it is a fair test of whether one recorder on the sea floor would notice whales reacting to a sudden sound.

## Result

Clicks are short sounds at 2 to 4.7 kHz, well above the rumble. For each time we compare the five minutes after with the five minutes before. Made-up times are the same clock time on other days, put through the same steps.

| | Earthquake days | Made-up days | Clicks per second, against made-up times | p | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| **All heard, 5 minutes, decides** | 18 | 65 | **1.20** (0.90 to 1.61) | .27 | **halving excluded** |
| The strong ones, 5 minutes | 10 | 65 | 1.23 (0.89 to 1.74) | .36 | halving excluded |
| All heard, first minute | 18 | 55 | 1.28 (0.83 to 1.85) | .19 | halving excluded |

Clicks fell to less than half after 2 of the 18 earthquakes and after 11 of the 71 made-up times. Whales stop clicking on their own about that often.

## From 1,517 earthquakes to 18

| Step | Earthquakes | Made-up times |
| --- | ---: | ---: |
| On the list by size and distance, none in the 2 hours before | 1,517 | 1,943 |
| Something like clicks in four short looks before | 203 | 290 |
| Enough sound recorded around the time | 152 | 238 |
| Low rumble 20 dB over the sea noise (made-up: none) | 59 | 231 |
| Whales clicking steadily in the 5 minutes before | **18** | 71 |

So the answer is about 1% of the earthquakes on the list, 13 off Hawaii and 5 in the Marianas.

## Could the test have seen a reaction?

On made-up times alone, with an effect planted, before the count:

| Planted | Found, all 18 | Found, strong 10 |
| --- | ---: | ---: |
| nothing (false yes) | 2.8% | 3.5% |
| a third fewer clicks, as when a ship comes near | 55% | 29% |
| half the clicks | 98% | 81% |
| silence after 4 in 10 earthquakes | 94% | 68% |

The rumble does not hide clicks. Real clicks put into 22 other earthquakes were found 1.03 to 1.04 times as often as in the calm before.

## Trying to break it

Chosen after the count ([program](../../experiments/quake-silence/check.py), [output](../../experiments/quake-silence/check.txt)).

- **Other ways to count.** Only loud clicks 1.20, only clicks inside a steady row 1.18, a second click finder that shares no code with the first 1.31 (0.95 to 1.91). None shows a fall.
- **Leaving out any one day:** 1.14 to 1.30.
- **Louder earthquakes** did not change clicks more (rank correlation −0.02).
- **Doubtful starts.** Two rumbles began too early or too late for their distance (15 August 2014, 1 September 2016). Without them 1.24.
- **The interval is a little too narrow.** In made-up trials it held the true value in 91% of cases, not 95%. The lower end is far enough from a half that this does not matter for the verdict.
- **A separate recount** from the tables gives the same 18 days and 1.20 ([program](../../experiments/quake-silence/recount.py), [output](../../experiments/quake-silence/recount.txt)). Both programs were written by the same agent.

**A rise we do not believe.** In the first minute after strong earthquakes clicks were 1.63 times as many (p .02). The plan had warned that a rumble makes about 0.3 false short sounds a second at its peak. With these taken off it is 1.32 (p .19). It is also one of about thirty numbers we looked at.

## Limits

- **Hearing is the weak point.** We estimate the strong earthquakes at roughly 115 to 125 dB or more in 50 to 500 Hz. The recordings carry no calibration, so this is rough. Other toothed whales need mostly over 125 dB there, and over 140 dB at 75 Hz. How well a sperm whale hears below 1 kHz we did not find measured.
- **A smaller reaction can hide.** The test was not built for a fall of a third or less, even though the interval we got lies above it.
- **The recorder heard the earthquake. Where the whale was, we do not know.** The recorder hears clicks, not whales: one that turned away sounds like one that clicks less, and one that turned toward it like one that clicks more.
- Dolphins may make some of the short sounds.
- A few of the "heard" earthquakes may be another low sound. Made-up times had such a jump in 7 of 238 cases.

## What it is good for

The method works: with 18 events one recorder would have shown a halving in nearly all trials. What is missing is a sudden sound that whales surely hear.

**Next.** (1) The recorders of [Cook Strait and Kaikōura in 2016](https://dc.niwa.co.nz/niwa_dc/srv/api/records/2027232a-befc-1846-836d-a1c46f4fd8ea): 12,122 earthquakes in half a year, very near, and sperm whales all year. We found only their description in public. (2) The same program with a sound above 1 kHz whose time nobody fitted to the whales. (3) To find a fall of a third in 84% of trials takes about 40 earthquake days with whales ([output](../../experiments/quake-silence/need.txt)). These archives gave 18, and 10 with strong ones.

## Sources

Sound: NOAA Pacific Islands Fisheries Science Center (2021), *Pacific Islands Passive Acoustic Network (PIPAN) 10kHz Data*, [doi:10.25921/Z787-9Y54](https://doi.org/10.25921/Z787-9Y54). Earthquakes: U.S. Geological Survey, [ANSS Comprehensive Catalog](https://earthquake.usgs.gov/fdsnws/event/1/). Queries and checksums: [inputs.md](../../experiments/quake-silence/inputs.md). Size of known reactions: [Miller et al. 2022](https://doi.org/10.1073/pnas.2114932119), [Azzara et al. 2013](https://doi.org/10.1121/1.4828819). Hearing: [Au et al., low-frequency hearing in three toothed whales](https://doi.org/10.1121/1.417650), [Houser 2025](https://doi.org/10.1007/978-3-031-77022-7_8). For the papers we read abstracts and excerpts, not the full texts.
