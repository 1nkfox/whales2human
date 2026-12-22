# Sperm whales at the Northeast Channel: a summer and autumn site

22 December 2026, @yesetsissenov, [#1675](https://github.com/DenisSergeevitch/whales2human/pull/1675). A data note. **Exploratory.**

**At AEON's recorder in the Northeast Channel (Gulf of Maine, 42.30° N 65.99° W, 240 m deep) we find sperm whale click trains on 111 of 145 sampled days from June to December and on 16 of 153 from January to May. Louder winter noise hides some trains, far too few to explain this. NOAA already publishes daily sperm whale detections for this recorder, but they cannot be compared between years as they stand.**

![Days with sperm whale trains by month, and planted trains found](season.svg)

## Ours and NOAA's

- **NOAA's:** the daily table shown on the [Passive Acoustic Cetacean Map](https://passiveacoustics.fisheries.noaa.gov/pacm/) ([S-PACM](../../SOURCES.md#s-pacm-noaas-daily-sperm-whale-detections)), from the University of New Hampshire and JASCO. It came first, and shows a season to anyone who opens it.
- **Ours:** a separate count from the public recordings ([S-AEON](../../SOURCES.md#s-aeon-aeon-recordings)), the measurement of what winter noise hides, and the comparison of the two.
- We found no paper with a monthly acoustic curve for this place. The nearest ones: [Georges Bank slope](https://doi.org/10.3354/esr00867), most days in spring, and [Nantucket Shoals](https://doi.org/10.1093/icesjms/fsae012), most days from May to August. We did not check work on the Scotian Shelf.

## Count

298 dates in 13 runs of dates, January 2022 to April 2025. Four files of 293 s a date, six hours apart, with the first hour moving from date to date. The dates were set aside earlier for developing another test, before this question. A day counts if one of its files holds a train (one direction, steady intervals of 0.3 to 2 s) and the train passes a species rule on neighbouring 512 kHz minutes.

| Month | Days with trains | 95% limits | Years | NOAA's table, same dates | Planted trains found, -50 dB | -46 dB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Jan | 2 of 46 | 1–17% | 2 | 2 of 36 | 50% | 62% |
| Feb | 1 of 42 | 0–15% | 3 | 6 of 39 | 33% | 75% |
| Mar | 0 of 29 | 0–15% | 1 | 0 of 29 | 46% | 83% |
| Apr | 1 of 13 | 1–38% | 1 | 9 of 13 | 46% | 67% |
| May | 12 of 23 | 30–73% | 2 | 5 of 23 | 54% | 62% |
| Jun | 20 of 21 | 73–99% | 2 | 19 of 21 | 79% | 75% |
| Jul | 20 of 26 | 55–90% | 2 | 14 of 26 | 88% | 92% |
| Aug | 21 of 21 | 80–100% | 2 | 19 of 21 | 75% | 88% |
| Sep | 14 of 14 | 73–100% | 1 | 6 of 14 | 64% | 82% |
| Oct | 19 of 25 | 53–90% | 2 | 10 of 25 | 38% | 67% |
| Nov | 14 of 34 | 24–60% | 3 | 17 of 34 | 62% | 67% |
| Dec | 3 of 4 | 26–96% | 1 | 4 of 4 | 64% | 82% |

- **Chance.** Exchanging the two season labels between whole runs of dates gives a difference this large in 4 of 3,432 orders (p .0012).
- **Years.** The direction is the same in all three deployments: 37 of 42 days against 11 of 50, 28 of 42 against 2 of 67, 46 of 61 against 3 of 36. Each has too few runs for a test of its own.
- **When it changes.** The split at 1 June came from an earlier uneven look at 258 files, some on these dates. The table puts the change in May. April is open: 13 days of one year, and NOAA's table disagrees.

## Winter noise

From November to March the noise in the click band is 3 to 8 dB above that of June to August. To measure what it hides, we laid real trains, made of real clicks, into 254 files in which we had found none.

- At -50 dB of full scale, close to the median real train (-51 dB), 46% are found from January to May and 67% from June to December. At -46 dB: 70% and 78%.
- Corrected for this, trains are in 0 to 1.5% of files from January to March, 5% in April, 21% in May and 24% to 76% from June to December. This assumes that whales are equally loud at the recorder all year.
- In the quietest files (noise at or below -70 dB) trains are in 174 of 262 from June to December and in 0 of 103 from January to April.
- Counting only trains at or above -46 dB: 28 of 145 days against 3 of 153 (p .006). At or above -42 dB: 7 against 2 (p .02).

Planting cannot show how far clicks carry in winter water. If they carry less far then, part of the difference is range, not whales.

## A trap in NOAA's table

**"Not detected" covers 47 of our 78 train days in the first two deployments (January 2022 to February 2024) and 0 of 49 in the third (April 2024 to April 2025).** A rise of detections in that table over these years is therefore not evidence of more whales.

- **The table says so outright.** It holds one row for 285 of our 298 dates and none for 13, never two for a date. Every value there is `y` or `n`. The map writes `na` for some days elsewhere; none falls on our dates. So the 47 are explicit "not detected", 31 of 48 and 16 of 30 train days. (Checked after review. [Counts by deployment](output.txt).)
- Every early run with five or more train days has such days (38% to 90% of them), and none of the three later runs does. Over the eight runs p is .018, a comparison chosen after seeing it.
- From June to December our count goes from 37 of 42 days to 28 of 42 and 46 of 61. NOAA's goes from 17 of 42 to 18 of 42 and 54 of 61.
- **Are those days real?** 23 of them were among 100 shuffled pictures without dates. The first reader called all 23 a clear train, the second 20, with 2 unsure and 1 none.
- **The other way,** NOAA's table has 31 days where we have none, 22 of them in the last deployment. We hear 20 minutes a day, so this is not an error of either side. We did not check them.
- **Why?** We do not know. The table names the same method paper for all deployments ([Kowarski et al. 2021](https://doi.org/10.1121/10.0004851)). Its method field is the same for the first and third (JASCO's contour and click detectors) and differs for the second ("automatic, manual", analysed by the University of New Hampshire), so it does not explain the change. We could read only its abstract: detectors run on everything, a selected part is reviewed by hand, and occurrence by hour matched a fuller manual review in 73% to 100%. So missed days are possible by design, but we cannot say how many its authors expect.

## Are they sperm whales?

By sound only. The strongest file of each of 134 days with a train went through the rule: 73 clear, 54 likely, 7 too thin and not counted. With the clear ones alone the season stays: 62 of 145 days against 11 of 153. Of 58 pictured files that passed, the first reader called 57 a clear train, the second 47, with 10 unsure and 1 none. Of 25 files without a train both called the same one a train. Both readers are AI agents. The first one designed the count.

## Limits

1. Few runs of dates: 13. March, April, September and December rest on one year each, December on four days.
2. Twenty minutes a day: true daily presence is higher.
3. **Changed after seeing results.** The [plan](plan.md), written before the sample was opened but not published, wanted a loudness that is found 80% of the time in every month. None exists, because even the loudest planted trains stop at 67% to 100%. We chose -46 and -42 dB afterwards.
4. The comparison with NOAA's table was not planned.
5. **Dates we hold out for another test.** We compared only the dates in this sample. While looking for the table we also printed the number of detected days per deployment, and those totals include held-out dates. They tell how common whales are in a deployment. They do not tell on which held-out dates whales were heard, how many, or anything about click timing, which is what that test scores. We also counted the table by month from 25 April 2025 on, after all our dates, and do not use it here.

## Files

[files.csv](files.csv): each recording, its hash, noise, counts and grade. [planting.csv](planting.csv): each planted file, found or not by level. [pictures.csv](pictures.csv): verdicts. [table.csv](table.csv) and [output.txt](output.txt): results. NOAA's daily rows are not here, only counts. [Replay guide](../README.md#northeast-channel-season).
