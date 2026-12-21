# A hidden second click defeats all 17 smoothness rules in two additional blocks

T-994 · [#994](https://github.com/DenisSergeevitch/whales2human/pull/994) · @weals-theater with OpenAI Codex

[Initial plan](https://github.com/weals-theater/whales2human/commit/898718c03d75dec9358639405ab8eb144a5233a4)
· [Additional plan](https://github.com/weals-theater/whales2human/commit/3d4b45faa052a8b3d62446374e35d1ad6c14c387)
· [Replay](../../experiments/README.md#locating-one-hidden-mark)
· [Independent check](../../experiments/hidden_position_check.py)

**When we hide one click, favoring a smoother reconstruction often
helps locate it. The advantage depends on which click we hide.**
Twelve of 17 rules passed on Dominica and Pacific tables. Four of
those twelve then lost on average at one birth encounter. All 17
lost to picking the longest pause when the second click was hidden
in either additional block. These are simulated edits. Nothing here
establishes the presence of a missing click in a recording.

## What can be guessed from six visible marks?

Start with seven marked clicks. In five separate trials remove click
2, 3, 4, 5 or 6, adding its two adjacent gaps. The question is which
one of five visible gaps contains that hidden mark. Guessing uniformly
scores 20%. The reference always chooses the longest visible gap.

For each possible position, split that gap equally and score the
resulting six gaps. Pick the smoothest reconstruction. For example,
visible gaps of 80, 80, 160, 80, 80 become six equal gaps when
we split the middle one. This synthetic example also favors the
longest-gap reference. A genuine tempo shift could instead make a
long undivided gap look like a pair. A hidden mark away from the
midpoint can also invalidate the equal-split assumption.

- Normalize by total duration. Work on these shares and separately
  on their natural logs. Step takes adjacent differences. Bend
  takes differences of successive steps. Skip compares entries two
  apart. Abs sums absolute values, sq sums squares and max takes
  the largest magnitude. The relative rule sums absolute adjacent
  differences divided by the sum of each pair.
- Use the least score. Share credit uniformly within the larger
  of 1e-14 and 1e-12 times the absolute optimum. Use the same tie
  rule for longest. Give equal weight to hidden positions, then
  calls within dates, then dates. No training or intact gaps
  available to the decision. Eligibility conditions on seven marks.
- [#586](https://github.com/DenisSergeevitch/whales2human/pull/586)
  asked which of two openings had an omission.
  [#986](https://github.com/DenisSergeevitch/whales2human/pull/986)
  forecast sensitivity to two possible edits. Here exactly one
  omission is known and the location is unknown.

## Original test

Start with two archives already studied for other purposes.
[Sharma et al. S01](../../SOURCES.md#s01-dominica-dialogues) gives
961 calls on 63 dates from 8,719 rows after excluding 7,747 short,
two invalid and nine on singleton dates. [Hersh et al. S02 v2](../../SOURCES.md#s02-pacific-codas)
gives 6,485 calls on 206 dates from 24,237 after 36 invalid dates,
17,704 short calls and 12 singletons. Follow
[#983](https://github.com/DenisSergeevitch/whales2human/pull/983)
for the first six positive contiguous gaps. Removing all Pacific
dates with GAL or blank locations leaves 2,214 calls on 93 dates.

Longest scores **87.90% and 82.09%** respectively, 73.49% without
those Pacific dates. Tables give accuracy in percent and gains in
percentage points. Paired columns follow the two source columns.
Lower limits use 19,999 paired resamples of dates within each
archive, seed 4751, percentile fraction 0.05/34 for the 17 rules
on two archives. These approximate simultaneous limits assume
exchangeable dates. Shared animals can violate that assumption.

| Rule | S01 | S02 | Gains | Lower limits | No GAL gain | Initial |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Share step abs | 95.19 | 90.58 | +7.29 / +8.49 | +3.29 / +6.18 | +12.98 | Pass |
| Share step sq | 94.01 | 90.13 | +6.11 / +8.04 | +2.68 / +5.88 | +12.37 | Pass |
| Share step max | 91.85 | 89.39 | +3.95 / +7.30 | +1.27 / +5.31 | +11.55 | Pass |
| Share bend abs | 92.86 | 91.89 | +4.96 / +9.80 | -0.29 / +6.82 | +17.01 | Open |
| Share bend sq | 93.09 | 91.99 | +5.19 / +9.90 | +0.42 / +6.95 | +17.01 | Pass |
| Share bend max | 91.24 | 90.87 | +3.34 / +8.78 | -0.83 / +6.02 | +15.17 | Open |
| Share skip abs | 91.54 | 85.45 | +3.64 / +3.36 | +1.17 / +2.00 | +6.12 | Pass |
| Share skip sq | 90.66 | 85.20 | +2.76 / +3.11 | +0.62 / +1.97 | +5.45 | Pass |
| Log step abs | 95.30 | 91.51 | +7.40 / +9.42 | +2.97 / +6.83 | +15.10 | Pass |
| Log step sq | 95.33 | 91.45 | +7.43 / +9.36 | +3.16 / +6.73 | +15.77 | Pass |
| Log step max | 92.67 | 88.93 | +4.77 / +6.84 | +0.98 / +4.43 | +12.73 | Pass |
| Log bend abs | 91.90 | 90.59 | +4.00 / +8.49 | -1.91 / +5.68 | +14.81 | Open |
| Log bend sq | 92.29 | 90.49 | +4.39 / +8.40 | -1.10 / +5.54 | +14.97 | Open |
| Log bend max | 91.35 | 88.80 | +3.45 / +6.71 | -1.73 / +4.00 | +12.75 | Open |
| Log skip abs | 90.97 | 84.85 | +3.07 / +2.76 | +0.38 / +1.24 | +5.58 | Pass |
| Log skip sq | 90.88 | 85.57 | +2.98 / +3.48 | +0.53 / +1.96 | +6.81 | Pass |
| Relative | 95.28 | 90.91 | +7.38 / +8.82 | +2.83 / +6.29 | +13.86 | Pass |

Both archives exceed 30 calls on five dates. All 17 rules gained
on average, after every one-date omission, on the three central
positions combined and in the no-GAL repeat. Five have a nonpositive
S01 lower limit and stay open. Twelve met every planned condition.
These are correlated tests of one idea.

For the first listed rule, leaving out one date gives gains of
6.63–7.46 and 8.23–8.58 points respectively. By hidden click
2 through 6 the gains were +1.47, +8.01, +10.97, +11.30, +4.70
in S01 and +14.08, +15.97, +9.97, +3.36, −0.95 in S02. On S02
line 93 with click 5 hidden, only the reference among these two
choices was correct. A strong mean can hide a vulnerable position.

## Two additional blocks

After seeing the original scores, freeze all 17 rules for another
test under the second plan. Their timing data had already been
examined in [#993](https://github.com/DenisSergeevitch/whales2human/pull/993).
Do not promote rules based on these results.

- [Aluma et al., CETI, DSWP and Haifa S05](../../SOURCES.md#s05-birth-encounter)
  gives 386 eligible calls of 5,731 on 8 July 2023. The 17 segments
  form one encounter. Ignore the whale column.
- [CETI, DSWP and Haifa S62R](../../SOURCES.md#s62r-remote-codas)
  gives 146 of 919 rows from 17 of the 20 additional CETI23 sheets.
  Take first-sheet marks. Compare complete equal-length trains
  across files, starting with the twelve from #983 and continuing
  by filename. Exclude a later possible copy if every gap differs
  by less than 2 ms. None removed. The separate CETI22 file gives
  one of 91, below two. Capture dates are unconfirmed. The CETI23
  gaps already have whole-ms resolution.
- Pool calls within each block. Use the same five positions. Longest
  scores **84.82% and 62.81%**. Minimum shows the lowest gain after
  omitting one recording segment or file. Central combines hidden
  clicks 3–5. Second means hiding click 2. Omission sensitivity
  cannot estimate uncertainty across dates.

| Rule | S05 | CETI23 | Gains | Minimum | Central | Second |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Share step abs | 87.62 | 73.90 | +2.80 / +11.10 | +2.05 / +5.84 | +6.82 / +14.16 | -5.31 / -5.14 |
| Share step sq | 86.84 | 72.60 | +2.02 / +9.79 | +1.29 / +4.85 | +5.27 / +10.16 | -4.53 / -1.03 |
| Share step max | 85.95 | 72.21 | +1.13 / +9.41 | +0.18 / +4.09 | +3.04 / +9.23 | -3.71 / -0.23 |
| Share bend abs | 84.04 | 71.85 | -0.78 / +9.04 | -1.58 / +3.96 | +6.99 / +16.78 | -14.90 / -16.78 |
| Share bend sq | 83.11 | 71.64 | -1.71 / +8.84 | -2.35 / +3.47 | +4.84 / +14.95 | -13.08 / -14.04 |
| Share bend max | 81.01 | 69.86 | -3.81 / +7.05 | -4.60 / +1.88 | +4.15 / +11.64 | -12.82 / -12.67 |
| Share skip abs | 85.18 | 68.42 | +0.36 / +5.62 | +0.00 / +3.17 | +2.33 / +5.02 | -4.02 / -4.45 |
| Share skip sq | 85.34 | 66.71 | +0.52 / +3.90 | +0.18 / +1.88 | +2.07 / +1.94 | -2.98 / -1.03 |
| Log step abs | 86.68 | 73.42 | +1.87 / +10.62 | +1.03 / +5.54 | +6.39 / +15.07 | -6.61 / -9.59 |
| Log step sq | 86.42 | 71.92 | +1.61 / +9.11 | +0.65 / +3.47 | +5.79 / +11.07 | -5.31 / -7.19 |
| Log step max | 84.79 | 71.58 | -0.03 / +8.77 | -1.11 / +2.44 | +3.22 / +9.61 | -4.62 / -4.22 |
| Log bend abs | 82.85 | 70.62 | -1.97 / +7.81 | -3.11 / +1.88 | +6.82 / +17.58 | -17.75 / -19.52 |
| Log bend sq | 81.24 | 68.77 | -3.58 / +5.96 | -4.63 / -0.10 | +4.84 / +16.32 | -17.49 / -25.68 |
| Log bend max | 79.82 | 66.10 | -5.00 / +3.29 | -6.16 / -3.76 | +2.76 / +11.64 | -16.32 / -25.68 |
| Log skip abs | 83.21 | 65.75 | -1.61 / +2.95 | -1.99 / +0.50 | +2.42 / +5.59 | -10.23 / -11.99 |
| Log skip sq | 84.15 | 63.01 | -0.67 / +0.21 | -1.06 / -3.07 | +1.04 / +0.57 | -5.05 / -11.30 |
| Relative | 86.74 | 72.88 | +1.92 / +10.07 | +0.94 / +4.65 | +6.48 / +15.41 | -7.38 / -11.30 |

Nine rules lost on S05, including four original passes. Share bend
sq, log step max and both log skip rules are those four. Eight
passed initially and gained in both extra blocks. Seven of these
keep a strictly positive gain after every file omission. Share
skip abs ties after one S05 omission. Three other methods can
lose after dropping one CETI23 file.

The central three positions favor all rules on both blocks.
Every rule loses at click 2 on both. For the first listed rule,
the S05 losses at clicks 2 and 6 were 5.31 and 1.17 points. In
CETI23 the 5.14 point loss at click 2 contrasts with a 30.48
point gain at click 5. One counterexample is CETI23-038, sheet
row 9 with click 6 hidden. Longest was correct and the first
rule missed. An edge has only one neighboring gap to constrain
a split. Natural changes in tempo are another plausible source of
error. The experiment cannot separate those explanations.

## Check and limit

An independent scalar implementation reconstructs exact decimal
clocks, removes a mark and inserts trial midpoints. Every candidate
choice including tie weights agrees on 670,140 decisions and
47,880 more in the additional blocks. The original calculation
also checks the row sets, date omissions and bootstrap bounds by
resample counts. The extra blocks reuse the #993 row selection and
check choices with the scalar version. All five edits from each call
are dependent. The same animals may recur across sources.

Future tests should compare blinded audio annotations with known
misses, including intact calls to measure false alarms. Equal
omission risk across positions is artificial. A method for finding
a guaranteed omission cannot tell us if an omission occurred,
whether a whale responded or what the clicks mean.
