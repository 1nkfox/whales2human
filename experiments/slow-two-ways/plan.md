# Plan: does the average hide a reaction to the first slow click?

**Version 2**, written on 2026-12-24 after a review of version 1 and before anything after a bout beginning of 2022 or 2024 to 2025 was read by us. Owner @lari4, with Claude Code (Fable 5.2). Program: [`ways.py`](ways.py). Output on 2023: [development.txt](development.txt).

Version 1 is commit `506b1caac` of this branch, with [its output](development-v1.txt). It was never scored on the test seasons. A review found it biased, and we confirmed that: on data with no reaction its two scores are not zero. [What changed](#what-changed-since-version-1) and [the answers to the review](#answers-to-the-review-of-version-1) are below.

## Why

[T-2038](../../discoveries/slow-click-listeners.md) by @abarsegov found that hunting whales click as much in the minute after another whale's first slow click as in the minute before: -1.0 points (-2.7 to +0.5) over 1,047 cases. Its page names what this cannot see: "This is an average. One whale may stop while another begins, and we could not see it."

An average of zero is what three different worlds give:

1. Nobody reacts.
2. Some listeners click less and others more, and the two cancel.
3. Every listener clicks as much as before, but two listeners click at the same time less often than before.

This plan tests 2 and 3 on the same tables. The idea of looking at two listeners at once comes from a research note written for @lari4 on 24 December 2026.

**Closest results.** T-2038 itself. [#2105](https://github.com/DenisSergeevitch/whales2human/pull/2105) by @karasunokami asks whether clicks from a second direction continue in the next 15 s, against earlier windows with the same recent activity. [#2570](https://github.com/DenisSergeevitch/whales2human/pull/2570) asks about the drift of direction. On tagged pairs elsewhere, [T-1755](../../theories/failed/one-sonar.md) and [T-1255](../../theories/failed/neighbour-clicks.md) saw no turn-taking in hunting clicks. None of them scores a change in either direction, or two listeners against each other, around a slow click. We share every recording with T-2038. They are not in the [encounter register](../../tools/encounter-register.md), which holds the Dominica dates only. What tells the three worlds apart: the size of a listener's change whatever its sign (rule A), and how often two listeners click at once given how much each clicks (rule B).

## The claim, item by item

| | |
| --- | --- |
| Sound | The first slow click of a bout, against moments of other recordings without slow clicks |
| Time of the forecast | None. This is a look back: a first click is known to begin a bout only after four more, and listeners are directions found in the whole recording |
| Caller | The direction of the bout |
| Recipient | Every listener of the recording, a direction with usual clicks. Rule B: two of them |
| Behaviour | Steps of 5 s with two clicks or more |
| Horizon | The minute after the onset step, against the minute before it |
| Unit | A listener at a beginning (A), a pair of listeners at a beginning (B). Uncertainty from whole weeks and from rotations of the bouts |
| Expected direction | The idea: A above 0, B below 0. We expect neither |
| Strongest other explanation | A bout begins at a moment that is special for everyone: depth, prey, noise. No reference takes this out |
| Split | 2023 to make the plan. 2022 and April 2024 to April 2025 together for the test, once |

## Data

The tables of [T-2038](../slow-listeners/plan.md), made by @abarsegov from AEON recordings of the Northeast Channel ([S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks)): `SEASON-bouts.csv`, `SEASON-listeners.csv`, `SEASON-recordings.csv` for 2022, 2023 and 2024 in [`experiments/slow-listeners`](../slow-listeners/), as of commit `af56e2bf0`, which wrote them last. No audio is read. Bouts, listeners and their directions are taken as given.

The program stops before any score if a file differs from these SHA-256 sums, or if one recording is in two tables.

```
878f60ef1afe452a83ef5816ed780e85558904712715928db47b3d4b824498c4  2022-bouts.csv
01e179d55243d1827a63ee76e056ce7fdfdd1058361b3facabc45f975d35ddc4  2022-listeners.csv
22ec33ad9579764df90b7f5d3177e659757175592b4c7417262e843241182fa0  2022-recordings.csv
173ab1419467840f841c5035e98b006350da9f2a594736bb25e9c401c1a4456b  2023-bouts.csv
43efac6587e6ae61284d1f19120b24bb905b542831c3fabddf20fc2ed9d9a919  2023-listeners.csv
fdcc87b1291b2166dc0f486262f3da84774782bb155b7d290681914793d95c4d  2023-recordings.csv
65db8ffbea482673b53457f2f982d5a8b177654b8b3011293566818ab83c1c31  2024-bouts.csv
9c61016fb902dd0abf1f399e08a63284492d5b171a97932cc2da00efd3ee6e40  2024-listeners.csv
62cef8f0a606af10ee9e07f8a38aafa64662bd86eb1b370f0af50131019fa5e9  2024-recordings.csv
```

**Split, as in T-2038.** A season is one file set and one recorder. Every recording of a table belongs to its season.

| Season | Recorder | Recordings | From | To | Use |
| --- | --- | ---: | --- | --- | --- |
| 2023 | AMAR700 | 3,030 | 2023-02-14 | 2024-02-12 | this plan |
| 2022 | AMAR511 | 3,654 | 2022-01-09 | 2023-02-09 | **test** |
| 2024 | AMAR370 | 2,695 | 2024-04-09 | 2025-04-15 | **test** |

No date is in two seasons. The same whales may return in another year, and nobody can tell from these tables.

**Seen before.**

- 2023: everything, with version 1, with [three readings of version 2 that we left](trials.txt) and with the rules below.
- 2022 and 2024: the published results of T-2038 and the pages of #2105 and #2570, which report averages after a beginning.
- 2022 and 2024, by version 1 on 24 December: 507 beginnings, 1,035 listeners at them, 144 pairs at 98 beginnings ([output](development-v1.txt)). This count used the bearings and the minute before each beginning. Where a recording has two beginnings, the minute before the second lies after the first. A script that came with the note counted the same way.
- 2022 and 2024, for version 2: the lengths and names of the recordings, to set the two length classes and the dates above. The `count` of version 2 decodes no click of a listener and reads when bouts begin and end. We have not run it on 2022 or 2024.
- The reviewer states that it opened no listener table of 2022 or 2024.
- By our statement, no value after a bout beginning of 2022 or 2024 was read with any rule of this page. The commits cannot prove this.

## Definitions

Copied from [`slow.py`](../slow-listeners/slow.py) unless marked *new*.

- **Tables.** `seconds` is the whole length of a recording. `begin` and `end` of a bout are seconds from its start, with two decimals. `clicks_in_5s` holds one character for each step, the first for step 0. A character is a number in base 36: `0` to `9`, then the letters `A` to `Z` for 10 to 35, and 35 stands for 35 or more.
- **Step:** 5 s. Step `k` covers seconds `5k` to `5k + 5` of the recording.
- **Times** are compared in whole hundredths of a second, the value times 100, rounded (*new*; version 1 used floating point).
- **Active:** a step with two clicks or more.
- **Listener:** a row of `SEASON-listeners.csv` with `who = listener`. `slow.py` gives this label to a direction with usual clicks after it removed every click within 15 degrees of a bout of the recording. The centre of a direction can lie nearer than 15 degrees.
- **Beginning.** The bouts of a recording are put in the order of `begin`, then `end`. A bout is a beginning if all three hold:
  1. its `begin` is more than 90.00 s after the `begin` of the bout before it in that order, or it is the first. The bout before counts whether it qualifies or not;
  2. `begin` is at least 60.00 s and at most `seconds - 60.00`;
  3. `(i + 13) * 5` is at most `seconds`, where `i` is its onset step (*new*).
- **Onset step** (*new*): `i = floor(begin / 5)`. T-2038 rounds instead and counts twelve steps from the rounded one as "after", so that the step with the first slow click falls before or after.
- **Before:** steps `i - 12` to `i - 1`. **After:** steps `i + 1` to `i + 12`. The onset step is left out.
- **Filled step** (*new*): a bout fills the steps from `floor(begin / 5)` to `floor(end / 5)`.
- **Chance window** (*new*): a step `j` of a recording with a bout, with `j >= 12`, `(j + 13) * 5` at most `seconds`, and no filled step of any bout from `j - 12` to `j + 12`. Its before and after are defined as for a beginning. Every such step is one. Nothing is drawn at random.
- **Length** (*new*): a recording is short if `seconds` is below 400, else long. The recordings last 292 or 293 s, 532 or 533 s, and one of 2024 lasts 324 s.
- **Week:** minutes from 1970-01-01 00:00 UTC to the start in the recording's name, `YYYYMMDDTHHMM` without the seconds, divided by 10,080, rounded down. A week begins on a Thursday.

## The reference: chance windows of other recordings

*New in version 2.* A case is compared with chance windows of the **other** recordings of the same season and the same length, never with its own recording. Every chance window counts once.

**Why not its own recording.** That was version 1, and it is what "compared with itself" asks for. It is biased, in two ways. A recording lasts 5 or 9 minutes, so a chance window lies close to the scored minutes or inside them. And a listener has a handful of windows with the same minute before. When several match, the minute after one is the minute before the next, so its change is zero by construction; when one matches alone, its change is larger than usual. The mean over a listener's own matches is therefore not the usual change at that level. On made-up tables with independent steps this alone gives -0.010 for A ([`toy.py`](toy.py)).

**The price.** A listener is no longer compared with itself. It is compared with listeners of other recordings of its season that had been as active. If the recordings with a bout differ among themselves in how listeners behave, and bouts fall more often in one kind, the reference is wrong, and the null check below would not show it.

## Rule A: do listeners change more, either way, than by chance?

A **case** is a listener at a beginning. A direction that is a listener at two beginnings gives two cases.

Let `a` be its active steps before and `b` after. Its change is `|b - a|`.

Its reference is the mean of `|after - before|` over all chance windows, of all listeners of the other recordings of the same season and length, whose active steps before equal `a`. A case without such a window is left out and counted.

The excess is `(change - reference) / 12`, a share of the minute.

## Rule B: do two listeners click at once less often than by chance?

A **case** is a pair at a beginning: two listeners of the recording, each pair once and in no order, whose bearings differ by 30.0 degrees or more the short way round the circle, each with at least 3 active steps before.

For twelve steps, let `n` be the steps in which both are active and `p`, `q` the active steps of each. *Together* is `n - p * q / 12`: steps with both active beyond what their own activity gives. The pair's value is together after minus together before.

Its reference is the mean value over all chance windows, of all pairs of the other recordings of the same season and length that meet the same two conditions at that window, with the same `n` before. A case without such a window is left out and counted.

The excess is value minus reference, in steps. Below zero means they click at once less than by chance.

**What B is not.** It does not use the order of the steps. `111111000000` against `000000111111` and `101010101010` against `010101010101` give the same value, with one change of turn and with eleven. B says "less at once", never "by turns".

**Why 30 degrees.** A direction is a cluster 12 degrees wide, and clusters lie 13 degrees apart or more. One whale that moves may be read as two neighbouring directions, which then never click at once. Of 805 pairs of directions in 2023, 186 lie closer than 30 degrees. We chose 30 before any score and did not vary it. Nor the 3 steps.

## Score and its two ranges

**Score:** the excess summed over all cases that have a reference, divided by their number (*new*; version 1 took the mean of a beginning first, see [what changed](#what-changed-since-version-1)).

**Week interval, 95%.** Take the weeks that hold a case of the rule with a reference, in ascending order, `n` of them. Start Python's `random.Random(0)` anew for each score. Make 4,000 draws; each picks `n` weeks with `randrange(n)`, one after another. A draw's value is the summed excess of its weeks divided by their number of cases; a week picked twice counts twice. The interval runs from the 101st to the 3,900th of the sorted values.

**One week left out.** The score without each week in turn. We report the lowest and the highest, the share of cases in the largest week, and the weeks by weight: cases squared over the sum of squared cases per week.

**Null scores.** A *rotation* gives every recording the bouts of another one. Take the recordings with a bout of the seasons that are scored, whether they have a listener or not, and group them by season and length. Order the groups by season, and within a season long before short: for the test 2022 long, 2022 short, 2024 long, 2024 short; for 2023 alone 2023 long, 2023 short. Sort each group by name. Start `random.Random(seed)`. For each group in that order with `m >= 2` recordings draw `k = randrange(1, m)`; the recording at place `j` gets the bouts of place `(j + k) mod m`, with `begin` and `end` as they are. The recordings of a group of one have no bout in that rotation. Then everything is done again from the start: beginnings, judged with the length of the recording that holds the listeners, chance windows, references, scores. A case belongs to the week of the recording that holds its listeners. The listeners of a recording stay together, with their clicks as recorded, so whatever ties them to each other stays. The bouts no longer belong to them. The null scores of a set of tables are the scores of seeds 0 to 499.

## Verdicts, for 2022 and 2024 together

Each rule is read twice, for direction and for size.

**Direction.** *Above* if all three hold: the week interval lies above 0, every score with one week left out lies above 0, and the score lies above the 488th of the 500 sorted null scores. *Below* is the mirror: interval below 0, every such score below 0, and the score below the 13th null score.

**Size.** *Small* if all hold: the week interval, every score with one week left out, and the score minus the 13th and minus the 488th null score all lie strictly between `-limit` and `+limit`, and the mean null score is within a quarter of the limit. **The limit is 0.029 for A and 0.21 for B**, in the units of each score. They are the mean scores of two plants on 2023 ([below](#what-the-test-can-see)); a share of listeners cannot be read from a score.

| Direction | Small | Rule A says | Rule B says |
| --- | --- | --- | --- |
| above | no | **more change than by chance** | **more at once** |
| above | yes | more change than by chance, and small: below 0.029 | more at once, and small: below 0.21 |
| below | no | **less change than by chance** | **less at once** |
| below | yes | less change than by chance, and small | less at once, and small |
| none | yes | **no hidden change of 0.029 or more** | **not rearranged by 0.21 steps or more** |
| none | no | open | open |

**No verdict** for A with fewer than 300 cases that have a reference or fewer than 12 weeks. For B with fewer than 40 beginnings that have such a case or fewer than 10 weeks. No verdict for a rule either if the [null check](#the-null-check) of the test seasons fails one of its limits for that rule. The program prints that check apart; reading the two together is done by hand.

**The idea predicts** "more change than by chance" for A and "less at once" for B. **We expect** "no hidden change" for A and "open" for B.

| | The idea holds | The idea fails | Untested |
| --- | --- | --- | --- |
| A, world 2 | more change, small or not | no hidden change of 0.029 or more; or less change, which would be another finding: listeners steadier than by chance | open, no verdict |
| B, world 3 | less at once, small or not | not rearranged by 0.21 steps or more; or more at once | open, no verdict |

Two directions are predicted. If each is called in 2.5% of seasons with no reaction, one of them is called in at most 5%. On rotated 2023 it was 25 of 500.

## The null check

*New in version 2.* It repeats the whole of the above, selection and matching included, on tables where no listener can have reacted to the bouts it is scored with: the rotations.

`ways.py null` scores the rotations of seeds 0 to 499 and reads the verdicts of each against the null scores of seeds 500 to 999.

**Limits, written into the program before its first run.**

- **Bias.** The mean null score of a rule is at most a quarter of its size limit: 0.0073 for A, 0.0525 for B.
- **False verdicts.** Each direction of a rule is called in at most 25 of 500 rotations. "More change" for A or "less at once" for B is called in at most 37 of 500.

If a limit fails on 2023, the rule is not scored. If it fails on the test seasons, the rule gets no verdict there.

**On 2023 ([output](development.txt)).**

| | Mean null score | 95% of them | Above | Below | Small | Open | Too few cases |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| A | -0.0008 | -0.018 to +0.017 | 11 | 10 | 406 | 73 | 0 |
| B | -0.006 | -0.196 to +0.195 | 10 | 15 | 43 | 425 | 7 |

"More change" or "less at once": 25 of 500. All limits hold.

**What it does not cover.** The recordings still hold whatever their own bouts did to their listeners, at moments now unrelated to the bouts they are scored with. A real reaction would widen the null scores a little. And a rotation makes bouts and listeners strangers; a moment that is special for both, with no reaction, is not in it.

**Made-up tables** ([`toy.py`](toy.py)): three worlds with no reaction, 100 seasons each. Mean score and its standard error:

| World | A | B |
| --- | ---: | ---: |
| independent steps | +0.0009 (0.0004) | -0.003 (0.005) |
| two listeners active in the same steps, the example of the review | -0.0003 (0.0006) | -0.002 (0.006) |
| activity in runs, with a state the listeners share | -0.0023 (0.0012) | -0.009 (0.011) |

## What 2023 shows ([output](development.txt))

Exploratory. 2023 made the rules.

- 228 beginnings in 28 weeks. 555 cases for A, all with a reference. 143 cases for B at 62 beginnings in 11 weeks, all with a reference.
- **Rule A: -0.003 (-0.022 to +0.013)** of the minute. Null scores -0.018 to +0.017. One week left out: -0.007 to +0.002. *No hidden change of 0.029 or more.*
- **Rule B: -0.04 (-0.30 to +0.09)** steps of twelve. Null scores -0.20 to +0.19. *Open.* One week holds 34% of the pairs, and the 11 weeks weigh as 4.6.
- **Handovers, without a vote: +0.15 (+0.10 to +0.27)** in a minute. Null scores -0.16 to +0.14, so it lies just outside. This is one of eight checks, on the season that made the rules, with pairs that share listeners. With the mean of a beginning taken first it was +0.04 (-0.04 to +0.17), and in version 1 -0.08. We give it no vote, as decided in version 1. If 2022 and 2024 show it again, outside their own null scores, it is a lead for a new plan.
- Version 1 gave +0.002 for A and -0.14 for B. On 200 rotations version 1 gives +0.007 for A and **-0.12 for B** with no reaction in the data ([`v1_null.py`](v1_null.py)), so its -0.14 was mostly bias.

## What the test can see

On 2023 alone: an effect put by hand into rotated tables, which hold no reaction. Rotations of seeds 0 to 99, read against the null scores of seeds 500 to 999, with the full verdict. The plant draws from `random.Random(10000 + seed)`.

| Share with the effect | A: score | A: more change | A: small | B: score | B: less at once | B: small |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| none, of 500 | -0.001 | 11 | 406 | -0.01 | 15 | 43 |
| 5%, of 100 | +0.015 | 34 | 29 | -0.07 | 12 | 6 |
| 10% | **+0.029** | 84 | 4 | -0.10 | 20 | 6 |
| 20% | +0.058 | 100 | 0 | -0.17 | 42 | 2 |
| 25% | +0.073 | 100 | 0 | **-0.21** | 54 | 3 |
| 30% | +0.089 | 100 | 0 | -0.24 | 64 | 1 |
| 50% | +0.149 | 100 | 0 | -0.39 | 95 | 0 |

- **A plant.** For every case in turn, beginnings by recording name and `begin`, listeners in the order of the table, draw `r = random()`. Below half the share: no active step after. From half the share to the share: twelve.
- **B plant.** For every case in turn, pairs by the first listener and then the second, draw `random()`. Below the share: the second whale keeps its number of active steps after and moves them to the steps where the first is silent, earliest first; if these are too few, to the earliest steps where the first is active.
- A plant changes the scored minute after of its case and nothing else. References come from the tables as they are. The minute before a later beginning of the same recording stays as recorded.

These numbers hold for the cases of 2023 and for these two made-up effects. A reaction of another shape gives another score: a listener that goes from five active steps to seven instead of five to three changes as much as before, and A is blind to it. A pair whose first whale is active in all twelve steps cannot move apart.

**B is weak.** It finds the plant in half of the trials only when a quarter of the pairs move apart, and it says "small" in about one season in ten when nothing is there. For B "open" is the likely outcome and leaves world 3 untested. We run it once all the same, because the tables allow no stronger test of this idea.

## What it cannot show

- **That a listener heard the slow click.** The recorder heard both whales. Their distance from each other is unknown.
- **Who the listeners are.** A listener is a direction, not a known whale. One whale may be two directions, and two whales one. If a whale moved across directions faster after a slow click, B would read it as "less at once".
- **That a change is a reaction.** A bout may begin at a moment that is special for everyone: a change of depth, of prey, of noise. The reference has the same activity in the minute before and comes from other recordings. It takes out the level and nothing else. This is the strongest other explanation of any verdict of direction.
- **A forecast.** A first click counts as a beginning because four more follow within the minute scored, and a direction becomes a listener if it has enough usual clicks anywhere in the recording, also after the beginning. Nobody could have chosen these cases at the moment of the first slow click. Chance windows are chosen with the same hindsight, but we have not shown that this treats both sides alike.
- **Masking.** A loud slow click hides faint clicks in its second ([the trap of T-2038](../slow-listeners/plan.md#a-trap-we-met)), and after a beginning slow clicks go on every 5 to 8 s. Chance windows hold none. We removed 20% of the clicks in every filled step of the scored minutes of rotated 2023, more than the trap takes. A moved by -0.001 and B by -0.03, a seventh of its limit; "less at once" was called in 6 of 100 against 15 of 500. So masking can push B a little towards the idea.
- **Steps of 5 s** are all the tables have. Turn-taking click by click, or in steps of 2 or 10 s, cannot be looked at without the click times.
- **Confirmation.** The recordings were used for T-2038 and more. A verdict here is exploratory and moves no check of the progress bar.

## After the score

Checks without a vote, named now. `ways.py score` prints all but the last two.

- **Handovers.** In a minute, a step counts for the first whale if only it is active, for the second if only it is, and for nobody otherwise. A handover is two steps of that minute with numbers `k` and `k + 1` that count for different whales, in either order. A pair's value is handovers after minus before. Cases, chance windows and matching are those of B: the reference is the mean value over the chance windows with the same `n` before. Score as for B.
- **Each season alone**, both rules.
- **Pairs 60 degrees apart or more**, cases and chance windows alike. Nothing else changes.
- **Clear bouts only:** beginnings of bouts with 7 clicks or more and `scatter` below 0.050 as written in the table. All bouts still decide the 90 s, the filled steps and the chance windows. T-2038 dropped the other bouts altogether.
- **No other bout within the two minutes:** beginnings with no filled step of another bout from `i - 12` to `i + 12`. 212 of the 228 beginnings of 2023.
- **The reference of the review:** chance windows of the same recording with `j <= i - 25` and the same level before. The null check finds it biased: -0.020 for A on rotated 2023.
- **The null check** of the test seasons, with 20% of the clicks removed as above.
- **A recount** by a second program written from this page alone. For 2023 it is done: a second agent of Claude Code wrote one on 24 December and got the same counts, scores, week intervals and the null scores of seeds 0 to 4, to four decimals. It had read the results on this page first, so it was not blind, and its questions about the wording are answered in the text now. For the test seasons it is still to do. Counts of cases, scores and null scores must agree to the four decimals printed; week intervals too if it uses Python's `random` as written here. If they do not, no verdict is given until the cause is found, and both counts stay on the result page.

## Commands

Python 3.9 or later, standard library. We used 3.13.18. Each line takes up to ten minutes. No step needs a decision by hand, except reading the null check beside the score.

```sh
cd experiments/slow-two-ways
python3 -I ways.py count ../slow-listeners 2023
python3 -I ways.py score ../slow-listeners 2023
python3 -I ways.py null ../slow-listeners 2023
python3 -I ways.py plant ../slow-listeners 2023
python3 -I toy.py
```

The test, once, after this commit and the owner's word. Without `--frozen` the program refuses 2022 and 2024.

```sh
python3 -I ways.py score ../slow-listeners 2022 2024 --frozen
python3 -I ways.py null ../slow-listeners 2022 2024 --frozen
```

## What changed since version 1

All on 24 December 2026, on 2023 and on made-up tables only. Outputs of the readings we left: [trials.txt](trials.txt).

1. **Reference from other recordings**, not from the same one. Reason: [above](#the-reference-chance-windows-of-other-recordings).
2. **B is matched** on the steps at once in the minute before. Version 1 matched nothing but "at least 3 active steps each".
3. **First reading, left.** A verdict of direction from the week interval alone. On 500 rotations the bias held, and the false verdicts did not: "less change" 29 and "less at once" 37, limit 25. Whole weeks are few, 11 for B, and their interval ignores that the reference is itself estimated.
4. **A direction now also needs the null scores.** The limits hold: 15 and 13 with the scores of reading 2, 10 and 15 with the final ones. The week interval alone still fails for B in the final program, 34 of 500, and the program prints it.
5. **Second reading, left.** A beginning's value was the mean over its cases. On made-up tables with activity in runs B came out at -0.068 (standard error 0.011) with no reaction. Now every case counts once, as every chance window does: -0.006 (0.010). This is also the unit of T-2038.
6. **Verdicts** are read for direction and for size apart. "Less change" has a name. "By turns" is gone.
7. **Limits** 0.029 and 0.21 replace 0.032 and 0.18. They are the mean planted scores at 10% for A and 25% for B, with the plant put into data with no reaction.

## Answers to the review of version 1

An adversarial review by Codex, asked for by the owner on 24 December 2026. Its text is not in the repository. Numbers are its own. "Confirmed" means we checked the claim against the program of version 1.

| | Finding | Answer |
| --- | --- | --- |
| 1.1 | The conditions of the verdicts overlap, and only the program orders them | Confirmed. Direction and size are read apart, with a table for every combination and for the fate of the idea |
| 1.2 | The plant also changes chance windows | Confirmed. A plant changes the scored minute after of its case only. References come from the unchanged tables |
| 1.3 | The plant used 400 draws and skipped the minimum cases | Every trial now gets the full verdict: 4,000 draws, minimum cases, one week left out, null scores |
| 1.4 | Pairs left out are not counted | `score` prints cases with and without a reference and the beginnings that lose all of them |
| 1.5 | "Nothing after a beginning is read" was false for `count` | Confirmed. `count` now decodes no click. What version 1 counted is described under [Seen before](#data) |
| 1.6 | The 90 s limit hangs on floating point | Times are whole hundredths of a second |
| 2.1 | A is not centred on zero: chance windows overlap the scored minutes | Confirmed by the owner and by us: +0.007 on rotated 2023. Reference from other recordings, and the null check |
| 2.2 | B is not centred either | Confirmed: -0.12 on rotated 2023. Same change, B matched on the steps at once before. The review's example is the world "shared" of `toy.py` |
| 2.3 | Later chance windows let the outcome decide who is analysed | Confirmed: after a bout of less than a minute, the minute before a later chance window overlaps the scored minute after. A case now needs a window in other recordings. In 2023 none is left out |
| 2.4 | Beginnings and listeners are defined with what comes later | Stated as a look back. "It does not favour one side" is withdrawn |
| 2.5 | The minute before may hold slow clicks of another bout | A check without a vote, with its count. Not the main rule: the cases stay those whose average T-2038 took |
| 2.6 | Masking can lower B | Confirmed, the sentence is withdrawn. Measured with 20% of the clicks removed |
| 3 | Eight rules missing from the text, and the origin of the 15 degrees | All are in [Definitions](#definitions), the two rules, [Score](#score-and-its-two-ranges) and the plants |
| 4.1 | "As they are on `main`" is no version | Commit, SHA-256 of nine files checked by the program, seasons by table, a stop on a recording in two tables |
| 4.2 | The later checks are loosely defined | Each is defined [above](#after-the-score) and printed by `score` |
| 4.3 | No null check, no rule for a week that dominates | [The null check](#the-null-check) with limits. One week left out is part of every verdict. A table of weeks is printed |
| 4.4 | No rule for a recount that differs | Stated [above](#after-the-score) |
| 5.1 | A score cannot give a share of listeners | The limits are in the units of the score. Shares only describe a plant. Cases weigh equally now |
| 5.2 | A negative A was called "nothing hidden" | "Less change than by chance" is its own verdict. Small is two-sided |
| 5.3 | B does not identify turn-taking | Renamed "less at once". World 3 is worded so. Handovers are defined and keep no vote: nothing was known of their power, and a vote given after their 2023 score would be chosen by it |
| 5.4 | The power is overstated | Plants in data with no reaction, 25% added, "small" under a plant shown, the forecast from raw counts dropped |
| 5.5 | The joint chance of a false verdict is not known | Measured: 25 of 500 on rotated 2023, limit 37 |
| 5.6 | A minimum of weeks does not guard against one large week | Share of the largest week and weeks by weight are printed. A verdict needs every score with one week left out |

**From a second reader.** A note by ChatGPT for the owner, written before version 1, asked for four things. A look back and not a forecast: stated. One moving whale read as two: the 30 degrees, the check at 60, and the limit under [what it cannot show](#what-it-cannot-show); a made-up single source would lower "at once" at chance windows as much as at beginnings and so prove nothing either way. Other step lengths: the tables have 5 s only. A null that keeps each whale's own runs and moves the bouts: the rotations.
