# The public Watkins Dominica audio cannot test W01 against counting and annotator cuts

**The public four-channel recordings from Dominica in the [Watkins database (S63W)](../../SOURCES.md#s63w-watkins-database) cannot settle [W01](../../discoveries/closing.md) against its two named rivals, counting and the annotator's cut.** A test that excludes both needs forecasts issued at click 12 or later, on calls cut by a frozen automatic rule from separated single sources. All the four-channel audio on the six independent scoring dates, 49.4 minutes, yields **1 clean eligible opening (18 separated)**, against about **45** needed for 20 matched forecasts. The limit is the amount and density of the audio. About 98 minutes of four-channel audio exist on 8 dates, 40 of them on the development date, and in the denser choruses few nine-click openings are free of other whales' clicks, however well the sources are separated. This is a gap in the data, not a result about W01. No discovery changes and the progress bar does not move.

@egbred · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · [Gate rule](GATE.md) · [Replay](../README.md#w01-on-watkins-audio)

## The test this would need

W01 forecasts that a rapid sequence ends within two clicks of its first gap of at least 100 ms from click nine onward. On the annotation tables it beats matched peers, but the maintainer's [review of the progress bar](../../DISCOVERY_REVIEWS.md) leaves PATTERN unsettled because *call boundaries and callers remain disputed and counting explains part of W01*. Two rivals follow:

- **Counting.** A call already long enough to stop at click 9, 10 or 11 succeeds regardless of its gaps ([#184](https://github.com/DenisSergeevitch/whales2human/pull/184), [#93](https://github.com/DenisSergeevitch/whales2human/pull/93), [#1029](https://github.com/DenisSergeevitch/whales2human/pull/1029), [#193](https://github.com/DenisSergeevitch/whales2human/pull/193), [#1177](https://github.com/DenisSergeevitch/whales2human/pull/1177)). Forecasts issued at click 12 or later, against peers at the same click, escape it. In the Dominica development table, 71 of the 74 forecasts are issued at click 12 or later, and their matched subset alone gives 49/51 against 30.00 expected ([s01_ratio.py](s01_ratio.py), our recount of the public S01 table).
- **The annotator's cut.** Where a person ended the call decides when the call "ends". A cut made by a frozen rule that never uses the 100 ms gap escapes it. [#619](https://github.com/DenisSergeevitch/whales2human/pull/619) tested the annotated ends by listening past them; this design removes the annotated end altogether.

The Watkins recordings (1984–1995) are in no W01 work, and four-hydrophone cuts let a train be one source by its arrival delays. The [gate](GATE.md) asked, before scoring, whether they hold enough material: at least **45 clean eligible openings** on the scoring dates, on at least **4 dates with 5 or more each**. An eligible opening meets the W01 rule on gaps one to eight. It is clean when no click from another source falls within 5 ms of its first nine clicks. The ratio 51/115 (matched forecasts at click 12 or later per eligible opening in S01) turns 45 openings into about 20 forecasts. Development dates are 2 April and 14 October 1990; the other six dates score. Nothing after click nine was computed for the gate.

## Counts per date

All public four-channel 40 kHz groups on every date: 37 groups of four channel cuts, listed in [groups.txt](groups.txt). The [separator](sep.py) assigns each detected click to a source by its delays to the other three hydrophones. Trains are split at 0.6 s of silence from that source.

| Date | Role | Four-channel min | Reference clicks/min | Trains reaching 9 | Eligible | Clean | Mono eligible | Projected matched (clean) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 Mar 1984 | score | 1.46 | 266 | 5 | 1 | 1 | 2 | 0.44 |
| 21 Mar 1984 | score | 3.53 | 75 | 6 | 0 | 0 | 0 | 0 |
| 15 Oct 1990 | score, seen to click nine | 6.78 | 183 | 24 | 2 | 0 | 1 | 0 |
| 19 Oct 1990 | score | 10.67 | 532 | 13 | 5 | 0 | 3 | 0 |
| 22 Oct 1990 | score | 8.24 | 715 | 28 | 6 | 0 | 5 | 0 |
| 27 Apr 1995 | score | 18.71 | 3,672 (noise) | 191 | 4 | 0 | 0 | 0 |
| **Scoring dates** | | **49.4** | | 267 | **18** | **1** | 11 | **0.4** |
| 2 Apr 1990 | development | 40.29 | 149 | 179 | 43 | 20 | 41 | (8.9) |
| 14 Oct 1990 | development, untuned | 8.25 | 267 | 40 | 3 | 0 | 9 | (0) |

"Mono" is the same detector on the reference channel with no separation. Scoring dates give 1 clean opening on 1 date, against 45 on 4. Counting every separated opening, clean or not, gives 18 and 8.0 projected forecasts. The counts do not move with a 0.4 or 1.0 s split, with time scaled by 0.926, 0.97 or 1.03, or at the hum-corrected scale. In 1995 two of the four channels carry about 3,500 impulsive detections a minute; 1995 is a scoring date, so the detector was not retuned for it.

## Why a better separator would not fix it

- **Too little audio.** Every public four-channel minute on the scoring dates was processed. On 2 April 1990, the sparsest chorus and the date the separator was tuned on, clean openings come at 0.50 a minute (20 in 40.3 min). At that rate the 49.4 scoring minutes would give about 25 clean openings, about 11 matched forecasts, and at most 2 dates with 5 (1995 with 9.3, 19 October with 5.3). The long single-channel cuts on some of these dates cannot be separated by delays at all. Even if the 30.3 minutes of 20 March 1984 all had four channels and kept the rate of its 1.46 four-channel minutes (1 clean opening), they would give about 21 clean openings on that one date; the gate needs 4 dates.
- **Too dense.** A nine-click W01 opening spans about 0.25–0.5 s. Clean openings need that span free of other sources. If other sources' clicks fell at random at each date's attributed rate, a 0.37 s span would be free 48% of the time on 2 April 1990 (observed: 20 of 43 eligible openings clean, 47%), but only 6% on 19 October and 13% on 22 October 1990, and never in 1995. A perfect separator changes which click belongs to whom, not whether another whale clicked inside the span.
- **The recovery control.** Synthetic 12-click trains built from real four-channel clicks were injected at new source positions into development audio only (below). The separator keeps 62% of fully detected trains intact, three times the first tracker. Half of the injected trains lose at least one of their first nine clicks at detection, before separation starts: weak clicks, or overlaps with chorus clicks, and an overlapped opening is not clean by definition. If the separator lost real trains at the same rate, a perfect one would raise the 18 separated openings to about 29 (13 forecasts), most of them not clean.
- **A lower threshold** (K = 12 instead of 20) lowers the development-date yield to 32 eligible and 11 clean.

Accepting openings that are not clean would need a mis-assignment rate validated on those same dense dates. That would let the separator's attribution of overlapping clicks draw the call boundary, which is the cut rival in another form.

## Recovery control (synthetic injection)

[inject.py](inject.py) cuts per-channel waveforms of a strong real click at its matched arrivals and builds 12-click trains from them: delays shifted by up to ±15 ms per channel (a new source position), pace 32–58 ms with 5% jitter, amplitude log-uniform from 0.25 to 1. Five development groups (seeds fixed in the replay) received 118 trains. Both trackers ran on the same injected audio.

| Injected trains | v4 separator | First tracker |
| --- | ---: | ---: |
| Clicks 1–9 all detected | 58 / 118 | 58 / 118 |
| One source, train intact, opening eligible | **36** (62% of detected) | 12 (21%) |
| … and clean | 29 | 9 |

The gate had asked for 80% of known coda clicks re-found. That needs annotated codas aligned to these tapes ([S28V](../../SOURCES.md#s28v-caribbean-repertoires)), which could not be fetched by script. The synthetic control misses the bar too: 62% given detection, 31% overall.

## Time base

Watkins cuts carry tape-speed and labelling problems. [#63](https://github.com/DenisSergeevitch/whales2human/pull/63) needed scales of 1.055–1.095 to align S28V codas with these tapes. W01's thresholds are absolute (15, 30–60, 100 and 230 ms), so the time base was checked three ways.

**Mains hum** ([hum.py](hum.py): 20 s blocks, harmonic comb of 8 lines with its fundamental at 45–70 Hz, a block kept at 6 dB or more, every channel read at 40 kHz).

| Tape | Date | Groups with stable hum | Hum (Hz) | Speed factor against 60 Hz |
| --- | --- | ---: | --- | --- |
| 84016, 84018 | 20 and 21 Mar 1984 | 0 of 4 | none | |
| 90007 | 2 Apr 1990 | 2 of 2 | 58.97 and 60.31 | 0.983 and 1.005 |
| 90008 | 2 Apr 1990 | 3 of 3 | 58.68–59.15 | 0.978–0.986 |
| 90009, 90010, 90011 | 2 Apr 1990 | 6 of 6 | 58.93–59.10 | 0.982–0.985 |
| 90033 | 14 Oct 1990 | 0 of 1 | none | |
| 90039 | 14 Oct 1990 | 2 of 2 | 62.77–62.81 | 1.046–1.047 |
| 90043 | 15 Oct 1990 | 1 of 1 (one channel) | 61.68 | 1.028 |
| 90046 | 19 Oct 1990 | 0 of 6 | none | |
| 90065 | 22 Oct 1990 | 6 of 7 | 61.91–62.51 | 1.032–1.042 |
| 95001 | 27 Apr 1995 | 4 of 5 | 60.05–60.09 | 1.001 |

A channel counts when it keeps at least two blocks, half of its blocks, with a block SD of at most 0.1 Hz; a group's value is the median over such channels. A few 90065 channels lock onto three quarters of the line (46.4–46.9 Hz, a comb that shares every third harmonic); the median ignores them. The hum is stable within a cut (block SD at most 0.09 Hz on the 78 channels that count) but differs between cuts of one tape, by 2.3% on 90007. Three of the six scoring dates (both 1984 dates and 19 October 1990) have no usable hum and are nominal only. The gate's hum-corrected count used one factor per tape from our first gate (1.028 for 15 October, 1.040 for 22 October, 1.001 for 1995); the group values above differ from those by at most 0.8% on scoring tapes.

The lines sit at 58.7–62.8 Hz with clean integer harmonics, so the hum belongs to the 60 Hz family of the recording equipment, not to a 50 Hz grid; playback hum at Woods Hole would sit at exactly 60 Hz on every tape. If the source was exactly 60 Hz, each cut's speed error is at most 4.7%; if it was a generator a few percent off 60 Hz, the cuts are right as labelled. Nothing in the audio settles which. Either way the S28V scales #63 fitted on 90007 and 90009 (1.070 and 1.075) are not a speed error of these cuts, whose hum factors are 0.978–1.005. 90033 (#63's 1.095) has no usable hum, and on 90039 the hum factor 1.047 is close to #63's 1.055. W01 eligibility hardly moves under ±3% or −7.4% scaling, because the 30–60 ms pace window is wide.

**Header rates** ([headers.py](headers.py), first kilobyte of every Dominica FLAC by range request, against the catalogue). Two files carry a wrong rate, both on tape 90039: the multiplexed file 90039001 is 160 kHz and channel A 90039002 is 40 kHz, but both headers say 43,900 Hz. For both, frames ÷ the true rate equals the catalogue length, and 90039002's hum reads 68.89 Hz at its header rate against 62.76 Hz on its siblings (68.89 × 40,000 / 43,900 = 62.77). Read at face value, 90039002 compresses time by 1/1.0975. The separator reads every channel cut at 40 kHz, whatever its header says. The 90039002 header was found by vezmenov in [#63](https://github.com/DenisSergeevitch/whales2human/pull/63); that the multiplexed 90039001 carries the same wrong header is new. Elsewhere in the item, only three short cuts (5802100M, 5802100R and 5802100S) have a header rate that differs from the catalogue, 40,800 against 40,960 Hz; their lengths cannot tell which is right.

**The 4/3 catalogue lengths.** On cuts digitized at the Kay rates (40,960 and 81,920 Hz), the catalogue length is exactly **4/3 of the file**, while header and catalogue rates agree. That holds for 116 of the 122 Dominica Kay-rate cuts (17 of 18 at 40,960 Hz, 99 of 104 at 81,920 Hz), and 2 more are within 15 ms. Across the whole item it holds for 2,206 of the 2,476 FLACs at Kay header rates (320–81,920 Hz), 51 more within 15 ms, and 37 cuts at 15–30 kHz. Full captures hold 1,459,200 frames. That many 16-bit words is exactly the storage of 1,945,600 12-bit samples, which at the header rate is 4/3 of the file's length, so the catalogue length looks computed from a 12-bit sample count. That is a hypothesis; a copy holding only the first three quarters of each capture would give the same lengths. The file clock is right: at the header rate the mains comb sits at 60.05–60.06 Hz on 87011001, 87011002 and 93591002, with 10.8–18.0 dB at 60 Hz against 1.0–3.8 dB at 80 Hz, where it would sit if the samples ran at three quarters of the header rate ([humcheck.py](humcheck.py)). The four channels of one 91003 capture show a weak line at 62.46–62.61 Hz (best or second-best comb), like the off-60 lines of the 1990 tapes; at three quarters of the header rate it would sit at 47 Hz, which is no mains family. Lengths taken from the catalogue for these cuts, or cue offsets beyond three quarters of a capture, should not be trusted; intervals measured in the files at the header rate are right.

Of the cuts used here, only 90039002 (development group o90039a) has a wrong header, and it is read at 40 kHz; none is a Kay-rate cut. #459's 18 paired files are all Kay-rate cuts whose catalogue length exceeds the file: by exactly 4/3 on 84014001–6 and 87011001–2, and by 1.41 on the ten short 83019 files. Its script reads the header rate, which the hum confirms on 87011, the only date with scored cases, so [its results](../../theories/current/paired-cut.md) stand. Correcting those files to the catalogue lengths would rescale them by 1.33–1.41 and break its 80–450 ms windows.

Other catalogue entries disagree with files that are themselves consistent: the rate of 84018007–9 is the four-channel total; the length of 90046006–0A is 10 s too long; 9500100Q's length disagrees with its own cue span, which matches the file; five 1995 VCR cuts (95510007, 95510009, 9551000A, 9551000C, 9551901M) carry one placeholder length; 93582004 is unresolved. 90009001 has no rate or length in the catalogue, and 84021003 has no FLAC in the item. #456 had already noted 84018 and 90046.

## Blindness log

What was looked at, by date, before the gate decision. Nothing on a scoring date went past click nine.

- **Scoring dates.** Per-group and per-date counts only: trains reaching nine clicks, eligible, clean and mono openings, the variants above, detections per channel, and the click-9 peer share (elapsed time to click nine and pace only). No per-opening file was opened and no per-train time was printed. 15 October 1990 is partly seen: our feasibility probe and the first gate tuned the detector on its group 90043 (detection counts, delay coherence, openings up to click nine).
- **Development dates.** Single clicks were printed on 2 April 1990 to diagnose the first tracker: every reference detection with its delays in 20–26 s of group 90009002–5, four clicks around 20.2–21.1 s, and the detections inside clicks one to nine of four openings. **One leak:** the 20–26 s window showed clicks 10–14 of a single-channel train starting at 20.027 s, an eligible opening without separation. Its gaps after click nine (about 53, 57 and 74 ms, then about 286 ms) were visible, so its W01 outcome is seen. 2 April is a development date and is never scored, and this train has no delays on the other channels, so it cannot be separated.
- **Inside the code.** Clicks after the ninth are used, never stored or printed, in four places: the 0.6 s silence that ends a train, the ±0.6 s support window that ranks delay candidates for clicks up to nine, echo merging (35 ms ahead) and the running state of each source. A frozen test should make the support window causal, so that a click's source cannot depend on whether its train goes on.
- **Tuning.** Detector and separator settings were chosen on 2 April 1990 and the 90043 group only. 14 October 1990 was run once, untuned. No setting changed after a scoring-date number was seen. The separator went through three versions on development audio; [sep.py](sep.py) keeps the rejected v2 and v3.
- **The replay** ([experiments/README.md](../README.md#w01-on-watkins-audio)) reran the same code on files downloaded anew from the archive and checked against their SHA-256. It printed only the aggregates above and gave the same per-date file byte for byte. Comparing runs showed one per-opening line of a development group (start time, time to click nine and pace) that differed in the fifth decimal between two runs; no outcome.

## What would settle it

Data, not method:

- **About 90 minutes of four-channel audio on at least 4 independent dates with 2 April 1990-like density** (about 150 clicks a minute), at 0.5 clean openings a minute. Denser dates need more minutes. That means the original Watkins tapes beyond the published cuts, or array recordings with at least four synchronized hydrophones from DSWP or Project CETI.
- With such data, freeze the plan of the [gate](GATE.md): forecasts at click 12 or later, cuts by 0.6 s of same-source silence, both time bases, and the pass rule stated there.
- The 2018 vertical array ([S06](../../SOURCES.md#s06-depth-and-posture), one date) is too small alone; its clear tracks are mostly regular clicks ([T-1218](https://github.com/DenisSergeevitch/whales2human/pull/1218)).

## What this cannot show

- Nothing about whether W01 holds. No outcome was computed on a scoring date.
- The projection borrows the S01 ratio of matched forecasts to openings. Automatic trains may merge codas and Watkins dates have fewer same-date peers, which could move the real number either way. With 1 clean opening, no plausible ratio reaches 20.
- The random-placement shares are an approximation; real clicks cluster. They agree with the observed 47% on 2 April 1990.
- The recovery control uses synthetic trains in development audio; it says nothing about real trains on denser dates.
- Dates are the unit. Units recur across decades in this population, so no new animals are claimed.

## Credit

- **Recordings.** William A. Watkins and colleagues made them. Woods Hole Oceanographic Institution and the New Bedford Whaling Museum curate the database (Sayigh et al. 2016), used through the Internet Archive copy `wmmsdb` under the WHOI terms: personal and academic use, no reposting. No audio or catalogue field is in this repository; cut numbers are locators.
- **This audio and its scale problem**: vsem-azamat located these coda segments in [#63](https://github.com/DenisSergeevitch/whales2human/pull/63) and found the per-tape scales; vezmenov found the 90039002 header there.
- **Four-channel timing on these cuts**: [#456](https://github.com/DenisSergeevitch/whales2human/pull/456) and [#459](https://github.com/DenisSergeevitch/whales2human/pull/459) (vezmenov), whose pinned files our inputs match.
- **Listening past the end**: the design of [#619](https://github.com/DenisSergeevitch/whales2human/pull/619) (sgordeychuk).
- **The counting ceiling**: [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) and [#193](https://github.com/DenisSergeevitch/whales2human/pull/193) (Serouce), [#93](https://github.com/DenisSergeevitch/whales2human/pull/93) (stghoul), [#1029](https://github.com/DenisSergeevitch/whales2human/pull/1029) (morethanshtern) and [#1177](https://github.com/DenisSergeevitch/whales2human/pull/1177) (aklto).
- **The two rivals** were named by the maintainer in the progress-bar review of 2026-12-21.
- **W01** and its matched-peer comparison: [discoveries/closing.md](../../discoveries/closing.md). The S01 ratio uses Sharma, Gero and colleagues' [Dominica dialogues](../../SOURCES.md#s01-dominica-dialogues).
