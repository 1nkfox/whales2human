# Plan: does the average hide a reaction to the first slow click?

Written on 2026-12-24 after a look at 2023 and before anything after a bout beginning of 2022 or 2024 to 2025 was read by us. Owner @lari4, with Claude Code (Fable 5.2). Program: [`ways.py`](ways.py). Output on 2023: [development.txt](development.txt).

## Why

[T-2038](../../discoveries/slow-click-listeners.md) by @abarsegov found that hunting whales click as much in the minute after another whale's first slow click as in the minute before: -1.0 points (-2.7 to +0.5) over 1,047 cases. Its page names what this cannot see: "This is an average. One whale may stop while another begins, and we could not see it."

An average of zero is what three different worlds give:

1. Nobody reacts.
2. Some listeners stop and others begin, and the two cancel.
3. Every listener clicks as much as before, but two listeners arrange their clicking differently, by turns where they clicked at once.

This plan tests 2 and 3 on the same tables. The idea of looking at two listeners at once comes from a research note written for @lari4 on 24 December 2026.

**Closest results.** T-2038 itself. [#2105](https://github.com/DenisSergeevitch/whales2human/pull/2105) by @karasunokami asks whether clicks from a second direction continue in the next 15 s, against earlier windows with the same recent activity. [#2570](https://github.com/DenisSergeevitch/whales2human/pull/2570) asks about the drift of direction. On tagged pairs elsewhere, [T-1755](../../theories/failed/one-sonar.md) and [T-1255](../../theories/failed/neighbour-clicks.md) saw no turn-taking in hunting clicks. None of them scores a change in either direction, or two listeners against each other, around a slow click. We share every recording with T-2038. They are not in the [encounter register](../../tools/encounter-register.md), which holds the Dominica dates only. What tells the three worlds apart: the size of a listener's change whatever its sign (rule A), and how often two listeners click at once given how much each clicks (rule B).

## Data

The tables of [T-2038](../slow-listeners/plan.md) as they are on `main`, made by @abarsegov from AEON recordings of the Northeast Channel ([S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks)): `SEASON-bouts.csv`, `SEASON-listeners.csv`, `SEASON-recordings.csv` for 2022, 2023 and 2024. No audio is read. Bouts, listeners and their directions are taken as given.

**Split, as in T-2038.** 2023 (AMAR700) for this plan. **2022 (AMAR511) and April 2024 to April 2025 (AMAR370), together, for the test.**

**Seen before.**

- 2023: everything, with both rules below and two ways to choose chance windows.
- 2022 and 2024: the published results of T-2038 and the pages of #2105 and #2570, which report averages after a beginning. The number of cases, read from the directions and the minute before a beginning only (`ways.py count`). A script that came with the note counted cases in all three seasons on 24 December; we read it, and it uses the minute before only.
- By our statement, no value after a beginning of 2022 or 2024 was read with either rule. The commits cannot prove this.

## Definitions

Copied from [`slow.py`](../slow-listeners/slow.py) unless marked *new*.

- **Step:** 5 s, the bins of `clicks_in_5s`. Bin `k` covers seconds `5k` to `5k + 5`.
- **Active:** a bin with two clicks or more.
- **Listener:** a row of `SEASON-listeners.csv` with `who = listener`: a direction with usual clicks, at least 15 degrees from every bout of the recording.
- **Beginning:** the `begin` of a bout, at least 60 s from both ends of the recording and more than 90 s after the `begin` of the bout before it in that recording. The bout before counts even when it does not qualify itself.
- **Onset bin** (*new*): `i = floor(begin / 5)`. T-2038 rounds instead and counts this bin as "after".
- **Before:** bins `i - 12` to `i - 1`. **After:** bins `i + 1` to `i + 12`. The onset bin is left out. A beginning counts only if `(i + 13) * 5` is at most the length of the recording in seconds, so that all twelve bins after are whole (*new*).
- **Chance window** (*new*): a bin `j` of the same recording with `j >= 12`, `(j + 13) * 5` at most the length, and no slow click of any bout of that recording from bin `j - 12` to bin `j + 12`. A bout fills the bins from `floor(begin / 5)` to `floor(end / 5)`. Every such bin is used. Nothing is drawn at random.
- **Week:** minutes from 1970-01-01 00:00 UTC to the start time in the recording's name, divided by 10,080, rounded down.

## Rule A: do listeners change more, either way, than by chance?

For a listener at a beginning, let `a` be its active bins before and `b` after. Its change is `|b - a| / 12`.

Its chance value is the mean of the same number over all chance windows of the recording in which this listener has exactly `a` active bins before. A listener without such a window is left out and counted. The listener is compared with itself, at moments when it had been as active.

The excess is change minus chance. A beginning's value is the mean excess of its listeners. The score is the mean over beginnings.

## Rule B: do two listeners click at once less often than by chance?

A **pair** is two listeners of one recording whose directions differ by 30 degrees or more, each with at least 3 active bins before.

For twelve bins, let `n` be the bins in which both are active and `p`, `q` the active bins of each. *Together* is `n - p * q / 12`: bins with both active beyond what their own activity gives. The pair's value is together after minus together before. Below zero means they moved apart in time.

Its chance value is the mean of the same number over all chance windows in which both have at least 3 active bins before. A pair without such a window is left out and counted.

The excess is value minus chance. A beginning's value is the mean excess of its pairs. The score is the mean over beginnings.

**Why 30 degrees.** A direction is a cluster 12 degrees wide, and clusters lie 13 degrees apart or more. One whale that moves may be read as two neighbouring directions, which would then seem to take turns. Of 805 pairs of directions in 2023, 186 lie closer than 30 degrees. We chose 30 before any score and did not vary it. Nor the 3 bins.

## Intervals

95%, whole weeks drawn 4,000 times with replacement (Python `random.Random(0)`). In each draw the sum of the values is divided by the number of beginnings. The interval runs from the 101st to the 3,900th of the sorted draws.

## What 2023 shows ([output](development.txt))

- 228 beginnings in 28 weeks, 555 listeners. 394 listeners have a matched chance window. 89 pairs at 43 beginnings have one.
- **Rule A: +0.002 (-0.019 to +0.022)** of the minute. Listeners changed as much as at other moments.
- **Rule B: -0.14 (-0.46 to +0.18)** bins of twelve. Nothing clear, and a wide interval.
- Handovers, where one bin has only the first whale active and the next only the second: -0.08 (-0.34 to +0.15) in a minute beyond chance.
- We tried one other choice of chance windows, those without a bout *beginning*. It gave -0.009 for A and -0.13 for B. We keep the stricter one, because a window holding slow clicks of a running bout is not a quiet moment.

## Rules, for 2022 and 2024 together

**A.** *A hidden reaction* if the whole interval lies above 0. *Nothing hidden* if its upper end lies below 0.032: this is what one reacting listener in ten adds (see below). Otherwise open. Fewer than 300 listeners with a matched window, or fewer than 12 weeks: no verdict.

**B.** *By turns* if the whole interval lies below 0. *Together* if it lies above 0. *Not rearranged* if the whole interval lies between -0.18 and +0.18: this is what one pair in four taking turns removes. Otherwise open. Fewer than 40 beginnings with a pair, or fewer than 10 weeks: no verdict.

Each rule is read alone. With two rules, the chance that one of them says "reaction" or "by turns" when nothing is there is about 5%.

**The idea predicts** an interval below 0 for B. **We expect** "nothing hidden" for A and "open" for B.

**It fails** for A if the verdict is "nothing hidden", and for B if the verdict is "not rearranged" or "together". "Open" for B leaves the idea untested, not refuted.

## What the test can see

On 2023 alone, with an effect put in by hand in 100 trials (`ways.py plant`):

| Share with the effect | A: score | A: interval above 0 | B: score | B: interval below 0 |
| ---: | ---: | ---: | ---: | ---: |
| none | +0.002 | | -0.14 | |
| 5% | +0.018 | 24 of 100 | -0.19 | 0 of 100 |
| 10% | +0.035 | 88 | -0.22 | 0 |
| 20% | +0.066 | 100 | -0.29 | 11 |
| 30% | +0.099 | 100 | -0.36 | 44 |
| 50% | +0.161 | 100 | -0.51 | 95 |

- **A plant:** of the given share of listeners, half click in no bin of the minute after and half in every bin.
- **B plant:** in the given share of pairs, the second whale keeps its number of active bins after and moves them to bins where the first is silent.

The test seasons have 507 beginnings and 1,035 listeners against 228 and 555, so A will see one listener in ten almost always. For B they have 144 pairs at 98 beginnings before the chance-window rule, against 143 pairs at 62. **B is weak.** It can find turn-taking only if a third to a half of the pairs do it, and its interval will probably be too wide for "not rearranged". We say so now and run it once all the same, because the tables allow no stronger test of this idea.

## What it cannot show

- **That a listener heard the slow click.** The recorder heard both whales. Their distance from each other is unknown.
- **Who the listeners are.** A listener is a direction, not a known whale. One whale may be two directions, and two whales one.
- **That a change is a reaction.** A bout may begin at a moment that is special for everyone: a change of depth, of prey, of noise. Chance windows of the same recording, matched on the listener's own minute before, take out a part of this and not all. This is the strongest other explanation of a "hidden reaction".
- **Masking.** A loud slow click hides faint clicks in its second ([the trap of T-2038](../slow-listeners/plan.md#a-trap-we-met)). After a beginning slow clicks go on every 5 to 8 s. This can make listeners look quieter and push A towards a reaction. It should not make two listeners take turns.
- **Directions use the whole recording.** A direction becomes a listener if it has enough usual clicks anywhere in the recording, also after the beginning. The same holds for the chance windows, so it does not favour one side, but nobody could have chosen these listeners at the moment of the first slow click.
- **Steps of 5 s** are too coarse for turn-taking click by click. Rule B is about who clicks in which 5 s.
- **Confirmation.** The recordings were used for T-2038 and more. A verdict here is exploratory and moves no check of the progress bar.

## After the score

Checks without a vote, named now: the other choice of chance windows, handovers, each season alone, pairs 60 degrees apart or more, clear bouts only (7 clicks, gaps steady within 5%, as in T-2038), and a recount by a second program written from this text alone.
