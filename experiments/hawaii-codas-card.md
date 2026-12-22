# Codas off Hawaii, 2017: data card

@yesetsissenov with Claude Code (Claude Opus 5.6) · 22 December 2026 · for [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062) · [Plan](hawaii-codas-plan.md) · **Version 0.1, development encounters only**

**What it is.** Sperm whale codas found by a program in NOAA's towed-array recordings, with click times, direction, loudness and an error rate that we measured. It is a data contribution and tests no claim about whales.

**In one line.** Take rows with `likely` of 0.5 or more. Where few whales click, 42 of 45 were real. Where many click, 31 of 45. A missing row is never evidence of silence.

## Files

| File | One row per | Rows now |
| --- | --- | ---: |
| [hawaii-codas.csv](hawaii-codas.csv) | run of clicks that the detector calls a coda | 2,361, of which 651 likely |
| [hawaii-codas-minutes.csv](hawaii-codas-minutes.csv) | recorded minute | 1,298 |
| [hawaii-codas-encounters.csv](hawaii-codas-encounters.csv) | encounter: hydrophones used, geometry | 5 |

The format extends [T-1090's table](far-groups-codas.csv). For 19 July its 721 codas come out the same in every shared column.

**Codas.** `encounter` (date on which it begins). `start`, `end`: seconds from 00:00 UTC of that date. `clicks`. `delay_ms`: arrival at the far hydrophone minus arrival at the near one. `level_db`: median click over the noise. `kind`: always coda. `stray`: other clicks from there in the 10 s before. `gaps_ms`: times between clicks, so click times are `start` plus their running sum. `delay_sd_ms`: spread of the delay within the coda. `angle_deg`: 0 ahead of the ship, 180 astern, left and right not told apart. `noise_db`: noise then, in dB of the recorder's own units, not calibrated. `sharp_db`, `near`, `likely`, `flags`: below.

**Minutes.** `start`. `file` (NOAA's name). `clicks`. `clicks_other_species` (high-pitched). `directions`: how many directions sent five or more clicks, a rough sign of how many whales click and not a count of whales. `noise_db`, `noise_db_max`: middle and highest half second. `speed_ms`, `course`, `heading` of the ship. `array_heading`, `array_turn`: heading and turn (degrees, degrees per minute) of the array, estimated from the ship's path.

**`likely`** is a score from 0 to 1 made of how far the clicks stand out from the sound around them (`sharp_db`), how many other clicks come from there within 3 s (`near`), and `delay_sd_ms`. It was fitted to 140 judged rows and tested on 130 others.

| Flag | Meaning | What to do |
| --- | --- | --- |
| `double` | has the rhythm of a run that began up to 1.5 s earlier | leave out: probably its echo |
| `echo` | every second click follows at one short steady lag | do not use the rhythm |
| `loose` | more than 8 stray clicks | suspect a click train |
| `endfire` | within 0.4 ms of straight ahead or astern | suspect ship noise; the angle is poor |
| `turning` | the array turns by 6° or more per minute | do not use the angle |
| `edge` | within 10 s of a gap in the recording | stray clicks may be undercounted |

## How good it is

**Are the listed codas real?** Two agents per sample, four in all, judged pictures of the sound, alone, in opposite orders, by a [written rule](hawaii-codas-judge-rule.md), without seeing what the program had said. Real means that both saw a coda. Limits are 95%.

| Rows | Few whales clicking | Many whales clicking |
| --- | --- | --- |
| **`likely` 0.5 or more (second sample, the test)** | **42 of 45, 93% (82–98)** | **31 of 45, 69% (54–80)** |
| `likely` below 0.5 (second sample) | 5 of 20, 25% (11–47) | 1 of 20, 5% (1–24) |
| no flag except `turning` (first sample) | 22 of 35, 63% (46–77) | 12 of 35, 34% (21–51) |
| flagged (first sample) | 14 of 35, 40% (26–56) | 3 of 35, 9% (3–22) |

- Our bar was 80%, with a lower limit above 65%. **The likely rows pass it with few whales and fail it with many.** The flags alone pass nowhere. **"Few" is mostly one day**: 42 of those 45 rows are from 19 July.
- Many whales here means detections 53, 121, 264, 266 and 291. Few means 58 to 63, 123 and 287. For a new date use `directions`. In minutes with 0–2, 3–5 and 6 or more, 13 of 14, 44 of 49 and 16 of 27 likely rows were real (counted afterwards).
- `likely` drops about a quarter of the real codas that the detector lists (28% with many whales, 22% with few).
- The judges agreed whether it is a coda in 95% and 94% of pictures (kappa 0.88 and 0.87). They accepted 29 of 30 codas that we had hidden, and none of 30 empty places. Those are easy cases. The hard one, a short piece of a click train, has no known answer.
- Of the 73 real likely rows in the second sample, 23 got a B from at least one judge: two or more clicks missing or added. In the first sample the judges' click count was the table's in 65% and within one of it in 91%.
- Of 100 near misses, runs that the detector did not call codas, the judges took 3 for codas.

**What is missed?** We hid loud real codas of the same encounters, made fainter, in every second minute: 3,255 of them. The first number is the share found with every click, the second the share that left any coda row, perhaps with clicks missing.

| Loudness over the noise | 0–2 directions in the minute | 3–5 | 6 or more |
| --- | --- | --- | --- |
| 6–12 dB | 0.13, 0.41 | 0.08, 0.37 | 0.02, 0.20 |
| 12–18 dB | 0.54, 0.80 | 0.36, 0.70 | 0.20, 0.54 |
| 18–24 dB | 0.77, 0.90 | 0.55, 0.79 | 0.40, 0.77 |

- **Click counts and gaps are often incomplete.** The table is better for when and from where than for coda types. For rhythm, take loud rows in quiet minutes and expect some broken ones.
- By encounter, at 12 dB or more, found with every click: 19 July 0.68, 31 July 0.59, 18 September 0.49, 16 July 0.35, 28 October 0.29.
- T-1090's test, which hides one perfect click on all hydrophones, gives 0.95, 0.73 and 0.39 at 12–18 dB. It is too kind, because real clicks differ between hydrophones.
- Even the real ones are flattered. They come from codas that the detector had found.

In 40 windows of ten seconds without marks, both judges saw 17 codas. The table has 8 of them (47%).

**Direction.** Clicks of one coda scatter by 0.018 ms (90% of codas: up to 0.05 ms), at any loudness. The detector only joins clicks within 0.12 ms, so this is a lower limit. Against a largest delay of 18 to 28 ms that is about 0.05° to the side of the ship and 0.3° near its line. So codas can be told apart by direction finely. **The compass bearing is much worse**: it depends on the shape of the towed cable, which nobody measured. Do not use angles while the array turns.

**Echo doubles.** 10 of 2,361 rows are marked `double`, and all look like true echoes. On 28 October six follow or lead their twin by 7 to 8 ms at one steady lag. On 31 July four follow by 0.33 to 0.38 s, a lag that grew within three minutes. **They come from 0.4 to 3.4 ms away in delay, so they look like another whale copying the coda.** Leave them out of any count of answers or shared starts. Of the other 285 pairs of codas that began 25 ms to 1.5 s apart, none matched. An echo of which only three clicks were heard can escape.

## Where it is thin

- Five in six of the 651 likely rows come from three encounters: 345 from 19 July, 130 from 18 September and 72 from 31 July. The other two have 57 (16 July) and 47 (28 October).
- The rest of the survey, 45 usable detections of 52, is not in this version. A first count shows few codas there. Nearly all minutes with a whale followed click by click (94%) are on the dates above, and codas from two directions occur on only 7 dates of the survey. The quality on those dates is not measured yet.
- Rows are not whales. Nobody knows who called, how far away, or whether another whale heard it.
- Times are exact to a fraction of a millisecond within a recording, and to about 1 s in absolute terms, because NOAA's file names give the start.
- The judges are agents of one model and may share an error. No biologist has checked them.

## Source and terms

Recordings: **NOAA Pacific Islands Fisheries Science Center. 2022. Hawaiian Islands Cetacean and Ecosystem Assessment Survey (HICEAS) towed array data. Edited and annotated for the 9th International Workshop on Detection, Classification, Localization, and Density Estimation of Marine Mammals Using Passive Acoustics (DCLDE 2022). NOAA National Centers for Environmental Information. [doi:10.25921/e12p-gj65](https://doi.org/10.25921/e12p-gj65)** ([S08](../SOURCES.md#s08-hawaiian-array)). The archive's page names no licence. It asks for this citation and gives no warranty. The table holds our measurements and no audio. Ship's track: [S1090S](../SOURCES.md#s1090s-samos-ship-track). Detector and first table: [@lemonleks, #1090](https://github.com/DenisSergeevitch/whales2human/pull/1090) and [#1171](https://github.com/DenisSergeevitch/whales2human/pull/1171).

We found no other published table of codas from this survey (searched 22 December 2026). NOAA's workbook lists detections. [Barkley et al. 2024](https://doi.org/10.1121/10.0025540) use sperm whale clicks from the towed arrays of the same NOAA center.

## Rebuild

With `D` a folder outside the repository, Python 3.11 or newer, numpy 2.3.5, scipy 1.16.3 and the `flac` command. The download passes about 250 GB through and keeps about 24 GB. Add `--only 2017-07-16` for the smallest encounter.

```sh
python3 -I experiments/hawaii_codas.py "$D" --fetch --procs 6
python3 -I experiments/hawaii_codas.py "$D" --procs 6 --out "$D"
cmp "$D/hawaii-codas.csv" experiments/hawaii-codas.csv
python3 -I experiments/hawaii_codas_score.py            # every number above, from the committed tables, no audio
python3 -I experiments/hawaii_codas_quality.py "$D" plant --procs 6 --out "$D"   # hidden codas, about 20 minutes
```

`draw` and `draw-second` make the judges' pictures again and need matplotlib 3.11.2.
