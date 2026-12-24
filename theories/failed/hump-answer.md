# T-2573 · Do humpback whales answer each other? A vote that passed for the wrong reason

**Withdrawn. The planned vote passed clearly, and most of what it counted was one whale talking.** In five groups of humpbacks with a tag on every whale, 104 of 742 runs of calls began within four seconds of a companion's call, against 45 by chance (p = .0002, five of five groups). Then we asked where the sound came from. In 24 of 37 "answers" that we could check it came from the same place as the call before. With only those callers who are clearly told, 4 answers are left, and chance gives 4.2. **For work on exchanges in any whale: when animals are close, "the loudest tag is the caller" makes conversations out of monologues.**

2026-12-24 · planned vote passed, claim withdrawn · @boris-timofeenko · [#2573](https://github.com/DenisSergeevitch/whales2human/pull/2573) · [Plan](../../experiments/hump-answer/plan.md) in [6bbef57](https://github.com/boris-timofeenko/whales2human/commit/6bbef57d0735476decae68bdda0296e3112e5df4), before any time between callers was looked at · [Output](../../experiments/hump-answer/results/)

## Why this looked like the plainest case

In our sperm whale tables one tag hears several whales. [Shearer and colleagues (2026)](https://doi.org/10.1098/rsos.252447) tagged every member of five feeding groups off New England, two or three whales each. The caller of a call is the whale whose tag has it loudest. We asked whether one whale's call tells when another begins, beyond its own rhythm and the busy minutes that they share.

## The vote

| | Runs begun as answers | By chance | p |
| --- | ---: | ---: | ---: |
| **All hours, the vote** | **104 of 742** | 44.6 | .0002 |
| Only hours without other whales near | 25 of 258 | 10.2 | .0002 |

The plan named the trap: a call given to the wrong whale looks like a prompt answer. We guarded against single calls of that kind. That was not enough, since the mark can change for the rest of a run.

## What broke it

**Arrival times.** The files of one call on two tags can be laid over each other to a fraction of a millisecond. If the caller changes from the wearer of one tag to that of the other, the lag between the tags must change by twice the time that sound needs between them, 2.7 ms for whales only 2 m apart. The same source keeps its lag.

| Two calls less than 4 s apart, or as named | Lag kept within 1.5 ms |
| --- | ---: |
| Marked caller the same | 1,028 of 1,172 (88%) |
| **Marked caller changes** | **47 of 69 (68%)** |
| **The "answers" of the vote** | **24 of 37 (65%)** |
| Calls a minute apart | 1,024 of 3,771 (27%) |

**Loudness.** How far the marks can be trusted depends on how much louder the call is on the tag of its caller (`groups.py`).

| Group | Louder by, median | Marked change of caller, lag kept | "Answers" against chance |
| --- | ---: | ---: | ---: |
| mn23_201 | **1.3 dB** | 26 of 27 | **48 against 13** |
| mn23_204 | 5.3 dB | 12 of 18 | 21 against 12 |
| mn24_202 | 9.2 dB | 6 of 10 | 11 against 4 |
| mn25_174 | 12.1 dB | 2 of 12 | 19 against 12 |
| mn25_176 | 9.5 dB | 1 of 2 | 5 against 3 |

The group with the poorest marks gives the most "answers". In mn25_174 the marks hold, and the lag does change with the caller, by 6 ms in the median. So the method can see a change of caller where there is one.

**Clear callers only** (`loud.py`, exploratory): with 6 dB or more on every other tag, 4 of 227 runs begin as answers, 4.2 by chance.

**Second program,** no shared code, plain correlation in another band: marked caller the same, lag kept in 479 of 550. Marked caller changes, 33 of 46.

## What to preserve

- **Do not take the loudest tag for the caller when whales are close.** Ask for a margin, 6 dB here, or for the arrival times. Our chance level, which moves one whale's calls against the other's, does not see this fault, because the fault moves away with the shift.
- The way to tell callers by arrival at two tags works on short cut-out files, though their times are rounded to a tenth of a second. The lag is then known within 100 ms only, which is enough.
- **Not answered:** whether humpbacks answer each other. With clear callers so few runs are left that only a strong habit would show.

## What was known

An agent searched for one evening. [Zeh and colleagues (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10933536) had seven other fully tagged groups in the same waters. More than half of the gaps between calls of different whales were under 100 s, which they call a likely response. We saw no comparison with chance there. Shearer and colleagues ask whether an accelerometer can tell the caller, and use the loudest tag as the truth. If that truth is off in close groups, their share of calls that shake the caller's tag could be too low. We have not tested that.

## Limits

- The lag could be measured well in 37 of 104 answers. The others may differ.
- A lag that is kept shows one place and not one whale. Two whales closer than a metre to each other would look alike.
- In 50 of 95 jumps of the lag within runs of mn23_204 the other lag is a lesser peak of the same call (control 4, `echo.py`), so an echo or the pulse of the call can feign a second caller too.
- The arrival times were not in the plan. They were looked at because the levels differed so little.

## Credit

Tags, sound and marks: **Jeanne Shearer, Susan Parks, Douglas Gillespie, Kenneth Shorter, Dave Wiley, Melanie Smith and Frants Jensen**, [S2573H](../../SOURCES.md#s2573h-humpback-groups-with-a-tag-on-every-whale), CC BY 4.0. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
