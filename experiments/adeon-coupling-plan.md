# Plan · Does the 2 ms push between foraging whales exist off the south-eastern United States?

@yesetsissenov with Claude Code (Opus 5.6) · parent: [T-1171](../theories/current/side-by-side.md) · 22 December 2026, revised the same day after review · **no two whales were compared at the same time in any held-out recording, before or after the revision**

> **Not ready to be scored.** On development, whales that cannot have heard each other pass p ≤ 0.05 in about 20 to 30% of data sets instead of 5% ([below](#why-this-is-not-scored-yet)). The held-out pairs stay closed until that is explained, or until the comparison is changed. Either will be a new public commit of this plan, with a new power table, before the score. The power table below is also provisional: it is being recounted with pushes laid into the sound.

## Question

[T-1171](../theories/current/side-by-side.md) followed sperm whales foraging side by side off Hawaii. The moment of one whale's click seemed to shift another's next click by about 2.2 ms (p = 0.010), but one pair-minute held a third of the excess and a stricter recount gave p = 0.083. Hawaii has too few whales left to settle it. **Does the same push appear at ADEON's four-channel bottom recorders?**

- **Caller and recipient:** A and B, two direction tracks at least 15° apart. Every pair counts in both directions.
- **Prediction:** where A's click cycle stands when B clicks changes the length of B's next interval, against its last one.
- **Strongest rivals:** an echo of B taken for a second whale, two whales of nearly the same pace, the detector, and a few odd moments.

## Changed after review, before any held-out score

| | First plan (`430463164`) | Now |
| --- | --- | --- |
| Split | one free day between development and held-out weeks | whole encounters, no neighbouring weeks. 549 of 1,029 files stay |
| Turned pairs | files of 5 minutes had six turns and 24 empty places, so they were missing from 80% of the comparison sets | every file is in every set. Files under 6 minutes turn by 30 s or more and have 24 turns. Planted pushes use the same places |
| Planted push | set in three rounds, no detour of the sound | click by click, and also with the detour of the sound |
| Shared pace | not named | a comparison at like pace, and a reading for it |
| "Found" | p ≤ 0.10 without any one large date | p ≤ 0.05 without any one encounter, however small |
| Power | too high, for the old split | below |
| Outputs | not committed | [committed, with checksums](adeon-coupling-dev.txt) |

The tracks, the echo rule, the beat, its two limits and p ≤ 0.05 are unchanged. The first program is in the history of this file.

## What came before

- [#1255](https://github.com/DenisSergeevitch/whales2human/pull/1255) by @abarsegov asked nearly the same on the same recorders and is open. It is inconclusive by its own plan. Its test at a fixed delay gave 2.3 SD against a limit of 3, and answered planted effects of 3 to 10% of an interval with no more than 1.9 to 3.1 SD. 2.2 ms is 0.4%.
- **Our held-out dates are new to this statistic, not to the question.** #1255 scored 109 files of our first held-out set. 73 are still in it. They lie on 12 of our 56 recorder-dates, which hold 3,307 of the 5,599 pair-minutes and 68% of the information. So its 2.3 SD and our result are not independent. It was also developed on the older BLE recorder, without naming the dates.
- [T-1060](../theories/failed/adeon-3d-listener.md), [T-1152](../theories/current/adeon-onsets.md), [T-1435](../theories/current/adeon-click-attribution.md) and [#1523](https://github.com/DenisSergeevitch/whales2human/pull/1523) used some of the dates for turns, speed-ups, starts and stops, and telling whales apart.
- Our own coda search ([#1524](https://github.com/DenisSergeevitch/whales2human/pull/1524)) uses the same weeks. Its p-values and this one belong to one family. The limit of 0.05 is not corrected for that.

## Data

ADEON raw recordings of the sites BLE and SAV, 2018 to 2020 ([SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), in hours with sperm whales by the archive's worksheets ([SADEONP](../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata)). [adeon-coupling-files.csv](adeon-coupling-files.csv) lists every file with its MD5 and split.

- **Split.** ISO weeks were drawn over all recorders, seed 20261222, a third for development, before any coupling was computed. Dates of one site at most two days apart are one **encounter**, whichever recorder heard them. A held-out encounter that also has a development date is `shared` (177 files). One with a date in a week next to a week with development files is `near` (303 files). Neither is scored. `--test` fails if a development and a held-out file share an encounter, and it does fail on the first split.
- **Empty weeks.** Five of the 36 development weeks hold no file of these two sites, so no whale can be shared with them and their neighbours stay. Leaving those out too would keep 3,755 pair-minutes.
- **Other lists.** A register of every list of ADEON dates that we have opened or set aside finds no other plan that keeps these held-out dates closed, and no encounter with both development and held-out dates (`RESULT: clear by the register`). For 165 development files it names one more list, `echo/two-recorders`, which has been withdrawn.
- **Left out:** VAC, 212 m deep. Its trains need their own controls. The other stations have almost no pairs.
- **Duty cycle:** three files an hour, one of 5 and two of 9 minutes, so 38% of the time.

| | Files | Dates | Encounters (with pairs) | Whale-minutes | Minutes with two or more | Pair-minutes | Information |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Development | 624 | 61 | 43 (18) | 9,209 | 2,284 | 11,738 | 58.2 |
| **Held out** | **549** | **54** | **30 (15)** | 5,677 | 1,545 | **5,599** | **27.9** |
| First plan, held out | 1,029 | 119 | | 10,551 | 2,854 | 9,534 | 48.0 |

[Every date](adeon-coupling-supply.csv). T-1171 had 2,189 pair-minutes. **Few encounters carry the result.** The one from 3 July 2020 holds 28% of the information and the largest five hold 86%. For held-out files we computed only these counts and, for the first plan, pairs that are minutes apart. `--digest` gives SHA-256 `2de63a37d5c5dfe8645fca09f68025705b539d76377c58bef95e0b1638801a93` for the development clicks and `85386441049f557e82e48651598b097996aa43c39fef874563e0211a06623d65` for the 1,029 files of the first held-out set (`--split held shared near`).

## Method

- **Clicks:** the detector of T-1152 with a direction for each click, as in our coda search ([adeon_clicks.py](adeon_clicks.py)).
- **Tracks:** a click joins the track whose running direction is nearest, if within 6.5° and 12 s. The running direction is 0.85 of the old one plus 0.15 of the new click. Tracks need 18 clicks and a sperm whale's spectrum (at least 6 dB more at 1 to 4.5 than at 6.5 to 7.8 kHz).
- **Echoes:** two tracks are one whale if at least 20% of the clicks of the sparser one lie at one lag of the other's. The lag is up to 3 s, may drift by up to 2 ms/s, and all these clicks must fit into a window 5 ms wide (±2.5 ms). Each needs five clicks in the minute. Tracks are taken from the longest to the shortest. One that repeats a kept track in at least half of the minutes in which both can be measured is dropped, and a dropped track accuses no other. Any other minute with such a repeat is left out, in real, turned and planted pairs alike.
- **Beat:** [beat_pace.py](beat_pace.py) of T-1171, unchanged. The size is the squared push in ms².
- **Two limits on odd moments, in this order:** the excess of a pair-minute over its expectation is cut at 6 roots of its information. Then whales steadier than 8 ms are weighted as if their spread were 8 ms. Each minute is weighted by its own measured spread and not by its pace: on development, a whale's click-to-click change grows roughly as its interval to the power 0.7, but pace explains only 5% of the differences in steadiness between minutes.

**Comparison.** A is turned in time inside the same file by at least 2 minutes, in whole steps of 10 s. Each file has 30 places for turns. A file under 6 minutes is turned by at least 30 s instead, which gives it 24 different turns; its former six (120 to 170 s) are too few to serve as a comparison. A file repeats turns only when it runs out of them. A data set takes one place of every file at random. This keeps both rhythms, the noise and the blind spots. p is the share of 9,999 such data sets with a beat at least as large, one-sided, with 1 added to both counts. The turned pairs have a mean of their own, so the size of a push is the excess over it.

**Comparison at like pace.** Two whales with nearly equal intervals show a beat without any push, because a late click of B shifts both its place in A's cycle and its own next interval. In development, turned pairs within 10% of each other's pace beat by about 6 ms² more than the others, and a 2.2 ms push is 4.8. So p is also taken with the turned pairs weighted to the information that the real pairs have in four classes of |log(T_A/T_B)|: under 0.03, 0.03 to 0.1, 0.1 to 0.3, and over 0.3. T is the median regular interval in that minute.

**Small print.** The table of dates gives the information without the 8 ms limit. It also leaves out pairs that T-1171's older copy rule names. The score does not use that rule. In development it changes nothing.

## Reading, frozen

| Reading | Condition |
| --- | --- |
| **found** | p ≤ 0.05, **and** p ≤ 0.05 without any one encounter, **and** p ≤ 0.10 at like pace |
| **undetermined: one encounter carries it** | p ≤ 0.05, but over 0.05 without some encounter |
| **undetermined: shared pace** | p ≤ 0.05 also without any one encounter, but over 0.10 at like pace |
| **not found** | p > 0.05, **and** at most 5% of data sets with a planted push of 2.2 ms give a beat as small |
| **undetermined** | anything else, or an SD of the turned data sets above 1.95 ms² (too few cases) |

"Not found" speaks against a push of about 2 ms from every whale heard, or of 4 ms or more present half the time. It does not exclude a push of any size made by a third of the whales or fewer, or only by a close neighbour: pairs under 15° apart are never scored. **It holds only if B answers what the recorder hears, or if the whales are close to each other or in line with the recorder.** With the real detour of the sound, a 2.2 ms push from whales 1 to 4 km away is mostly missed ([below](#what-the-test-can-detect)). So "not found" would not retire the lead of T-1171. It also covers only pushes that reach B within about 0.1 s of the recorder's timing. Planted pushes with delays of up to 0.7 s were seen in 40% of development sets, up to 1.5 s in 12%. Nor does it undo the observation off Hawaii, where the whales are others.

"Found" would show a trace of one whale's timing in another's next click. It would not show that B hears A, and it says nothing about language.

**The score is run only if both held-out tables were made from 549 of 549 files.** If a file cannot be read, nothing is scored until the cause is public. A score from an incomplete folder would be a first look. The programs refuse a missing file, a held-out table that was not made from the audio with the listed MD5, and any score of held-out pairs without `--open-held-out`.

The three result pages, with every sentence for every reading, were written before the score. SHA-256 of the wording: `@PAGES@`, and of the program that fills it from the scorer's output: `@FILL@`. If the comparison changes, both are frozen again.

## Why this is not scored yet

**The fault.** Turned pairs share one file. As a harder check, A was taken from another file of the same day, 20 minutes or more away. No push is possible there, so p ≤ 0.05 should occur in 5% of data sets. With A also moved by 10 to 60 s, files 20 to 60 minutes apart gave it in 21 to 28%. The first program hid part of this, because its empty places made the test too cautious.

**One cause is known.** The six turns of the 5-minute files happened to give low beats at these distances, and six are too few to average that out. With turns from 30 s, all 240 overlapping data sets of the check give 6.7% (8.3% with six turns), and those 20 to 60 minutes apart 8% (21%). A planted 2.2 ms push was found as often as before, and none of it was left after a move of 10 s. Trades of clicks between two tracks are not the cause at the rate we measured: 0.15% of close pairs, where about 5% would be needed.

**What is open.**

- The change was chosen on the data that showed the fault. It has to hold on development data that had no part in the choice.
- At the same time in the file, files 20 to 60 minutes apart still gave p ≤ 0.05 in 2 of 6 overlapping data sets. No common tick of the recorder was found.
- The comparison never contains the real moment itself. With few turns this alone makes p too small, about 6 to 8% at 0.05. Counting the real moment as one of the turns would mend it. Both are printed in the power table.

**Gate, a condition for the score.** Whales that never met, from files not used to choose the comparison, give p ≤ 0.05 in about 5% of data sets, with the limits of that share stated. Pairs at the same time in the file are counted apart, and if they still fail without a known cause, the page says so. Until the gate is passed, the comparison, the like-pace check and the power may change. The held-out files, the clicks, the tracks, the echo rule and the beat with its limits will not. If it is not passed, the held-out pairs stay unscored.

## What the test can detect

@POWER@

## Is the recorder good enough?

All on development files. [Outputs](adeon-coupling-dev.txt).

- **Timing.** We cut the clicks of loud whales out of development files and laid them into files recorded an hour later. The detector found 80% of them. 90% of those were within 0.3 ms and 4% were off by more than 1 ms. A whale's own intervals change by about 39 ms.
- **A planted 2.2 ms push survives.** Laid into the audio, it raised the beat by 7.6 ± 1.9 ms². In the exact click times it was 5.5 ± 1.6.
- **The detector makes no beat.** 356 files were added to the file an hour later. Whales of the two halves give −1.8 against −0.7 ± 0.7 ms² for turned pairs (7,239 pair-minutes, p = 0.93). If anything the detector hides a little. This control is settled here and is not repeated.
- **Lost and extra clicks hide a push, they do not make one.** In development tracks 5.0% of intervals are near twice and 1.0% near three times the usual one, so about 7% of clicks are missing. Taking out a further 5 to 20%, at random, in runs, or more often when the other whale is loud, moved the beat by no more than 0.3 ms² (SE 0.1 to 0.6) and gave false alarms in 2 to 5%. But a further 10% lost at random cuts the power for 2.2 ms from 0.96 to 0.47 (development, 9-minute files). So "not found" is weaker where many clicks are missing.
- **Traded clicks would make one.** If two whales' clicks less than 0.1 s apart change tracks in 5% of cases, the beat rises by 1.8 ± 0.4 ms² and false alarms reach 28%. In sound added from two files this happened in 10 of 6,577 close pairs (0.15%). A louder click hides others for about 12 ms, inside the 15 ms that the beat leaves out. *Weak points:* the rate rests on 10 events in files added to each other, and the errors were put into finished tracks, which were not followed again.
- **Are the tracks pure?** Development files of different dates were added, so each click's file was known. In 18% of pair-minutes at 15 to 20 degrees, and 6% beyond 45, a track had 10% or more of its clicks from the other file. Weighted to real pairs this is about 10%. Such mixtures made no measurable false beat: +0.06 ± 0.50 ms² over all pairs of different days. The limit stays at 15 degrees, because 20 would cost 11% of the pair-minutes and leave 8.8% mixed. The beat at 20 and 30 degrees or more is reported, never in the reading. *Weak points:* sound evidence on real tracks gives 9% mixed, but with a range of −6 to 22%. Echo tracks were not tested. Provisional: most of these mixtures added click tables and not sound, which is being checked.
- **A second detector** of another kind, with its own tracker, ran on 40 random development files. It finds 92% of the clicks in our tracks. Times differ by a median of 0.13 ms and by more than 1 ms in 8%, mostly because the two take different peaks of one click. But it counts 805 pair-minutes where ours counts 602, and only 366 are the same.
- **Echoes make a large beat.** A planted echo with 25 to 90% of a whale's clicks gives 6 to 90 ms². The rule flagged all of these 12,781 pair-minutes, and 1.5% of pairs that are minutes apart. Going from a fixed to a drifting lag, and dropping whole echo tracks, removed 60% of the pair-minutes we first counted in development. This remains the main danger of a "found".
- **The echo rule against geometry.** The lag of a surface echo follows from both elevations and the depth of the recorder. Of the 11,738 development pair-minutes, 3 are echoes by this and by the sound of single tracks. For 744 (5.4% of the information) it could not be decided. In 2.4% one whale is counted twice, by its direct sound and by its echo.

## Development result

**Development has been looked at more than once and proves nothing.** The first program gave −0.23 against −0.90 ± 0.78 ms², p = 0.20. That comparison lacked most short files. @DEV@

The spread limit of 8 ms and the cap of 6 roots were picked on development from six limits and two caps, by the power of planted pushes. The committed scorer was run on real development pairs twice, once in each version.

**Second program.** Another agent of the same model wrote its own from the text of the first plan. It found the missing short files. It also found four places where the text left a choice: the width of the echo window and the order of the tracks, the running direction, the order of the two limits, and the step of the turns. They are now settled above as the first program has them. With these it gives 9,209 whale-minutes (the same), 11,734 pair-minutes (11,738) and a beat of −0.18 ms² (−0.23). The same comparison is made on the held-out clicks. If the pair-minutes differ by more than 0.1% or the beats by more than 0.1 ms², no page is written until the cause is public.

## Reported, never in the reading

- Each encounter alone, each recorder alone, and the beat without the limits or with a spread limit of 15 ms.
- **Named secondary: without the 12 recorder-dates that #1255 scored.** 2,292 pair-minutes and 32% of the information are left, too little to exclude 2.2 ms. If the main reading is "found" and this beat is not above its turned data sets, the page says that the result rests on dates that had already shown a hint.
- **The rank beat:** each pair-minute's excess over its expectation, divided by the root of its information, is replaced by its rank among the turned pairs, and weighted by the root of its information with the same 8 ms floor. On development it has the power of the main statistic (0.70 against 0.70 at 2 ms). If the reading is "found" and the rank beat has p > 0.10, the page says that the result rests on a few large pair-minutes.
- **Close pairs:** the same score for pairs 8 to 15 degrees apart (tracks, echo rule, limits and turned pairs unchanged, the angle also applied to the turned pairs), alone and together with the pairs of 15 degrees or more. In planted mixtures at these angles the tracker gives at most 0.6% of clicks to the wrong whale; real pairs checked by a second recorder suggest about 1.5% at 8 to 10 degrees. These errors made no false beat (−0.3 ± 0.7 ms²) and shrink a 2.2 ms push by about a quarter. Alone, this set is expected to find a push of 2.2 ms in 11% of cases, 3 ms in 44% and 4 ms in 69%, so its silence says nothing about a 2 ms push from close neighbours. Pairs under 8 degrees are not scored: there the tracker finds both whales too seldom and swaps up to one click in twenty. Nobody has counted such pairs in held-out files. They are counted at the one opening. Provisional, until the mixtures are checked with summed sound.
- Only pairs at least 20° apart, and at least 30° (`--apart`).
- An echo limit of 15% instead of 20% (`--echo 0.15`).
- **The second detector and tracker** ([adeon_coupling_second.py](adeon_coupling_second.py), SHA-256 `9ae67f8edae512f2e1c2231116cc53cb8fce9dee88008b6b8937fafad4828513`).
- **Distance.** The lag and angle of the surface echo give the place of about half of the whale-minutes (method and calibration fixed on development, SHA-256 of the calibration `0f81e0a931297f06ec55949e2e29601d975438f082b8fac2124e0ee724150923`). On development, two recorders agree on the distance between two whales to a median 178 m. We report the beat of pairs under 2 km, and its difference from pairs at 2 km or more. Pairs without a distance are left out of both. On development this difference finds a push of 3 ms from near whales alone in 75% of cases and one of 2.2 ms in 21%, so no difference will not mean that near whales do not push. Pairs under 1 km hold 7% of the information, too few for a test.

The second BLE recorder drops out: all dates that both recorders heard are now `shared` or `near`.

## Known limits

- **The false alarms among whales that never met**, [above](#why-this-is-not-scored-yet). Until the cause is known, a "found" would be a lead and not a finding.
- One of the four secondary settings of the limits gives p ≤ 0.033 without any push in 3% of data sets, and in 8% of those whose main p is near 0.2.
- **The detour of the sound.** B hears A's click directly, the recorder hears both later, by an amount that depends on where the whales are. The test allows for an unknown constant phase, but reads A's cycle at the click that has just reached the recorder and not at the one B had heard. A's pace varies, so the phase slips. Of the squared push of a single whale-minute, 78% is left at a detour of 0.25 s, 31% at 1 s and 17% at 2 s. We do not know the distances of most whales, so we do not know how much is lost. One recorder also cannot tell "avoid each other's clicks" from "click together", so no test of the shape of the push is made.
- A push that locks two whales tightly for a short time would be missed: the echo rule removes it, because it looks the same as an echo.
- The split separates recordings, not whales. 47 of the 56 held-out recorder-dates lie 8 to 30 days from a development date of the same site, the nearest 8 days. Some whales may be the same.
- **One recorder leaned.** By a refit of the surface echoes in development files (ours, not published yet), recorder BLE 3 leaned by about 2.5° early in 2019 and by 10° or more in October. A lean turns all directions together, so the angles between whales stay: of 14,680 development pair-minutes, none is lost and 4 are gained when it is corrected. In early October 2019 the first arrival may be a reflection from the sea floor in about 23% of minutes.
- One site gives nearly all pairs, and a few encounters most of the information.
- Pair-minutes of one encounter share whales. The check without any one encounter is there for that. It does not cover two odd encounters.
- Limits and controls were chosen on development, by one kind of agent.
- A second site exists. AEON's four-channel recorder in the Northeast Channel (Gulf of Maine, 2022 to 2025, [doi:10.25921/3xxc-dy12](https://doi.org/10.25921/3xxc-dy12)) gave 78 pair-minutes in 848 evenly sampled minutes. A repeat there needs its own public plan, which must first settle the species.

## Commands

**To repeat the development part, use the [replay guide](README.md#the-2-ms-push-at-adeon).** Nothing in it touches held-out files.

**Held out. Not a replay: once, by us, after this plan is public and declared ready.** Bash, Python 3.12, NumPy 2.3.5, SciPy 1.16.3, SoundFile 0.13.1. `$HELD` and `$OTHER` are empty folders outside the checkout. Each step stops the next one if it fails.

```sh
set -euo pipefail
P="python3 -s -E experiments"; L=experiments/adeon-coupling-files.csv
$P/adeon_coupling.py --scan "$HELD" $L --split held --procs 8
$P/adeon_coupling.py --digest "$HELD" $L --split held
$P/adeon_coupling.py --moved "$HELD" $L --split held --procs 8 --sizes 2.2 --out planted-held.npz
$P/adeon_coupling.py --moved "$HELD" $L --split held --procs 8 --real --open-held-out --out real-held.npz
$P/adeon_coupling_score.py real-held.npz planted-held.npz --open-held-out
# secondary, without a reading
$P/adeon_coupling.py --moved "$HELD" $L --split held --procs 8 --real --open-held-out --echo 0.15 --out echo15.npz
$P/adeon_coupling_score.py echo15.npz --open-held-out
for a in 20 30 8 "8 15"; do
  $P/adeon_coupling.py --moved "$HELD" $L --split held --procs 8 --real --open-held-out --apart $a --out "apart $a.npz"
  $P/adeon_coupling_score.py "apart $a.npz" --open-held-out
done
$P/adeon_coupling.py --scan "$OTHER" $L --split held --procs 8 --detector second
$P/adeon_coupling.py --moved "$OTHER" $L --split held --procs 8 --real --open-held-out --out other.npz
$P/adeon_coupling_score.py other.npz --open-held-out
```
