# T-1507 · Are there sperm whale codas on NOAA's drifting buoys off California?

**Not shown: no encounter reached the four accepted codas that the plan asked for.** In 33 hours of recording from 39 encounters, nine clips passed the finder and the eye, at most two in one encounter. They are leads, listed below. A [second look](#a-second-look-at-the-nine-leads-post-hoc-22-december-2026) at them, after the score, confirmed none. By their surroundings, two of them look like fast trains. This does not mean the whales were silent: the finder and the reviewer together keep about 31% of codas planted in the same files.

**The answer depends on who looks.** A second blind reader accepted 19 clips, and by those marks two encounters would qualify. The plan fixed the first reader's marks as the decision, so the reading stays "not shown". It is a weak one.

2026-12-22 · open · @yesetsissenov · [#1507](https://github.com/DenisSergeevitch/whales2human/pull/1507) · [Plan](../../experiments/california-codas-plan.md) public before any held-out recording was opened, with a [later note](../../experiments/california-codas-plan-note.md) · [Score](../../experiments/california-codas-held-out.txt) · [Checks](../../experiments/california-codas-held-out-leads.txt) · [Replay](../../experiments/README.md#codas-off-california)

## What was searched

PASCAL 2016 ([S285P](../../SOURCES.md#s285p-pascal-recordings)) and CCES 2018 ([S279A](../../SOURCES.md#s279a-california-current-audio)) recorded with drifting buoys, each with two hydrophones one above the other. We took files where NOAA's published detections ([S285A](../../SOURCES.md#s285a-adrift-markers)) have sperm whale clicks. Detections less than 24 h and 200 km apart are one encounter. 27 encounters served for development and 39 were held out (997 two-minute files).

**Corrected on 2026-12-22 after review: 39 held-out encounters, not 40.** Those numbered 62 and 63 are one by this rule. Our program had compared the mean positions of whole series and missed it. No development encounter is joined to a held-out one, and 62 had no proposed runs, so the result is the same. The numbers in the files stay as they were. Eight held-out encounters lie within 2 days and 200 km of a development one, among them 40, so they may be the same whales. [Details](../../experiments/california-codas-plan-note.md#39-held-out-encounters-not-40).

A program proposed runs of 4 to 12 similar clicks at one elevation whose rhythm fits published Pacific codas ([S02](../../SOURCES.md#s02-pacific-codas)). It proposed 245 in 13 encounters. They were shuffled with 70 planted codas and 70 runs whose rhythm did not fit, and marked before the key was opened.

| Marked coda | First reader (decides) | Second reader | Both |
| --- | ---: | ---: | ---: |
| Planted codas | 60 of 70 | 64 of 70 | 59 of 70 |
| Runs with a wrong rhythm | 0 of 70 | 3 of 70 | 0 of 70 |
| Proposed codas | 9 of 245 | 19 of 245 | 7 of 245 |
| Most in one encounter (4 needed) | 2 | 7 | 2 |
| Encounters that qualify | none | 40 and 63 | none |

Both readings pass the plan's test of a usable review: at least 80% of planted codas and at most 5% of the wrong rhythms.

## The two readers

- The second reader is another run of the same AI model, not a person. It was added after the plan and saw only the sheets and the marking rule.
- Over all 385 clips the readers gave the same mark to 79% (kappa .58), but over the 245 proposed codas kappa is only .30. Planted codas are easy to agree on. Real candidates are not.
- The second reader is more generous. Its rate on wrong rhythms, 3 of 70, would by itself give about 1 mistake in encounter 40 and 3 in encounter 63, against 4 and 7 accepted.
- Of the clips that only the second reader accepted, 202 (encounter 40) and 46 (encounter 63) sit in longer trains, seen in the check below. Without them encounter 40 has three and no longer qualifies, and encounter 63 has six and still does. We looked at this after the score.

**Blinding was not perfect.**

- Before the marks were committed, the first reader enlarged ten doubtful clips and changed three marks: 113 from coda to no, 296 from coda to unsure, 385 from unsure to coda. With the old marks 11 clips are accepted, at most three in one encounter, and still none qualifies.
- The second reader noticed that clips 14 and 86 share a background, with one row added in 86, and that 113 and 358 look like one recording shifted. So 86 could be recognised as planted. The first reader changed 113 after noticing the likeness to 358; neither of those two is planted.
- Without these four clips the first reader accepts 60 of 69 planted, 0 of 70 wrong rhythms and 9 of 242 proposed: none qualifies. The second accepts 63 of 69, 3 of 70 and 19 of 242: 40 and 63 qualify.
- The key shows seven planted clips that share background with another clip. Leaving out all 14 clips changes neither result.

## The nine leads

Gaps are in ms. "Quiet" is the silence at the same elevation (within 0.15 ms) before and after the run, in units of the run's median gap. The elevation is a delay between the hydrophones, not a direction. Encounters 20 and 38 are from PASCAL, the others from CCES.

| Clip | Encounter | File, start | Gaps | Delay, ms | Quiet before, after |
| --- | --- | --- | --- | ---: | --- |
| 99 | 20 | `1677758505.160911121434`, 70.40 s | 142 160 200 182 | 4.29 | 9, 12 |
| 379 | 38 | `1544081436.160925134740`, 44.41 s | 74 78 76 76 73 72 | −0.45 | 12, 3 |
| 223 | 38 | `1544081436.160927080142`, 54.47 s | 172 63 59 62 64 63 | 5.43 | 13, 15 |
| 181 | 39 | `SM3-3_0_1_20180801_005200`, 88.54 s | 250 243 245 241 232 212 | −4.70 | 20, 7 |
| 328 | 40 | `SM3-3_0_1_20180809_223200`, 97.30 s | 179 176 165 | 3.31 | 21, 3 |
| 132 | 40 | `SM3-3_0_1_20180811_200000`, 63.42 s | 220 224 223 226 234 236 225 235 232 | −3.70 | 7, none in 10 s |
| 249 | 63 | `SM3-3_0_1_20181109_110800`, 41.96 s | 138 143 133 136 | −3.83 | 5, 11 |
| 68 | 63 | `SM3-3_0_1_20181112_183200`, 108.68 s | 216 197 225 | −1.20 | 19, 14 |
| 232 | 65 | `SM3-3_0_1_20181120_012000`, 70.06 s | 230 201 218 | −2.25 | 7, 11 |

The second reader also accepted all of them except 379 (unsure) and 223 (no).

**Ten seconds before and after.** None of the nine is plainly a piece of a longer train. Four are doubtful. In 328 the clicks at this elevation go on only three gaps after the run. In 379 short rows with a similar spacing pass at almost the same elevation in the seconds before. In 223 the steady 60 ms steps look like a dolphin burst. In 249 similar short rows come before and after, which could be a whale repeating a coda or broken trains. Clips 132 and 68 stand most clearly alone.

**Pulse structure.** This check settles nothing. The clicks peak between 1.6 and 9.4 kHz, which does not point to small dolphins. A second pulse 2 to 9 ms after the first has 0.23 to 0.82 of its height. We have no reference for how other species or surface sound would score here, so it neither confirms nor rejects a sperm whale.

**Callers.** No two accepted runs overlap, so nothing is said about their number. Most gaps are nearly even. That is partly the finder's taste, and fast regular clicking can look the same. No clan is named: a [check on published codas](../../experiments/california-codas-plan.md#question) showed that this method names a wrong one too often.

## A second look at the nine leads (post hoc, 22 December 2026)

Added in [#1686](https://github.com/DenisSergeevitch/whales2human/pull/1686).

**None of the nine is shown to be a coda, and nothing shows a second voice in any of them.** After the score we took the sound again and looked at each lead with a [rule](../../experiments/california-codas-leads-rule.md) written first. The files were already opened for this page, so no new recording was spent. This is a model-assisted, exploratory look, and no person has listened.

[Counts](../../experiments/california-codas-leads-check.txt) · [the 54 items](../../experiments/california-codas-leads-items.csv) · [marks](../../experiments/california-codas-leads-marks.csv) · [the reader: model, prompt, order](../../experiments/california-codas-leads-reader.md) · [program](../../experiments/california_second_look.py). Added after review: run again from the sound, the program gives the same 18 sheets byte for byte and the same counts.

The nine were mixed with 18 real codas of tagged Caribbean whales ([S07](../../SOURCES.md#s07-wham-clips)) placed in other files at the leads' loudness, 18 runs already rejected here, and 9 empty places. A fresh reader, another run of the same AI model, saw only numbered pictures.

| Marked coda | Fresh reader | Measured rule |
| --- | ---: | ---: |
| Leads | 5 of 9 | 5 of 9 |
| Real codas put in | 10 of 18 | 6 of 18 |
| Rejected runs | 0 of 18 | 5 of 18 |
| Empty places | 0 of 9 | 0 of 9 |

**Both missed the bar set in advance** (70% of the real codas for the reader, 50% for the measured rule), so by the rule all nine stay open. Eight of the 18 real codas lost clicks in the noise. Of the ten found whole, the reader accepted nine. We counted that afterwards. The leads were chosen because every click was found, so the ten are the closer comparison, but they do not replace the bar.

**The rule for a second voice does not set the leads apart.** The rule had one, and we first published no result for it. Counted after review: a row of at least 3 clicks within 3 s, at another elevation, alike and not a copy. Other whales click in most of these files, so it is met almost everywhere:

| | Meets the voice rule |
| --- | ---: |
| Leads | 7 of 9 (not 132 and 379) |
| Rejected runs | 17 of 18 |
| Empty places | 5 of 9 |
| Real codas put in | 13 of 18 |

- **181 with 330:** clip 330 does not meet the rule. Only 1 of its 4 clicks lies within 3 s of 181, and the rule asks for 3. The four are alike (correlation .86, chance .52) and not a copy.
- 181 itself meets the rule by two other rows, 3 clicks at −0.64 ms and 8 at 5.69 ms, as most rejected runs do.
- The rule left "alike" and the grouping of clicks open. We [wrote down our reading](../../experiments/california-codas-leads-rule.md#how-voices-is-counted-written-before-counting-it) before counting, but knew the finder's runs near the leads by then.

What the surroundings show, also read afterwards. The last column is our own reading, not a result of the rule. [Printed output](../../experiments/california-codas-leads-around.txt):

| Clip | Fresh reader | Measured rule | Around it | Our reading |
| --- | --- | --- | --- | --- |
| 132 | coda | pass | No other row within 3 s. Ten even clicks that fade, none at this elevation for 34 s after. **NOAA lists 32 detections of Cuvier's beaked whale on this buoy 55 to 60 min after** | Candidate. A short fast train or a beaked whale is not excluded |
| 181 | coda | pass | Clip 330, four clicks 0.27 s apart, ends 2.9 s earlier at a delay 5.9 ms away. Cuvier's beaked whale listed 5.4 h after | A place to listen for two whales. Not shown by the rule |
| 68 | coda | pass | Loud. Three clicks 0.23 s apart follow 4.8 s later at nearly the same elevation. Other whales click throughout | Candidate, possibly repeated |
| 249 | coda | fail | Similar short rows 1.0 and 2.8 s after it | A repeated coda or a broken train |
| 328 | coda | fail | A row with 0.07 s steps 7.3 s later at this elevation. Strong sound up to 30 kHz. Cuvier's beaked whale listed 2.6 h before and 3.4 h after | Doubtful |
| 99 | unsure | pass | Rows with 0.15–0.20 s steps at two or three other elevations. NOAA lists Baird's beaked whale on this buoy 100 min before and 110 min after | Probably a piece of such a train |
| 232 | unsure | pass | Rows with 0.22–0.23 s steps at nearly this elevation 15 s before and 30 s after | Probably a piece of a train |
| 379 | unsure | fail | Steps of about 0.07 s, or multiples of it, at this elevation for much of the file. Dolphin whistles listed by NOAA over this time | Looks like a fast train, perhaps of dolphins |
| 223 | no | fail | Dolphin whistles listed by NOAA over this time, more short rows with 0.06 s steps | Looks like a dolphin burst |

NOAA lists sperm whale clicks within half an hour of all nine. That shows whales were near, not that they made these rows. For 68, 232 and 249 it lists no other toothed whale within 6 h. No lead has a clear surface copy. The check found copies we had planted at 19 dB and more, and missed the two planted at 9 to 13 dB.

**Corrected on 23 December 2026 after review.** The table called 132 a "quiet file" and the "best single candidate" and left out the beaked whales that our own output listed. We checked all nine rows again. Other species were also missing for 181, 328 and 379. [The list](../../experiments/california-codas-leads-species.txt) now comes from a program that stops if a row leaves one out.

**132 stays second in the listening order, but it is no longer called the best.** This reading is post hoc:

- **Against Cuvier's beaked whale:** its clicks come 0.40 to 0.43 s apart and centre near 42 kHz ([Zimmer et al. 2005](https://doi.org/10.1121/1.1910225), two tagged whales). Clip 132 has steps of 0.22 to 0.24 s, most of its sound below 15 kHz and nothing over the noise above 30 kHz. The other clicks in the file look the same.
- **Not excluded:** Baird's beaked whale. Its usual step is 0.23 s, with peaks near 9, 16, 25 and 40 kHz ([Baumann-Pickering et al. 2013](https://doi.org/10.1121/1.4804316)). So the step of 132 fits it, and so does that of 181 (0.21 to 0.25 s), whose clicks peak at 9.4 kHz. NOAA's nearest on this buoy is 43 h before 181 and over 12 days before 132. A listener should have this whale in mind for both.
- 68 and 249 have no other toothed whale listed within 6 h, but they stay behind 132. Other whales click all through 68, and 249 fails the measured rule.

**What this changes.** By the rule all nine stay open. By their surroundings 223 and 379 are candidates for fast trains, and 99 and 232 are weak, so we put these four last. A person should listen first to 181 together with 330, then to 132, 68 and 249.

**Two limits of this look.**

- **The hidden codas were not chosen like the leads.** A lead is a run in which the finder caught every click. The real codas went onto the sheets without that test, and eight lost clicks in the noise. So the missed bar may say more about the hidden codas than about the reader. A new sheet should put them through the finder first, and its rule should say so.
- **Other species were checked for the nine only.** We compared these nine files with NOAA's list of other species, and looked for the same step through the whole file, only now. The other proposed runs, and all runs in the score, were never checked that way.

## How much could be missed

The finder kept 36% of 3,146 planted codas, from 24% of faint ones (9–12 dB over the noise) to 42% of loud ones. The first reader then kept 86%. To reach four accepted codas in 80% of cases, an encounter needs this many whole, audible ones in the chosen files:

| Encounter | Files | Finder keeps | Codas needed |
| --- | ---: | ---: | ---: |
| 38 | 160 | 43% | 14 |
| 39 | 140 | 34% | 18 |
| 40 | 160 | 33% | 19 |
| 62 and 63 (one) | 181 | 21% | 29 |

**In seven encounters the miss rate is unknown.** Numbers 1, 2, 23, 33, 45, 59 and 66, with 20 files together, had no planted codas. Finding nothing there says even less. Neither reader accepted a clip in them.

Planted codas repeat one waveform exactly, so real ones are probably harder to find. Files were chosen for clicks, so whales that socialise without them may be missed. Rhythms unlike the published Pacific ones, three-click codas and gaps over 0.45 s were not searched.

## What would settle it

A person who knows codas should listen to clip 181 together with 330 first, then to 132, 68 and 249. The last two are from encounter 63 (CCES drift 17, 7–16 November 2018). A new test in encounter 63 needs other files of the same drift and a rule for even runs, fixed in advance. No meaning, identity or reply is claimed.
