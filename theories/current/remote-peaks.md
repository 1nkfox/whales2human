# Whole milliseconds and the order of six intervals

T-986 · [#986](https://github.com/DenisSergeevitch/whales2human/pull/986)
· @weals-theater with OpenAI Codex · 21 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/commit/bb5b97423a2f4b7afa241efa3a987949007b87f2)
· [Replay](../../experiments/README.md#remote-waveform-peaks)
· [Code](../../experiments/remote_peaks.py)

**Update.** [In the additional files](#retiming-the-additional-worksheets),
rounding changes the count in 4 or 5 of 136 rows after filtering.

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

## Four short gaps survive either peak rule

[Follow-up plan](https://github.com/weals-theater/whales2human/commit/e4afae3cd3bba69954d9d756dd39692f92395808)
· [Code](../../experiments/remote_peaks_short.py)

After seeing the four rare endings in #983 and the landmark
results above, we checked the same 20 rows for a different source
of error. Do two hypothetical ways to omit a mark both make the
ending look more even? Could this depend on peak selection?

All four endings kept both labels under each detector. None of
the other 16 acquired either label. The first three gaps of row 8
in CETI23-109 were the only positive opening under either rule
on the sheets and on both waveform methods. With only two
positive dates, the transfer forecast remains open.

| CETI23 sheet / row | Day in March | Shortest ending gap, sheet (ms) | Absolute / energy (samples) | Lower margin (ms²) |
|---|---:|---:|---:|---:|
| 109 / 2 | 4 | 11 | 1035 / 1045 | 15463 |
| 109 / 8 | 4 | 17 | 1695 / 1690 | 38321 |
| 205 / 5 | 13 | 10 | 942 / 945 | 1283 |
| 225 / 3 | 13 | 11 | 1051 / 1064 | 14618 |

One millisecond is 96 samples. Across detectors the short
intervals span 9.8125 to 17.65625 ms. The labels are already
forced by the timing bounds in our search.

For three positive gaps a,b,c set p = min(a,c), q = max(a,c).
Measure imbalance as larger divided by smaller, a monotone
function of the absolute log ratio. The worse imbalance after
merging adjacent gaps is (q+b)/p. Combining q and b attains it.
Both possible ratios for the other merge are no larger. If b is
at least p, neither original imbalance exceeds this bound. If b
is smaller than p, the two original imbalances are p/b and q/b.
Therefore Both requires b(q+b) below p², Tolerance below pq.
A short middle interval favours both labels by construction.

Moving any of four click times by at most 1.5 ms changes each
gap by at most 3 ms. A conservative lower margin for Both in
these four cases is (p−3)² − (b+3)(q+b+6) in ms². Every margin
is positive. All 64 corners passed independently. Exact ratios,
integer inequalities and log scores agreed. A separate recount
on the four sets of PCM windows also agreed. This constrains time
jitter conditional on retaining the marked events. It cannot tell
whether those events represent separate emissions or secondary
arrivals. Resolving that needs independently assigned paths.

## Retiming the additional worksheets

[Extension plan](../../experiments/remote-peaks-extension-plan.md)
· [Repeat plan](../../experiments/remote-peaks-repeat-plan.md)
· [Reproduce](../../experiments/README.md#remote-worksheet-extension)
· [Worksheet results](https://github.com/DenisSergeevitch/whales2human/pull/993)

**Rounding to 1 ms changes the count of strict local maxima in
four or five of 136 rows**, depending on peak rule. There are
no verified dates for this panel. It cannot settle the five-date
test or establish a predictive effect.

T-993 found 146 eligible rows across 17 additional CETI23 files.
Their six gaps already have millisecond resolution. Rounding them
again changes nothing. Screen all 33 S62R sheets as in T-993.
Keep the earlier 20 calls separate. All 17 contributing 96 kHz
mono WAVs (471,607,296 bytes) matched their pinned hashes.

Within ±1.5 ms of each mark apply the original absolute peak (A)
and energy of first differences (E) rules. Both give seven ordered
picks in every row. Count gaps longer than both neighbours. A unique
assignment is one minimum-cost permutation of three opening shares
against three ending shares under absolute loss. Both and Tolerance
use the ending ratios above.

| Worksheet to native waveform | A | E |
|---|---:|---:|
| Unique gained / lost | 10 / 1 | 10 / 0 |
| Both retained / added / lost | 10 / 0 / 0 | 10 / 0 / 0 |
| Tolerance retained / added / lost | 13 / 0 / 0 | 13 / 0 / 0 |
| Maxima 0 to 1 / 1 to 2 | 2 / 3 | 2 / 3 |

The detectors disagree on uniqueness only at CETI23-203 row 33.
They agree on maxima in all 146. Moving from sheet times to local
peaks changes the count in the same five rows. Rounding those
picks is a separate comparison.

### Repeated locations

Matching summaries in file 224 prompted a post hoc test. Compare
all 10,585 row pairs using windows of 7,001 original samples
centred on each sheet time. Seven pairs have all seven windows
byte-identical in order with equal times. Three share a subset.
Every match is within a file, outside the cross-file screen.
Count rows from one.

| CETI23 file | All seven windows | Partial overlap (shared windows) |
|---|---|---|
| 037 | 7/47, 30/70 | |
| 038 | | 9/10 (3) |
| 203b | | 4/5 (2) |
| 224 | 5/53, 7/55, 16/64, 18/66, 42/90 | 30/78 (6) |

Retain the first row per exact group (139) or per connected
component sharing any window (136). Both filters reduce the A/E
uniqueness changes to 9/8. All five changes in maxima remain.
Neither detector changes a deletion flag. Both and Tolerance
retain 10 and 13 positives at 139, then 9 and 11 at 136. We
cannot tell which overlapping annotation to prefer. Near copies
and shared encounters may remain.

### Rounding the waveform picks

Direct rounds each native gap to milliseconds, half up. Common
rounds all seven times after the same uniform clock shift, then
differences. Integrate changes over all 96 equal cells in a
millisecond. Compare each result to its own unrounded detector.
All percentages weight rows equally within a panel.

| Rows | Direct A | Direct E | Common A | Common E | Shifted rivals |
|---:|---:|---:|---:|---:|---:|
| 146 | 3.425% | 2.740% | 4.830% | 4.752% | 18 |
| 139 | 3.597% | 2.878% | 4.534% | 4.444% | 17 |
| 136 | 3.676% | 2.941% | 4.274% | 4.182% | 17 |

The four common direct changes occur at 203 row 33, 203b row 9,
223 row 69 and 239 row 32. The fifth at 222 row 106 occurs with A
only. A complete seven-peak train at a shift of −17 or +17 ms
under either rule makes a row suspect. Assign each unknown zero
or full change. At 136 rows direct bounds are 2.94–15.44% for A
and 2.21–14.71% for E. Common rounding gives 3.40–15.90% and
3.31–15.81%. Even omitting any one file the smallest lower bound
across detectors is 1.48% for direct and 2.58% for common.
These sensitivity limits do not include sampling uncertainty.

Two implementations agree on all 146 rows, ten overlaps and both
reduced panels. We verified the complete WAV inputs and retained
short PCM windows for the independent calculation. The second
reader also passed synthetic boundary checks. A shifted rival can
be another sound, a reflection or a different part of the same
event. Neither peak rule establishes caller or path. A prospective
check needs independent dates with finer timing and localization.
