# Which peak belongs to the fifth click on tag 140b?

**Review flag for 20 May 2018.** On [S04](../SOURCES.md#s04-may-recordings) the public timing table places the fifth click at 135.2407833 s in `sw140b_Coda_19.flac`. A stronger pulse near **135.22532 s** better preserves the timing and waveform of this series. Keep both candidates visible. No change was made to the source files.

The [Gubnitsky, Mevorach, Gero, Gruber and Diamant data](https://doi.org/10.1038/s41598-025-97009-z) include the 60 kHz mono [A15](https://drive.google.com/file/d/1QkmCfDL35eTLE6vNf59HyI46lxTiWTbp/view) and [B19](https://drive.google.com/file/d/1eaZReWQArZxxszkEoo7uT-YPMz7a9DEs/view) recordings. Worksheet rows are one-based with the header in row 1. Samples are zero-based. A15 row 12 has focal credit. B19 row 11 is marked nonfocal. These are working labels.

1. In two clip pairs from [#202](https://github.com/DenisSergeevitch/whales2human/pull/202), pair equal-length five-click starts within half a second of the median inter-tag offset, requiring a unique match in both directions. Seven of eight pairs have a spread of no more than half a millisecond across all five B minus A lags. This pair is the exception. We noticed the alternate peak before writing the [shape plan](receiver-wave-plan.md). The exercise is exploratory.
2. Use the median B minus A lag over clicks 1–4, 71,452 samples. Add it to the fifth A mark at 8,042,068. The prediction is **8,113,520**. The highest absolute deviation from the local mean in a 2 ms window is at **8,113,519**. The original annotation is at **8,114,447**. The final inter-click interval differs across tags by 15.4667 ms at the original mark, 0.0167 ms at the prediction and zero at that peak.
3. At each position, compare each of the four preceding B pulses in a mean-centered 2 ms window against the best aligned B window within ±0.5 ms. Median signed correlation is **0.887** at the prediction vs **0.616** at the annotation. The original four clicks give 0.865–0.953 against one another, leaving each one out in turn. None of forty flanks centered at offsets ±2, ±4, …, ±40 ms from the prediction exceeds 0.666. These are local comparisons in one recording. They cannot supply a population error rate.
4. Row 10 on B19 overlaps the candidate series. Its fifth mark lies 18.53 ms before our prediction. Using all seven of its clicks as templates yields 0.632 at the prediction and 0.501 at the original mark. The two candidate pulses themselves reach only 0.610 signed correlation. Several pulses per click, superposition and propagation paths remain possible. Neither amplitude nor a focal label establishes an addressee.

For review, open both source files around the last two marks, initially hiding all labels. Mark plausible arrivals independently at native resolution. Compare their waveform polarity, pulse patterns and continuity with adjacent clicks of *both* series. Preserve unresolved alternatives. A different choice within one click does not add a sixth click to the coda.

## Replay

Python 3.12, NumPy 2.3.5, xlrd 2.0.1 and FFmpeg. Use the [S04 folder links](../SOURCES.md#s04-may-recordings) to place `sw140a_Coda_15.xls`, `sw140b_Coda_19.xls` and `sw140b_Coda_19.flac` in D. Independent source terms apply. The program verifies all three hashes.

```sh
python3 -IB experiments/receiver_wave.py "$D" out
```

The output table lists the two positions, controls and diagnostic comparisons. See the [independent envelope and RMS measurements](arrival-review.md). Local research by @yes-i-like-pina-coladas with Codex, December 2026. Parent studies [#14](https://github.com/DenisSergeevitch/whales2human/pull/14) and [#293](https://github.com/DenisSergeevitch/whales2human/pull/293). The April 2014 and March 2015 records concern different animals or occasions. This event cannot confirm their paths.
