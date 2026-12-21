# Whole milliseconds and the order of six intervals

T-986 · [#986](https://github.com/DenisSergeevitch/whales2human/pull/986)
· @weals-theater with OpenAI Codex · 21 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/commit/bb5b97423a2f4b7afa241efa3a987949007b87f2)
· [Replay](../../experiments/README.md#remote-waveform-peaks)
· [Code](../../experiments/remote_peaks.py)

**Direct millisecond rounding changed neither landmark in any of
20 calls timed on the original recordings.** One call acquired
a tie at some grid offsets when rounding click times instead.
That example disappeared with a second peak definition.

## Why go back to the recordings?

In [#983](https://github.com/DenisSergeevitch/whales2human/pull/983)
the eligible 2023 worksheets already use whole milliseconds.
Rounding them again can never show the loss of finer distinctions.
We asked whether this hides changes in the positions of the longest
gaps or in the number of strict interior maxima. The original
[#975](https://github.com/DenisSergeevitch/whales2human/pull/975)
1% transfer question needs at least 30 calls and five dates per
panel. Only a descriptive search for a changed case was possible
here. Neither detector found the proposed example under direct
rounding. The earlier May study
[#972](https://github.com/DenisSergeevitch/whales2human/pull/972)
used two different dates and studied exact repeats.

## Selection

Use [S62R](../../SOURCES.md#s62r-remote-codas), twelve first sheets
from the [#126](https://github.com/DenisSergeevitch/whales2human/pull/126)
inventory. The date lookup in the code uses the unique calendar
date per trimmed recording name among first-click entries in the
[S120 workbook](../../SOURCES.md#s120-dominica-pulse-intervals).
The #983 reader repeats this lookup. No clock join or pulse
measurement is needed. All eight source dates are separate from
the earlier S01 and S02 dates. Other tests used the same recordings,
including #126. The worksheet results were known before retiming.

From 174 rows, 153 fail length or positivity. Keep at least seven
marks and the first six positive gaps. In file and row order,
skip a later same-date row on another sheet if all gaps agree to
strictly less than 2 ms and counts agree (zero removed). Drop the
one remaining call on 1 March, a singleton. Keep all remaining
20 calls across five dates and seven WAVs. One row per marked
call. No competing sheet mark within 2 ms of the selected marks
was found in #983. No inference about unmarked clicks, callers,
listeners or independent animals.

## Two clocks

Use the native 96 kHz mono integer samples at times i/96000 s
with the first at zero. For each of the first seven worksheet
times take the maximum absolute sample within 144 samples either
side. Also try the sum of 21 squared successive differences
centred on a candidate, the right sample indexing each difference.
Break ties toward earlier samples. Require positive scores at
least four times the median at 16 flanking locations 5–12 ms
either side of the selected peak. Require a full increasing
sequence and complete windows. Repeat at −17 and +17 ms to
challenge selection of secondary pulses. All original trains
were recovered with each method, using 140 marks per method.

For the first six sample gaps retain every position tied for
longest. Count strict local maxima at positions 2–5. Compare with
the same labels after rounding each gap to the nearest millisecond
(half upward). Separately, round the times of the seven peaks on
one common millisecond grid, then difference. Average the change
indicator over all offsets. Times are on the sample lattice,
so the indicator is constant inside each of 96 equal offset cells.

| March date | Calls | Any rival on either method | Changed by gap rounding, either method | Longest changed by time rounding, absolute peak |
|---|---:|---:|---:|---:|
| 2 | 2 | 1 | 0 | 0 |
| 3 | 4 | 0 | 0 | 0 |
| 4 | 5 | 0 | 0 | 0 |
| 13 | 7 | 2 | 0 | 6 / 672 cells |
| 15 | 2 | 2 | 0 | 0 |

Both native labels agreed with the worksheet on all 20 calls for
both methods. Absolute peaks gave 0 negative and 2 positive-shift
matches. Energy gave 1 and 4. Treating the five calls with a rival
as missing leaves 15 stable examples, none from 15 March. Allowing
each missing result to go either way bounds either direct change
rate between 0 and 35.71% with dates weighted equally. These are
limits on the observed sample under ambiguity, not confidence
limits. One date has no clean example.

**CETI23-225, first sheet row 41.** The first two absolute-peak
gaps were 21,498 and 21,356 samples. Their difference of 142
samples exceeds a millisecond. Rounding each gap separately gives
224 and 222 ms. Rounding the times instead gives a tie in 6 of
96 offset cells. The five-date average change rate for longest
positions is 0.1786%, zero without 13 March. There is no change
under the energy method or for maxima at any offset. The example
is conditional on the detector. It does not authenticate a
particular sound path or change the original labels.

Codex checked both pickers by direct integer methods against
array calculations, and recomputed the offset integrals using
every cell midpoint and separate label code. The date assignments
and selected row list were checked against #983. The underlying
source is the same for the two methods. To resolve generalization,
seek more dated calls with finer original marks and independently
verified arrivals. No progress stage changed.
