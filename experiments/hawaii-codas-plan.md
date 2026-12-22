# T-NEW · An open table of codas off Hawaii: format and quality checks

@yesetsissenov with Claude Code (Claude Opus 5.6) · 22 December 2026 · written before any picture was judged · for [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062)

**What this is.** A data contribution. It tests no claim about whales, and nothing here counts how one whale's codas relate to another whale's clicks.

## What exists

- [T-1090](../theories/failed/distant-groups.md) published [runs of clicks with directions](far-groups-codas.csv) for one encounter (19 July 2017), and [T-1171](../theories/current/side-by-side.md) the click times of four more. #1437 (open) has 1,052 starts of calls from the same encounters.
- NOAA's workbook lists when sperm whales were heard, not their codas. We found no published table of codas from this survey.
- New here: one format for all encounters, flags, minutes of coverage with noise and turns, and a measured error rate. Later, the 2017 detections nobody has tabulated.

## Format

[hawaii_codas.py](hawaii_codas.py) runs T-1090's detector, unchanged, and writes two tables. The first eight measured columns of the coda table are those of T-1090, with the same meaning and the same zero of time (midnight UTC of the encounter's date).

Flags: `loose` (more than 8 other clicks from there in the 10 s before, so perhaps part of a click train), `endfire` (within 0.4 ms of straight ahead or astern, where ship noise arrives and angles are poor), `echo` (every second click follows at one steady lag), `edge` (within 10 s of a gap in the recording), `turning` (the array turns by 6° or more per minute: the angle is doubtful, the coda is not).

## Checks, on the five development encounters only

16, 18–19 and 31 July, 1 August, 18 September and 28 October 2017.

1. **What is missed.** Codas hidden in every second minute, two ways. *Made*: T-1090's method, one perfect click copied to all hydrophones, 9–22 dB. *Real*: loud codas of the same encounter (20 dB or more), cut out separately on each hydrophone and added elsewhere at 6–24 dB. The second keeps the distortions of the real path, but only of codas the finder once found. Reported by loudness and by the number of directions with five or more clicks in that minute. That number stands for clicking whales. It is not a count of whales.
2. **What is wrongly listed.** 280 pictures in random order: 140 rows of kind coda, 35 from each of four groups (many or few clicking whales, with or without a flag other than `turning`), 100 near misses (35 near clicks, 25 three, 15 long, 15 slow, 10 bursts; at most 4 s), 20 codas hidden by us and 20 random empty places. Two fresh agents judge each picture alone, by the [written rule](hawaii-codas-judge-rule.md). They see no verdict, no class list and no counts per class. "Many" is detections 53, 121, 291, 264 and 266. "Few" is 58 to 63, 123 and 287.
3. **What is missed in nature.** The same judges list the codas in 40 windows of ten seconds without marks, within five minutes of a listed coda.
4. **Direction.** Difference between the true and the measured delay for hidden codas, and, for real ones, the spread of clicks within a coda. The finder only joins clicks within 0.12 ms, so the second is a lower limit.
5. **Echo doubles.** Pairs of rows with the same gaps (each click within 1.5 ms) 25 ms to 1.5 s apart, against pairs 5 to 60 s apart.

## Reading

- Correct = both judges say C or B. Doubtful = one does. Shares by group with 95% Wilson limits, and Cohen's kappa for C or B against the rest.
- **A group is called reliable** if at least 80% of its rows are correct and the lower limit is above 65%. Otherwise the card gives its share and warns against using it unseen. If the unflagged rows of "many" fail, the table gets a column that names this group.
- **The judges are trusted** if both accept at least 80% of the hidden codas louder than 12 dB and reject at least 90% of the empty places. Otherwise the precision is reported as unknown.
- Nothing in the finder is tuned on these answers. A better finder would be a new version of the table.
- If fewer than half of the hidden real codas of 12 dB or more come back in minutes with many directions, the card says that a missing row there means nothing.

## Weak points

- One detector made the candidates. Only checks 1 and 3 see what it misses.
- The judges are two agents of one model. They can share an error. No biologist has looked.
- Development encounters are the five richest. The quality elsewhere is assumed, not measured, until checked.
- S08 has no licence tag. We follow the archive's citation request and publish no audio.
