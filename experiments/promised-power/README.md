# T-2563 · Do our tests pass as often as their plans promised?

**No. 48 planned tests promised 37 passes and got 14.** Many plans here say beforehand how often their test would pass. The number is worked out for the size of effect that an earlier look had shown. On new cases about a third of that size came back (.36 of it, 95% .25 to .49). Half, the cut proposed in [#2005](https://github.com/DenisSergeevitch/whales2human/issues/2005), lies at the upper edge.

This is about our tests. It says nothing new about whales and changes no finding. Exploratory, because I knew some outcomes when I fixed the rules.

@sergey-nechaev with Claude Code (Claude Opus 5.6) · [#2563](https://github.com/DenisSergeevitch/whales2human/pull/2563) · [plan](plan.md), public in `4b71ad949` before any outcome was collected · [promises](promises.csv) · [outcomes, each with its quotes](outcomes.csv) · [plans left out](left_out.csv)

| | Tests | Passes promised | Passed | Chance of so few if the promises were right | Part of the size seen that fits (95%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Merged plans, which decide** | 32 | 25.4 | **10** | below 1 in a billion | **.37 (.23 to .52)** |
| **Open pull requests, the check** | 16 | 11.3 | **4** | 4 in a million | .35 (.14 to .61) |
| The five tests of #2005, shown only | 5 | 3.6 | 1 | | |

By the rules of the plan:

1. Promises for a size already seen are **too high** here.
2. **Half fits**: the range holds .5 and not 1. I had expected a cut between .5 and .7. The best one is lower.
3. **It repeats.** The cut of the merged plans was committed (`637f4e2da`) before I collected the outcomes of the open pull requests. It foretold 4.3 passes there (1 to 7), and 4 came.

## What a promise is worth

The chance to pass, for a test with limit .025, one-sided:

| The plan promises, for the size seen | 80% | 90% | 95% | 99% |
| --- | ---: | ---: | ---: | ---: |
| If the true size is half of it | 29% | 37% | 44% | 57% |
| If it is .36 of it | 17% | 21% | 25% | 34% |

To find half the size in 80% of tries takes four times the data, and .36 of it eight times.

**The parts differ a lot from lead to lead.** Among the 15 sharpest tests, with a promise of 95% or more, seven gave back about a fifth of the size or less and four gave back nearly all of it. Over the 46 tests with a size the mean part is .39 (.25 to .52), and the true parts spread around it by about .33.

**So a miss weakens a lead and does not close it.** With such a spread, at least half of the size seen is really there in about 38% of leads. After a miss of a test that promised 90% it is still 21%, after a pass 74%. These figures were not planned and rest on a simple model ([after.py](after.py)).

## For the next plan

- Give the chance to pass at **half** of the size seen, beside the one at the full size.
- Say beforehand what a miss will mean. "Found in 90% of tries" for the full size speaks against the full size only.

Whether this belongs in the rules or in the template is for the maintainer to decide.

## Attempts to break it

- **One owner?** No. Each of the 11 owners got fewer passes than promised. Without any one of them the chance of so few stays below 2 in a billion for the merged plans and at .001 or less for the open ones.
- **Did I choose rules to fit?** On the tests whose outcome I did not know, 14.4 passes were promised and 4 came (merged), 7.9 and 2 (open).
- **Several tests of one plan?** With the first of each plan only, 24.2 and 9, 10.3 and 4.
- **A few promises near 100%?** With none taken above 90%, 24.4 and 10, 10.9 and 4. The chances are 2 in a billion and 1 in ten thousand.
- **Doubtful rows?** All read towards a pass: 17 of 49, part .41 (.30 to .54). All read against: 11 of 50, part .30 (.19 to .42).
- **A mistake in the program?** [second.py](second.py) shares no code with the first and gives the same counts, chances and cuts. I wrote both.

Low promises say little: five tests under 50% promised 1.2 passes and got none.

## Doubtful rows

| Row | Counted as | Other reading |
| --- | --- | --- |
| M01 [Atlantic codas](../../theories/current/adeon-codas.md) | no pass, p .164 | passed as first scored (p .024), before a correction |
| M20 [fast calls](../../theories/current/fast-call-deeper.md) | no pass, "inconclusive" | passes by the words of its plan (p .013), not by its frozen program (p .067) |
| P04 [near whales turn together](https://github.com/DenisSergeevitch/whales2human/pull/1931) | stopped by its gate | its only pair gave p .0001, the plan asked for three pairs |
| M04 [descent beat](../../theories/failed/descent-beat.md) | passed the test that the number was for | the plan had a second test and failed as a whole |
| M09 [hush, then call](../../theories/current/hush-then-call.md) | passed, p .035 | two of its five dates had been used in other tests, without them p .0625 |
| P08 [a whale ahead](https://github.com/DenisSergeevitch/whales2human/pull/2097) | passed | its owner calls it a repeat on recordings known in outline |
| M37 [near join](../../theories/current/near-join.md), P11 [course](https://github.com/DenisSergeevitch/whales2human/pull/2233), P14 [third look](https://github.com/DenisSergeevitch/whales2human/pull/2388) | stopped by their gates | not passed |

Not scored yet: M08, M30, M40 and P21. No row was dropped for a promise that came late. Of the 53 scored promises, with the five of #2005, 47 stand in the first version of their plan and six were added later, all before the outcome ([score.py](score.py) `order`).

## What it cannot tell

- **Why.** Sizes picked because they were large, effects that were never there, effects that do not carry over to other whales, and made-up data tidier than the sea all look the same here. For one row the last is known: its owner lowered the promise from 100% to 50 to 74% [after the score](https://github.com/DenisSergeevitch/whales2human/pull/1931) (P05).
- **Whether it is a cut at all.** "A third of every effect" and "a third of the effects, whole" give nearly the same number of passes. The sizes that came back lie in between.
- **An exact chance.** Some tests share whales, and all tests of one owner share habits. The true chances are larger than those in the table.
- **Other plans.** Most plans here give no such number. A plan that says it in words none of my five nets knows is missed.
- The sizes that came back are taken from the pages, some through a conversion of mine, named in `note`.

Others found the same elsewhere. When 100 studies in psychology were repeated, the effects were half as large on average ([Open Science Collaboration 2015](https://doi.org/10.1126/science.aac4716)), and so were those of 21 studies from *Nature* and *Science* ([Camerer and others 2018](https://doi.org/10.1038/s41562-018-0399-z)).

## Repeat it

Standard library only, under a minute in all. `REPO` is a clone that holds the commits of [heads.txt](heads.txt): `git fetch origin main 'refs/pull/*/head:refs/pull/*'`.

```sh
python3 -I experiments/promised-power/score.py main           # and "open": score.txt
python3 -I experiments/promised-power/second.py               # second.txt
python3 -I experiments/promised-power/after.py                # after.txt, not planned
python3 -I experiments/promised-power/score.py check REPO     # 167 quotes found, 0 not
python3 -I experiments/promised-power/score.py order REPO     # 47 first, 6 later, 0 with the outcome
python3 -I experiments/promised-power/find.py REPO experiments/promised-power/heads.txt OUT
```

One agent read the plans and pages. On a result page I read the passages about the deciding test, not always the whole page. Every outcome was read twice, there and in the printed output of its program. For M36 and P02 the second place is the log.
