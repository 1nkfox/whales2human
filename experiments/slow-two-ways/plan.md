# Plan: does the average hide a reaction to the first slow click?

**Version 3**, written on 2026-12-24 after a second review and before anything after a bout beginning of 2022 or 2024 to 2025 was read by us. Owner @lari4, with Claude Code (Fable 5.2). Program: [`ways.py`](ways.py). Output on 2023 and on made-up tables: [development.txt](development.txt).

Two earlier versions were never scored on the test seasons, and both were biased.

- Version 1 is commit `506b1caac` of this branch, with [its output](development-v1.txt). It compared a case with other moments of the same recording.
- Version 2 is commit `4657723e2`, with [its output](development-v2.txt). It compared a case with moments of other recordings. A second review built tables with no reaction on which it called both predicted directions and passed its own null check. We repeated that ([trials.txt](trials.txt), reading 4).

Version 3 compares a listener with nothing but itself, one minute earlier. [What changed](#what-changed-since-version-2) and the answers to [the second review](#answers-to-the-second-review) and [the first](#answers-to-the-review-of-version-1) are below.

## Why

[T-2038](../../discoveries/slow-click-listeners.md) by @abarsegov found that hunting whales click as much in the minute after another whale's first slow click as in the minute before: -1.0 points (-2.7 to +0.5) over 1,047 cases. Its page names what this cannot see: "This is an average. One whale may stop while another begins, and we could not see it."

An average of zero is what three different worlds give:

1. Nobody reacts.
2. Some listeners click less and others more, and the two cancel.
3. Every listener clicks as much as before, but two listeners click at the same time less often than before.

This plan tests world 2 on the same tables, with rule A. World 3 gets a number without a vote, rule B, because these tables cannot test it ([why](#rule-b-without-a-vote)). The idea of looking at two listeners at once comes from a research note written for @lari4 on 24 December 2026.

**Closest results.** T-2038 itself. [#2105](https://github.com/DenisSergeevitch/whales2human/pull/2105) by @karasunokami asks whether clicks from a second direction continue in the next 15 s, against earlier windows with the same recent activity. [#2570](https://github.com/DenisSergeevitch/whales2human/pull/2570) asks about the drift of direction. On tagged pairs elsewhere, [T-1755](../../theories/failed/one-sonar.md) and [T-1255](../../theories/failed/neighbour-clicks.md) saw no turn-taking in hunting clicks. None of them scores the size of a listener's change whatever its sign. We share every recording with T-2038. They are not in the [encounter register](../../tools/encounter-register.md), which holds the Dominica dates only.

## The claim, item by item

| | |
| --- | --- |
| Sound | The first slow click of a bout |
| Time of the forecast | None. This is a look back: a first click is known to begin a bout only after four more, and listeners are directions found in the whole recording |
| Caller | The direction of the bout |
| Recipient | Every listener of the recording, a direction with usual clicks |
| Behaviour | Steps of 5 s with two clicks or more |
| Horizon | The minute after the onset step against the minute before it, and that against the minute earlier still |
| Unit | A listener at a beginning. Uncertainty from whole weeks and from rotations of the bouts among recordings |
| Expected direction | The idea: A above 0. We expect "no hidden change" or "open" |
| Strongest other explanation | A bout begins at a moment that is special for everyone: depth, prey, noise. Nothing here takes that out |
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

- 2023: everything, with versions 1 and 2, with [the readings we left](trials.txt) and with the rules below.
- 2022 and 2024: the published results of T-2038 and the pages of #2105 and #2570, which report averages after a beginning.
- 2022 and 2024, by version 1 on 24 December: 507 beginnings, 1,035 listeners at them, 144 pairs at 98 beginnings ([output](development-v1.txt)). This count used the bearings and the minute before each beginning. Where a recording has two beginnings, the minute before the second lies after the first. A script that came with the note counted the same way.
- 2022 and 2024, for versions 2 and 3: the lengths and names of the recordings, to set the two length classes and the dates above. The `count` of the program decodes no click of a listener, but it reads when bouts end. We have not run it on 2022 or 2024, so the number of cases there is not known to us.
- Both reviewers state that they opened no listener table of 2022 or 2024.
- By our statement, no value after a bout beginning of 2022 or 2024 was read with any rule of this page. The commits cannot prove this.

## Definitions

Copied from [`slow.py`](../slow-listeners/slow.py) unless marked *new*.

- **Tables.** `seconds` is the whole length of a recording. `begin` and `end` of a bout are seconds from its start, with two decimals. `clicks_in_5s` holds one character for each step, the first for step 0. A character is a number in base 36: `0` to `9`, then the letters `A` to `Z` for 10 to 35, and 35 stands for 35 or more.
- **Step:** 5 s. Step `k` covers seconds `5k` to `5k + 5` of the recording. A range of steps "from `x` to `y`" holds both ends. Steps before step 0 do not exist and hold nothing.
- **Times** are compared in whole hundredths of a second, the value times 100, rounded (*new*). The tables give two decimals, and one for a bearing, so nothing is rounded away.
- **Active:** a step with two clicks or more.
- **Listener:** a row of `SEASON-listeners.csv` with `who = listener`. `slow.py` gives this label to a direction that has, in the whole recording, 30 clicks or more within 6 degrees and 20 or more gaps of 0.25 to 1.6 s between them, after it removed every click within 15 degrees of a bout of the recording. Two rows with the same bearing are two listeners.
- **Onset step** of a bout (*new*): `i = floor(begin / 5)`.
- **Filled step** (*new*): a bout fills the steps from `floor(begin / 5)` to `floor(end / 5)`.
- **Beginning.** The bouts of a recording are put in the order of `begin`, then `end`. A bout is a beginning if all four hold:
  1. its `begin` is more than 90.00 s after the `begin` of the bout before it in that order, or it is the first. The bout before counts whether it qualifies or not;
  2. `begin` is at least 60.00 s and at most `seconds - 60.00`;
  3. `i` is at least 25 and `(i + 13) * 5` is at most `seconds` (*new*): two whole minutes before and one after lie inside the recording;
  4. no other bout of the recording fills a step from `i - 37` to `i - 1` (*new*): no slow click in the two minutes that are scored before the onset, nor in the minute before those.

  T-2038 used 1 and 2. In 2023 they give 229 beginnings; 42 fail rule 3 and 20 more fail rule 4, which leaves 167.
- **Three minutes of a beginning** (*new*). **Earlier:** steps `i - 25` to `i - 14`. **Before:** steps `i - 12` to `i - 1`. **After:** steps `i + 1` to `i + 12`. Steps `i - 13` and `i` are left out, so that after lies 13 steps from before, and before 13 steps from earlier.
- **Length** (*new*): a recording is short if `seconds` is below 400, else long. The recordings last 292 or 293 s, 532 or 533 s, and one of 2024 lasts 324 s. Only a long recording can hold a beginning after its step 45.
- **Week:** minutes from 1970-01-01 00:00 UTC to the start in the recording's name, `YYYYMMDDTHHMM` without the seconds, divided by 10,080, rounded down. A week begins on a Thursday.

## A listener is compared with itself only

Versions 1 and 2 asked what a listener would have done at a moment without a slow click, and took that moment from elsewhere. Both ways failed.

- **The same recording** (version 1). A recording lasts 5 or 9 minutes. A moment without slow clicks lies close to the scored minutes or inside them, and a listener has a handful of them. On rotated 2023, where nothing can react, version 1 gives +0.007 for A and -0.12 for B ([`v1_null.py`](v1_null.py)).
- **Other recordings** (version 2). If long bouts go with one kind of listener, the moments without slow clicks come from the other kind. The review's made-up tables have no reaction, and version 2 gives A +0.14 and B -0.92 on them. Rotating the bouts does not show it, because a rotation carries the same fault.

Version 3 uses no moment from elsewhere. The change across the onset is compared with the change of the same listener across a point one minute earlier, in the same recording, with no slow click of another bout in the three minutes before the onset. Nothing is matched and nothing is estimated from other cases, so one case cannot decide whether another is counted.

**The price.** 62 of 229 beginnings of 2023 are lost. A score is noisier than in version 2. And the minute earlier is not a clean copy of "no slow click": the whale that will make the bout may already behave differently.

## Rule A: do listeners change more, either way, than a minute earlier?

A **case** is a listener at a beginning. A direction that is a listener at two beginnings gives two cases.

Let `e`, `a` and `b` be its active steps in the minute earlier, before and after. Its value is

`|b - a| - |a - e|`

the size of its change across the onset, minus the size of its change across the point one minute earlier. A listener that stops and one that starts both add to `|b - a|`. With no reaction and activity that behaves the same through these three minutes, the two sizes are equal on average.

**Score A:** the values summed over all cases, divided by the number of cases and by 12. A share of the minute.

**The change with its sign:** `b - a`, summed over the same cases and divided the same way. This is the quantity of T-2038 on our cases. The changes **cancel** if its [week interval](#score-and-its-ranges) lies strictly between -0.04 and +0.04, the margin of T-2038. Rule A above 0 with changes that do not cancel is not world 2: listeners then move one way, and the average was not zero on these cases.

## Rule B, without a vote

A **pair** is two listeners of the recording, each pair once and in no order, whose bearings differ by 30.0 degrees or more the short way round the circle. Bearings are compared in whole tenths of a degree.

For twelve steps, let `n` be the steps in which both are active and `p`, `q` the active steps of each. *Together* is `n - p * q / 12`: steps with both active beyond what their own activity gives. A pair's value is together after minus together before. **Score B:** the values summed over all pairs at all beginnings, divided by their number. In steps of twelve.

**B has no vote.** It is printed with its null scores and gives no verdict. Reasons, from 2023:

- Its null scores are not centred: their mean is -0.015 on rotated 2023, where no reaction can be. The limit we had set was 0.0150. The first run of version 3 failed it with -0.0151; the other 500 rotations give -0.0114; the final beginnings give -0.0147. A rule that passes or fails by the fourth decimal is not one to give a vote.
- It cannot fail the idea. "Small" was called in none of 500 rotations with no reaction, because the null scores alone are wider than the size limit.
- It is weak. When half of the pairs that can move apart do so, B sees it in 57 of 100 trials.
- Its sign does not say that two listeners click at once less often. Together falls when `p * q` rises with `n` unchanged. The review showed this on version 2, and it holds here.

So world 3 stays untested on these tables. Version 2 gave B a vote; the owner had agreed to keep it as a weak second rule before the second review.

**Why 30 degrees.** A direction is a cluster 12 degrees wide, and clusters lie 13 degrees apart or more. One whale that moves may be read as two neighbouring directions, which then never click at once. We chose 30 before any score and did not vary it.

## Score and its ranges

**Week interval, 95%.** Take the weeks that hold a case of the score, in ascending order, `n` of them. Start Python's `random.Random(0)` anew for each score. Make 4,000 draws; each picks `n` weeks with `randrange(n)`, one after another. A draw's value is the summed values of its weeks divided by their number of cases (and by 12 for A); a week picked twice counts twice. The interval runs from the 101st to the 3,900th of the sorted values.

**One week left out.** The score without each week in turn. A case uses its own recording only, so this takes the week out whole. We report the lowest and the highest, the share of cases in the largest week, and the weeks by weight: cases squared over the sum of squared cases per week.

**Null scores.** A *rotation* gives every recording the bouts of another one. Take the recordings with a bout of the seasons that are scored, whether they have a listener or not, and group them by season and length. Order the groups by season, and within a season long before short: for the test 2022 long, 2022 short, 2024 long, 2024 short; for 2023 alone 2023 long, 2023 short. Sort each group by name. Start `random.Random(seed)`. For each group in that order with `m >= 2` recordings draw `k = randrange(1, m)`; the recording at place `j` gets the bouts of place `(j + k) mod m`, with `begin` and `end` as they are. The recordings of a group of one have no bout in that rotation. Then everything is done again from the start: beginnings, judged with the length of the recording that holds the listeners, cases, scores. A case belongs to the week of the recording that holds its listeners. The listeners of a recording stay together, with their clicks as recorded, so whatever ties them to each other stays, and so does everything that depends on the place in a recording. The bouts no longer belong to them. The null scores of a set of tables are the scores of seeds 0 to 499.

## Verdicts, for 2022 and 2024 together

Rule A is read twice, for direction and for size.

**Direction.** *Above* if all three hold: the week interval lies above 0, every score with one week left out lies above 0, and the score lies above the 488th of the 500 sorted null scores. *Below* is the mirror: interval below 0, every such score below 0, and the score below the 13th null score. A value equal to its limit is neither above nor below, here and in every rule of this page.

**Size.** *Small* if all hold: the week interval, every score with one week left out, and the score minus the 13th and minus the 488th null score all lie strictly between -0.030 and +0.030, and the mean null score lies within 0.0075 of zero. **The limit 0.030** is 0.36 active steps of twelve. It was written into the program before version 3 first ran. On 2023 a tenth of the listeners going silent or fully active after the onset gives +0.032 ([below](#what-the-test-can-see)). A share of listeners cannot be read from a score.

| Direction | Small | Rule A says | For the idea of world 2 |
| --- | --- | --- | --- |
| above | no | **more change than in the minute before** | holds if the changes cancel. If they do not, listeners moved one way: not world 2, and against the average of T-2038 on these cases |
| above | yes | more change than in the minute before, and small: below 0.030 | the same, and small |
| below | either | **less change than in the minute before** | not the idea. Another finding: listeners steadier after a slow click |
| none | yes | **no hidden change of 0.030 or more** | fails at that size, in both directions. A hidden change below 0.030 stays possible, and its sign is not known |
| none | no | open | untested |

**No verdict** with fewer than 300 cases or fewer than 12 weeks that hold a case, with fewer than 500 rotations that give a score, or if the [null check](#the-null-check) of the test seasons fails a limit. The program then prints "NO VERDICT" and what the rule would have read.

**We expect** "no hidden change of 0.030 or more" or "open". On rotated 2023 "open" came in two of three trials with no reaction; the test seasons should hold about twice the cases.

One direction is predicted. With no reaction it should be called in 2.5% of seasons.

## The null check

It repeats the whole of the above on tables where no listener can have reacted to the bouts it is scored with: the rotations. `ways.py score` runs it first: the rotations of seeds 0 to 499 are scored, and each gets its verdict against the null scores of seeds 500 to 999.

Some seeds of the two sets draw the same shifts. Such a rotation meets its own score among the null scores, and a tie is no direction.

**Limits, written into the program before version 3 first ran.**

- **Whole.** All 500 rotations give a score.
- **Bias.** The mean null score of A lies within 0.0075 of zero, a quarter of its size limit.
- **False verdicts.** Each direction of A is called in at most 25 of 500 rotations, whether "small" is called with it or not.

If a limit fails on the test seasons, A gets no verdict there.

**On 2023 ([output](development.txt)).**

| | Mean null score | 95% of them | Above | Below | Small | Open | No verdict |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| A | +0.0020 | -0.024 to +0.022 | 7 | 11 | 152 | 330 | 0 |
| B, no vote | -0.0147 | -0.081 to +0.054 | 6 | 7 | 0 | 421 | 66 |

No trial had a direction and "small" at once. All limits of A hold.

**A rotation cannot vouch for itself.** The trials are read against null scores of the same kind, so the check shows that the verdict behaves within rotations, not that rotations stand for tables with no reaction. For that, [`toy.py`](toy.py) makes tables anew, 100 seasons for each of five worlds with no reaction, and gives every season the whole program with its own 500 rotations. Limits written before its first run: the mean of A within 0.0075 of zero, and each direction called in at most 7 of 100 seasons.

| World | A, mean (standard error) | Above | Below | Small | Open | Mean null score | Limits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| independent steps | +0.0003 (0.0005) | 3 | 2 | 95 | 0 | -0.0000 | hold |
| two listeners active in the same steps | +0.0004 (0.0009) | 3 | 1 | 82 | 14 | +0.0001 | hold |
| activity in runs, with a state the listeners share | -0.0011 (0.0015) | 1 | 2 | 2 | 95 | -0.0002 | hold |
| long bouts go with one kind of listener, the world of the second review | +0.0001 (0.0004) | 0 | 1 | 99 | 0 | +0.0001 | hold |
| activity fades through every recording, from half of the steps to a tenth | **-0.0082** (0.0006) | 0 | 3 | 26 | 71 | -0.0083 | **the mean fails** |

**Where A is biased.** When activity fades through a recording, the counts of later minutes vary less, and `|b - a|` is smaller than `|a - e|` with no reaction. A rotation keeps the place of everything in a recording, so the null scores carry the same bias: -0.0083. The null check of the tables themselves then fails its bias limit, in 72 of the 100 fading seasons, and no verdict is given. On 2023 the mean null score is +0.0020. So this fault is one the null check can see, unlike the fault of version 2. A rise through the recording would push A up the same way.

**What the null check does not cover.** The recordings still hold whatever their own bouts did to their listeners, at moments now unrelated to the bouts they are scored with. A real reaction would widen the null scores a little. And a rotation makes bouts and listeners strangers; a moment that is special for both, with no reaction, is not in it and not in the made-up worlds.

## What 2023 shows ([output](development.txt))

Exploratory. 2023 made the rules.

- 167 beginnings in 26 weeks. 410 cases for A at 155 beginnings in 24 weeks. 381 pairs at 103 beginnings in 14 weeks.
- **Rule A: -0.005 (-0.033 to +0.014)** of the minute. Null scores -0.024 to +0.022. One week left out: -0.017 to -0.0004. *Open:* the interval reaches below -0.030. One week holds 21% of the cases, and the 24 weeks weigh as 8.8.
- **The change with its sign: -0.020 (-0.037 to +0.008).** Inside 0.04: the changes cancel, as in T-2038.
- **B, no vote: +0.001 (-0.079 to +0.070)** steps of twelve. Null scores -0.081 to +0.054.
- **B one minute earlier**, together before minus together earlier: **-0.071 (-0.119 to +0.006)**, with null scores from -0.064 to +0.085. It lies just below them: pairs were less at once in the minute before the slow click than a minute earlier. This is one of eight checks on the season that made the rules. If the test seasons show it, it speaks for a moment that is special for everyone before any slow click, the strongest other explanation.
- Handovers +0.018 (-0.012 to +0.051), null scores -0.052 to +0.078. Version 2 had +0.15 here and called it a lead; nothing is left of it.
- Version 2 gave -0.003 for A and "no hidden change", and -0.04 for B. Version 1 gave +0.002 and -0.14.

## What the test can see

On 2023 alone: an effect put by hand into rotated tables, which hold no reaction. Rotations of seeds 0 to 99, read against the null scores of seeds 500 to 999, with the full verdict. The plant draws from `random.Random(10000 + seed)`, started anew for each rule.

| Share with the effect | A: score | A: more change | A: small | B: score | B: below, if it had a vote |
| ---: | ---: | ---: | ---: | ---: | ---: |
| none, of 500 | +0.002 | 7 | 152 | -0.015 | 7 |
| 5%, of 100 | +0.018 | 29 | 6 | -0.031 | 5 |
| 10% | +0.032 | 60 | 1 | -0.039 | 6 |
| 20% | +0.061 | 96 | 0 | -0.054 | 14 |
| 25% | +0.076 | 100 | 0 | -0.063 | 19 |
| 30% | +0.091 | 100 | 0 | -0.070 | 24 |
| 50% | +0.150 | 100 | 0 | -0.103 | 57 |

- **A plant.** For every case in turn, beginnings by recording name and `begin`, listeners in the order of the table, draw `r = random()`. Below half the share: no active step after. From half the share to the share: twelve. The minutes earlier and before stay as recorded.
- **B plant.** For every pair in turn whose two listeners each have 3 active steps or more before, pairs by the first listener and then the second, draw `random()`. Below the share: the second whale keeps its number of active steps after and moves them to the steps where the first is silent, earliest first; if these are too few, to the earliest steps where the first is active.
- A plant changes the minute after of its case and nothing else.

These numbers hold for the cases of 2023 and for these made-up effects. A reaction of another shape gives another score. A listener that goes from five active steps to seven instead of five to three changes as much as before, and A is blind to it. So is a reaction that lasts less than a few steps, or one that every listener shows in the minute earlier as well.

**A sees a tenth of the listeners in six trials of ten, and a fifth nearly always.** With no reaction it says "small" in three trials of ten on a season the size of 2023. The test seasons had about twice the beginnings by the count of version 1.

## What it cannot show

- **That a listener heard the slow click.** The recorder heard both whales. Their distance from each other is unknown.
- **Who the listeners are.** A listener is a direction, not a known whale. One whale may be two directions, and two whales one.
- **That a change is a reaction.** A bout may begin at a moment that is special for everyone: a change of depth, of prey, of noise. Rule A compares with the minute earlier of the same listener, which takes out its level and its usual unrest, and nothing else. This is the strongest other explanation of "more change".
- **A forecast.** A first click counts as a beginning because four more follow, each within 20 s of the one before, so up to 80 s later, and their gaps and scatter over the whole bout decide whether it is kept. A direction becomes a listener through its clicks in the whole recording, also after the beginning. Nobody could have chosen these cases at the moment of the first slow click. In 2023, 15 of the 410 cases have fewer than 30 clicks outside the minute after; the score without them is printed.
- **Masking.** A loud slow click hides faint clicks in its second ([the trap of T-2038](../slow-listeners/plan.md#a-trap-we-met)), and after a beginning slow clicks go on every 5 to 8 s. We removed clicks in the steps with a slow click on the same 100 rotations of 2023, with and without. For every beginning anew, every click of every listener in a filled step from `i - 25` to `i + 12` is dropped with chance 0.2; a character of 35 counts as 35 clicks. A moved by -0.002 on average and B by -0.001, and no count of verdicts moved by more than one. This is more than the trap takes.
- **Steps of 5 s** are all the tables have. Turn-taking click by click, or in steps of 2 or 10 s, cannot be looked at without the click times.
- **World 3.** Rule B has no vote.
- **Confirmation.** The recordings were used for T-2038 and more. A verdict here is exploratory and moves no check of the progress bar.

## After the score

Checks without a vote, named now. `ways.py score` prints all but the last two.

- **B** and **B one minute earlier:** together before minus together earlier, for the same pairs. With their null scores.
- **Handovers.** In a minute, a step counts for the first whale if only it is active, for the second if only it is, and for nobody otherwise. A handover is two steps of that minute with numbers `k` and `k + 1` that count for different whales, in either order. A pair's value is handovers after minus before. Score: summed over all pairs, divided by their number. With its null scores.
- **Listeners that are listeners without the minute after:** rule A on the cases whose clicks in the whole recording, minus those in the minute after, are 30 or more. A character of 35 counts as 35.
- **Each season alone**, both rules.
- **Pairs 60 degrees apart or more**, rule B.
- **Clear bouts only:** beginnings of bouts with 7 clicks or more and `scatter` below 0.050 as written in the table. All bouts still decide the four rules of a beginning.
- **No other bout in the minute after either:** beginnings with no filled step of another bout from `i` to `i + 12`. 163 of the 167 beginnings of 2023.
- **What the test seasons could see:** `ways.py plant` on them, with the masking lines.
- **A recount** by the second program that was written from this page alone, without the sections that hold results. `ways.py score` prints every score, interval end and null score it needs in full. Counts of beginnings, cases and weeks must be equal. Scores, the ends of the week intervals, the lowest and highest score with one week left out, the mean, the 13th and the 488th null score and the null scores of seeds 0 to 4 must agree within 0.000000001. The verdict of A and the three results of its null check must be the same words. If anything differs, no verdict is given until the cause is found. This page decides which program is right. If the page can be read both ways, both readings are reported, and a verdict is given only if they agree. Both counts stay on the result page. For 2023: [done](#the-recount-of-2023).

## Commands

Python 3.9 or later, standard library. We used 3.13.18. `score` and `plant` take about a minute each, `toy.py` a few minutes. No step needs a decision by hand.

```sh
cd experiments/slow-two-ways
python3 -I ways.py count ../slow-listeners 2023
python3 -I ways.py score ../slow-listeners 2023
python3 -I ways.py plant ../slow-listeners 2023
python3 -I toy.py
python3 -I v1_null.py FOLDER ../slow-listeners
```

`v1_null.py` takes a folder that holds `ways.py` of commit `506b1caac` under the name `ways_v1.py`, then the tables.

The test, once, after this commit and the owner's word. Without `--frozen` the program refuses 2022 and 2024.

```sh
python3 -I ways.py score ../slow-listeners 2022 2024 --frozen
```

## The recount of 2023

A second program was written by Codex on 24 December from this page without its results: the definitions, the two rules, the scores, the verdicts, the null check and the three checks on pairs and listeners, with the three tables of 2023 in a folder that held nothing else. It did not see `ways.py`. It was written once and run once, in six seconds.

- **Equal:** 229 bouts under rules 1 and 2, 42 and 20 that fail rules 3 and 4, 167 beginnings, 26 weeks; cases, beginnings and weeks of all six scores.
- **Within 0.000000001:** all six scores, their week intervals, the scores with one week left out, the mean, 13th and 488th null score of A and B, and the null scores of seeds 0 to 4.
- **The same words:** A open, the changes cancel, the three limits of the null check hold.
- **One difference, ours to repair.** The null check called "below" in 12 rotations by our program and in 11 by the recount. The rotation of seed 284 draws the same shifts as one of seeds 500 to 999, so its score equals the 13th null score. Our program added fractions week by week and landed one last digit below its equal. Equal is not below, so the recount was right. `ways.py` now adds whole numbers and divides once, as the recount does. Both give 11. One trial of the 10% plant was such a tie as well: 60 trials now, 61 before. No score changed in its first twelve digits.
- **What the text had left open,** by the recount's list, is now written: both ends of a range of steps, steps before step 0, a tie at a limit. It also asked which seeds give the mean for the bias limit: the null scores, seeds 0 to 499.

This recount was blind to the results. It is by a model, not by a person. For the test seasons the same second program is run after the score.

## What changed since version 2

All on 24 December 2026, on 2023 and on made-up tables only. Outputs of the readings we left: [trials.txt](trials.txt).

1. **No reference from elsewhere.** A case is compared with itself one minute earlier. Reason: [above](#a-listener-is-compared-with-itself-only). Matching, chance windows and length classes for a reference are gone. Length still groups the rotations.
2. **A beginning needs two whole minutes before it**, and three minutes without a slow click of another bout. 167 of the 229 beginnings of T-2038 in 2023, against 228 in version 2.
3. **First run of version 3, left.** It asked for two minutes without a slow click, not three. 175 beginnings, A -0.007 (-0.036 to +0.014), "open". The second review had found that a scored minute could lie in the minute after another bout began. In 8 of the 175 beginnings a bout that had ended lay in steps `i - 37` to `i - 26`; they hold 7 listeners. We did not look at their values. The change with its sign was -0.022 (-0.040 to +0.005) on that run, outside the margin by 0.0004, and is inside now.
4. **B lost its vote,** and with it the joint limit for the two predicted directions. On the first run its null check failed the bias limit by 0.0001. With rule 4 of a beginning it holds by 0.0003. We did not take the vote back: [the reasons](#rule-b-without-a-vote) do not hang on that digit.
5. **B is not matched** and needs no 3 active steps. Every pair 30 degrees apart counts.
6. **Limits.** 0.030 for A replaces 0.029. 0.060 for B is printed and decides nothing.
7. **The made-up tables get the whole program,** with their own rotations and verdicts, and two more worlds. One of them fails a limit, [as shown](#the-null-check).
8. **Smaller repairs** from the second review are in [its table](#answers-to-the-second-review).

## Answers to the second review

An adversarial review of version 2 by Codex, asked for by the owner on 24 December 2026, before any test score. Its text is not in the repository. It opened no table of 2022 or 2024. "Confirmed" means we checked the claim ourselves.

| | Finding | Answer |
| --- | --- | --- |
| 1 | With one week left out, the chance windows of that week still shaped the reference. The week interval ignored that the reference is estimated | Confirmed by reading. There is no reference now. A case uses its own recording, so leaving a week out and drawing weeks are exact |
| 2 | One flag joined the null checks of A and B, while the page spoke of each rule; `score` printed a verdict without the check | `score` runs the null check first and prints the verdict of A only if its limits hold. B has no vote |
| 3 | Rotations without a score were dropped in silence | A verdict needs 500 null scores. Fewer fails the null check |
| 4 | The tally lost a direction that is also small | Every pair of direction and size is counted and printed |
| 5 | Masking was measured on two different sets of rotations | Confirmed. Now the same 100 rotations with and without, with the mean difference. The way clicks are dropped is [written out](#what-it-cannot-show) |
| 6 | Tables with no reaction, where long bouts go with one kind of listener, give both predicted directions and pass the null check | Confirmed: A +0.14, B -0.92 over ten seasons. This ended version 2. The world is in `toy.py` as "kinds", with the onset five steps later so that version 3 has cases: version 3 gives +0.0001 there, version 2 +0.02 to +0.04 |
| 7 | The null check reads rotations against rotations | Kept as what it is, and said so. Tables made anew for five worlds get the whole program; limits and one failure are [above](#the-null-check) |
| 8 | The outcome of one case could decide whether another had a reference; the minute before could lie in the minute after an earlier beginning | No case depends on another now. Rule 4 of a beginning keeps the three minutes before the onset free of slow clicks of other bouts |
| 9 | Listeners are chosen with their later clicks, and the four next slow clicks need not lie within the scored minute | Confirmed, the sentence is corrected under [a forecast](#what-it-cannot-show). The check on listeners with 30 clicks outside the minute after is printed |
| 10 | A recount could agree to four decimals and differ in the verdict | Full values are printed. The recount must agree within 0.000000001 and in the words of the verdict. The page decides between two programs |
| 11 | The sign of B does not show fewer steps at once | Confirmed. One of the four reasons why B has no vote |
| 12 | "Small" without a direction was called a failure of an idea about direction; and A above zero does not show changes that cancel | The table of verdicts says what "small" rules out: 0.030 or more, either way. World 2 needs A above and the signed change inside 0.04 |

## Answers to the review of version 1

An adversarial review by Codex, asked for by the owner on 24 December 2026. Its text is not in the repository. Numbers are its own. "Confirmed" means we checked the claim against the program of version 1. Answers are those of version 3.

| | Finding | Answer |
| --- | --- | --- |
| 1.1 | The conditions of the verdicts overlap, and only the program orders them | Confirmed. Direction and size are read apart, with a table for every combination |
| 1.2 | The plant also changes chance windows | Confirmed. A plant changes the minute after of its case only |
| 1.3 | The plant used 400 draws and skipped the minimum cases | Every trial gets the full verdict |
| 1.4 | Pairs left out are not counted | Nothing is left out for want of a match now. `score` prints the beginnings that fail rules 3 and 4 |
| 1.5 | "Nothing after a beginning is read" was false for `count` | Confirmed. `count` decodes no click. What was counted is under [Seen before](#data) |
| 1.6 | The 90 s limit hangs on floating point | Times are whole hundredths of a second |
| 2.1, 2.2 | Neither rule is centred on zero | Confirmed by the owner and by us. Two repairs failed, the second in version 2. Now [a listener is compared with itself only](#a-listener-is-compared-with-itself-only), and the null check has limits |
| 2.3 | Later chance windows let the outcome decide who is analysed | Confirmed. There are no chance windows now |
| 2.4 | Beginnings and listeners are defined with what comes later | Stated as a look back |
| 2.5 | The minute before may hold slow clicks of another bout | Now part of a beginning: rule 4 |
| 2.6 | Masking can lower B | Measured, on the same rotations with and without |
| 3 | Eight rules missing from the text | All are in [Definitions](#definitions), the rules, [Score](#score-and-its-ranges) and the plants |
| 4.1 | "As they are on `main`" is no version | Commit, SHA-256 of nine files checked by the program, a stop on a recording in two tables |
| 4.2 | The later checks are loosely defined | Each is defined [above](#after-the-score) and printed |
| 4.3 | No null check, no rule for a week that dominates | [The null check](#the-null-check). One week left out is part of every verdict |
| 4.4 | No rule for a recount that differs | Stated [above](#after-the-score) |
| 5.1 | A score cannot give a share of listeners | The limit is in the units of the score. Shares only describe a plant |
| 5.2 | A negative A was called "nothing hidden" | "Less change" is its own verdict. Small is two-sided |
| 5.3 | B does not identify turn-taking | B has no vote, and neither have handovers |
| 5.4 | The power is overstated | Plants in data with no reaction, "small" under a plant shown |
| 5.5 | The joint chance of a false verdict is not known | One direction is predicted now. On rotated 2023 it was called in 7 of 500 |
| 5.6 | A minimum of weeks does not guard against one large week | Share of the largest week and weeks by weight are printed. A verdict needs every score with one week left out |

**From a second reader.** A note by ChatGPT for the owner, written before version 1, asked for four things. A look back and not a forecast: stated. One moving whale read as two: the 30 degrees and the check at 60. Other step lengths: the tables have 5 s only. A null that keeps each whale's own runs and moves the bouts: the rotations.
