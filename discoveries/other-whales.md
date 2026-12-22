# What other whales, old tapes and our detectors teach us

T-1574 · @crimeacs · [#1574](https://github.com/DenisSergeevitch/whales2human/pull/1574) · 2026-12-22

**Mostly exploratory. None of this shows that a call changes what another whale does.** While building [OpenWhale](../SOURCES.md#s1574o-openwhale-findings) we measured blue, fin, humpback and sperm whale recordings, trained detectors and fell into several traps. This page keeps what could change a test here. Counts are calls, clips or recordings, never whales. AI models checked some of them. No marine scientist has.

## Sperm whale recordings

| What we saw | What it changes here |
| --- | --- |
| **Old tapes can be wrong by a factor of two.** Some Watkins clips carry tape-speed notes. A tape copied at half speed halves every pitch and doubles every gap. | Drop those clips before measuring pitch or tempo. It adds to the tape warning in [T-1421](../theories/current/tempo-decades.md). |
| **Some clips filed as sperm whale are something else**, such as an underwater pinger and hammering on a ship's rail. Of 1,313 clips, 25 repeat another one. | Compare waveforms for copies before counting, and look at outliers first. |
| **Ship sonar at 38 kHz can pass for clicks.** It moved the middle pitch of our first California set from 6.6 to 1.7 kHz. | Check 36 to 40 kHz for steady pings where the sample rate allows it. |
| **Most click energy lies between 2 and 15 kHz.** Half of it lies below 4.6 to 7.2 kHz, depending on the region (15,551 clicks and echoes, 20 sets). | Not evidence that populations differ. Recorder, direction and click type differ too, and [clicks heard from the side differ from those heard head-on](https://doi.org/10.1121/1.1586258). |
| **Monterey samples show no more coda-like patterns than chance.** See [#1568](https://github.com/DenisSergeevitch/whales2human/pull/1568). | Look elsewhere first for new codas. |

We also asked what our own detector input keeps. With made-up codas, rhythm, tempo steps of 6 ms per gap and the `a` and `i` vowels could still be told apart every time. Pulse spacing inside a click got harder (93% before, 89% after, where 50% is guessing), and all phase was gone. **So measure pulse spacing and click shape on the original recording, never on detector input.**

## Other whales

| What we saw | What it changes here |
| --- | --- |
| **Blue whale song in Monterey Bay gets lower every year:** 45.6 Hz in autumn 2015, 43.1 Hz in autumn 2026, or −0.24 Hz a year (−0.25 to −0.23). It is a rough measure from one microphone. [Rice et al. 2022](https://doi.org/10.1371/journal.pone.0266469) found −0.27 Hz a year off Southern California, and no theory explains it fully. | Whales can shift a call together over years. A rule fixed on old recordings can fail on new ones for that reason alone. The matching sperm whale question is [T-1421](../theories/current/tempo-decades.md), where no shift has been shown. |
| **That drift hid calls from our own detector.** Its pitch range started too high. Widening it raised the count from 529,626 to 581,054. | Check whether a fixed cutoff loses calls over the years before reading a change in counts. |
| **Blue whale calls are most often 53 s apart** (5.3 times chance) and fin whale pulses 41 to 45 s apart (2.9 times). Pairs can mix whales. | One singer's steady rhythm puts calls at a fixed delay after another call. A reply test must beat the caller's own rhythm. |
| **Humpbacks were detected 1.66 times as often at night** at equal loudness (1.60 to 1.72). Fin whales were not (0.98). The detector may do worse by day. | Match time of day when comparing calls before and after an event. |
| **Bigger toothed whales sound lower:** rank correlation −0.67 across 17 species, p = .006, and −0.65 without the sperm whale. Related species were counted as independent. | Background only. It says nothing about size within a species. |
| **Can whales hear phase?** We found no test on sperm or baleen whales. Bottlenose dolphins are sensitive to it in echoes ([2018](https://doi.org/10.1007/s00359-018-1309-6), [2023](https://doi.org/10.1121/10.0019717)), though one dolphin [failed in 2013](https://doi.org/10.1121/1.4770250). | Wave shape could matter, but this is sonar and not communication. An idea about phase needs its own evidence of hearing. |

## Lessons for anyone building a detector

| What we saw | What it changes here |
| --- | --- |
| **A search that finds nothing may be blind.** Our first coda search flagged only 1% of quiet minutes with ten real codas planted in them. | Report how many planted signals a search finds next to every “none found”. |
| **A second check is not always a second opinion.** On Antarctic blue whales ours repeated 84% of the network's mistakes and lost more real calls than false ones. On fin whales it helped. | Test whether two methods fail on the same cases before calling them independent. |
| **Cutoffs do not travel well.** On three unseen sites, cutoffs chosen elsewhere scored 0.50. The best cutoff for each site would have scored about 0.60. | Freeze the cutoff, then report every site separately. |
| **Sample rate decides what a model can hear.** Google's whale model found 59 of 60 known humpbacks at 16 kHz and 19 of 60 when the sound stopped at 2.5 kHz. | Check the bandwidth of a recording before trusting a model's silence. |
| **Training on a detector's own guesses did not help** (0.597 against 0.602). Weak guesses had been treated as certain. | Never score a rule on labels that the same rule helped make. |
| **Clean made-up tests mislead.** One matching method won 81% to 19% on made-up calls, but was not clearly ahead with real song in real noise. | Plant signals in real recordings. |

## What you can repeat

The blue whale trend and call counts come from a public table: [commands and expected output](../experiments/README.md#blue-whale-pitch-by-year). The other rows are summaries of our own work. Their limits are in the [OpenWhale findings list](https://huggingface.co/datasets/crimeacs/OpenWhale/blob/25421aa29dc35791a5f2c7da71677c199b0f6419/FINDINGS.md), but the scripts are not in this repository, so treat them as leads and not as replicated results.

**What would change this page:** a second microphone with the same blue whale trend, hand labels for the day and night comparison, or a hearing test on any large whale.
