# A finer delay estimate leaves the large errors in place

@alitsvin with Codex · exploratory · [Frozen plan](id-grid-plan.md) c284d3a14
· [Replay](id_grid.py)

**The numerical check passed on both dates.** At 44.1 kHz, fitting a
parabola around the strongest autocorrelation peak reduced mean absolute
error against a dense reading of the same sound by 3.63 and 4.98 µs.
All 17 file means improved. Four of 216 rows still missed by over 100 µs.
A small correction around one peak cannot recover a distant peak.

## Equal weight per file

Errors in microseconds. Reverse applies the same correction with its
sign flipped. The last column drops each file in turn within its date.

| May 2018 | Files | Integer | Refined | Reverse | Native 60 kHz integer → refined | 44.1 kHz gain on deletion |
|---|---:|---:|---:|---:|---:|---:|
|20|9|20.58|16.95|24.41|8.38 → 4.73|3.49–3.75|
|23|8|14.41|9.44|19.63|7.36 → 4.40|4.51–5.43|

The target was at least 1 µs on each date, positive gain on every
deletion and no increase above 100 µs. A file with just one retained
row carries the same weight as a file with 29 on May 23. Giving each
row equal weight also reduced the mean on both dates.

## Rows and exclusions

Each row uses four marked clicks. Entries under mean and median show
integer → refined absolute error at 44.1 kHz in µs. Counts exceeding
50 and 100 µs were identical between methods for every file. They
flag possible peak switches without identifying a physical cycle.

| File or date | Kept / total | Clipped | Near mark | Too few or unordered | Mean | Median | >50 | >100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|140a-2|18/32|13|1|0|12.66 → 8.82|3.86 → 0.41|2|0|
|140a-3|12/16|4|0|0|21.20 → 18.14|6.10 → 0.43|3|0|
|140a-15|8/17|8|1|0|73.89 → 69.88|5.42 → 0.63|1|1|
|140a-16|16/23|6|0|1|18.61 → 15.32|4.67 → 0.78|3|0|
|140b-11|23/34|10|1|0|19.03 → 14.34|6.49 → 0.38|3|1|
|140b-12|16/28|12|0|0|8.34 → 5.71|3.25 → 0.40|1|0|
|140b-13|14/20|2|4|0|9.05 → 5.64|3.66 → 0.25|1|0|
|140b-14|7/10|3|0|0|3.72 → 0.20|3.51 → 0.15|0|0|
|140b-25|49/79|23|6|1|18.74 → 14.55|5.82 → 0.44|2|1|
|May 20|163/259|81|13|2|18.49 → 14.69|5.00 → 0.38|16|3|
|143a-1|1/8|7|0|0|8.42 → 0.20|8.42 → 0.20|0|0|
|143a-2|3/18|15|0|0|2.53 → 0.76|3.25 → 0.82|0|0|
|143a-3|7/25|18|0|0|4.71 → 0.60|5.22 → 0.48|0|0|
|143a-4|2/6|4|0|0|5.86 → 0.38|5.86 → 0.38|0|0|
|143a-5|6/15|9|0|0|17.62 → 13.50|7.08 → 0.79|1|0|
|143a-6|2/9|7|0|0|5.92 → 0.21|5.92 → 0.21|0|0|
|143a-7|29/54|24|0|1|15.63 → 11.77|7.18 → 1.10|3|1|
|143a-9|3/5|2|0|0|54.61 → 48.07|77.28 → 70.64|2|0|
|May 23|53/140|86|0|1|15.01 → 10.84|6.45 → 0.79|6|1|

No boundary or constant exclusions occurred. The clipping screen
excluded near-rail samples anywhere in the padded windows. It removed
86 of 140 May 23 rows, limiting transfer to louder recordings.

## What this checks

Use [S04](../SOURCES.md#s04-may-recordings) by Gubnitsky, Mevorach,
Gero, Gruber and Diamant (2025), CETI and DSWP. The [plan](id-grid-plan.md)
specifies the files, thresholds, filtering and sample grids. Exclude
overlapping second views from the main comparison. After a common
18 kHz low-pass, average the absolute energy-normalized autocorrelations
of four 10 ms windows. Compare integer and three-point parabolic maxima
over 2–5 ms to the maximum after upsampling to 1.2 MHz. This reference
shares signal and noise with both methods. Its 0.833 µs step limits
interpretation of small residuals. Worksheet arrival marks supplied
the windows. Neither caller labels nor worksheet delays entered.

On 40 clean synthetic pulse pairs with known delays, mean absolute
error fell from 5.535 to 0.466 µs at 44.1 kHz and from 4.167 to 0.154 µs
at 60 kHz. The dense grid hit every planted delay exactly. All planted
delays lie on that grid. A second calculation using direct correlation
at both lower rates, SciPy FFT correlation on the dense grid and a
quadratic least-squares fit reproduced both date gains.

Only 9/13 rows in b19 and 15/19 in b21 survived, with four clipped
in each. Unique reciprocal matches by the first three gaps yielded
4 pairs for a15/b19 and 8 for a16/b21. This missed the 20 total and
5 per window requirements. No channel comparison was scored. The
result supports the numerical step in #1430 on reused audio. It leaves
caller identity, physical pulse spacing and receiver transfer open.
Next test calibrated pulses on independently clocked receivers.

## Replay

Python 3.11.6, NumPy 2.3.5, SciPy 1.17.1, SoundFile 0.13.1 and xlrd
2.0.2. Place the 19 original FLAC/XLS pairs under the input directory's
S04 subdirectory. The script checks the repository manifests.

```sh
python3 -IB experiments/id_grid.py ../inputs
```

Per-row error vectors and file summaries list 44.1 kHz integer, refined,
reverse, then 60 kHz integer and refined. The synthetic line adds the
dense error. Row numbers are one-based worksheet lines.
