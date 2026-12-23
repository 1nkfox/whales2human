# Did Atwood start while another five-click sequence was still sounding?

**Yes at her tag, in one specific episode.** The two original stereo clips share 139,056 identical sample frames. Atwood's marked first click comes **159 ms before** the incoming fifth. The source of the other call is not named. This is not evidence that she understood or acted on a particular word.

## Reproduce the primary measurement

Python 3.11+, NumPy and SciPy; use a data cache outside this checkout. The first command downloads 16 checksummed public files and runs two independent calculations. Without `--fetch` it runs offline against an existing cache. It fails rather than substitutes a changed or missing source.

    D=/path/to/your/external/whales-cache
    E=experiments/atwood-return-level
    python -B "$E/verify.py" "$D" --fetch

Expected: **eight** incoming series between two wearer starts, only **18.26 of 30.20 s** covered by released sound, **139,056 shared frames** in the last pair, the new first click **159 ms before the fifth** at the tag. No claim that the earlier period was silent. The envelope and the independent time-domain calculation must both pass. No waveform, pressure file, scanned figure or source table is distributed here.

**Full independent-source replay**, including the negative tests: also install `openpyxl`, `xlrd`, and system `ffmpeg`/`ffprobe`. With downloaded inputs, several minutes; the full out-of-repository cache is about 0.7 GB. The command prints each completed stage and checks the reported biological counts, allowing floating-point tolerance on continuous measurements.

    python -B "$E/verify.py" "$D" --fetch --full

## What would we be tempted to get wrong?

- **Waiting in silence?** Seven preceding incoming trains contain no equally strong *recorded* start. Four genuine starts elsewhere in the deployment were themselves as weak by normalized scores; the biggest gap in the released audio is 2.79 s. We cannot infer silence. [Source-to-waveform match and bounds](METHODS.md#repeat-the-measurements) · [missed quiet starts](METHODS.md#could-the-same-entrance-have-been-missed-a-few-seconds-earlier).
- **Telling her to surface?** Already five minutes before the focal train, she was rising from 607 m. During another dive that day, her own broad 1+1+3 with the same spectral class occurred on both descent and ascent. Independent code reproduced all 59 eligible wearer marks: 37 descending, 16 ascending, six ambiguous. [Whole-dive count and source precision](METHODS.md#count-the-whole-observed-dive-not-just-two-selected-examples). [T-1155](../matched-phase.md) had previously observed the same class on both legs using four other calls in this same dive.
- **Counting replies?** During that later dive, after excluding bout edges, 15/54 starts overlapped another five. Shifting the other tracks four seconds later produced **22/54 apparent overlaps**. The count alone does not reveal which were intentional replies. [Clock-displacement control](METHODS.md#a-clock-displacement-control-overlapping-does-not-on-its-own-demonstrate-answering). Independent 2018 files showed no stable excess against matched no-marked-cue windows. [Separate-date comparison](METHODS.md#separate-date-comparison).

**What did a different whale actually do?** On 26 March, Fork was already ascending both at a recorded 1+1+3 and at a different 2+3 about 20 s later. Her own onset was just before the first sound but after the second. Among eight other dates only five appropriately comparable pairs survived, all from Fork. This does not tell us those sounds mean the same thing. [Case, comparison, and selection limits](METHODS.md#a-marked-sound-versus-another-sound-during-comparable-movement).

[Reader summary](../../theories/current/atwood-return-level.md) · [complete rules, source versions, licences, thresholds and counterexamples](METHODS.md) · [independent 2005 named pair](HISTORICAL.md) · [run log and continuation](../../runs/2026-12-23-atwood-return/REPORT.md) · [validation](../../runs/2026-12-23-atwood-return/VALIDATION.md).

**Credit.** Field data and annotations: the Dominica Sperm Whale Project, Shane Gero and the original observers. The full methods credit the original authors of each recording, annotation and study. Repeated excerpts, two recorders at one event and independent code are **not independent observations**. No claim of a new whale word or a change in discovery stage.
