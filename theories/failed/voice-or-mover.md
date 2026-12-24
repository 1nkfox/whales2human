# T-2629 · Meerkats come to a calling companion about as often as to one that walks the same way without the call

**One animal calls, and its companion comes over. Did it follow the voice, or the walk?** In sperm whales we cannot tell yet, because the caller is often unknown. So we asked it of meerkats, where caller and companion are both known.

- **No extra coming was seen.** After a "move call" 124 companions came at least 10 m closer. After the same movement of the same animal on the same day without a call, 122.6 would have. Ratio **1.01** (0.92 to 1.11). The planned answer is **no**.
- **Our planned test was weaker than the plan said.** Many of its "silent" moments lay just before a call. With this repaired the ratio is 0.96 (0.79 to 1.14). A link of 1.5 times still does not fit. One of 1.25 times cannot be ruled out.
- **The call does go with the caller's own walk.** After a move call the caller itself is 15 m away 1.8 times as often as after a like moment without one (1.5 times in the two minutes before the call). That can make a call look as if it moved others.

This is a check of a method. **No whale was scored, and nothing here shows anything about sperm whales.**

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2629](https://github.com/DenisSergeevitch/whales2human/pull/2629) · 24 December 2026 · follows [T-2406](../current/meerkat-control.md) and [T-128](voice-quorum.md) · [plan, public before the score](../../experiments/voice-or-mover/plan.md) · [output](../../experiments/voice-or-mover/output.txt) · [later checks](../../experiments/voice-or-mover/posthoc.txt)

## What we did

[Demartsev and colleagues](../../SOURCES.md#s2406d-meerkat-calls-and-positions) released wild meerkats with collars: the place of each animal every second, and calls marked with caller and kind. We used 23 dates from two families.

We took each first move call after two minutes without one, and each companion that sat on its own patch 5 to 50 m away. Did the companion come at least 10 m towards the place of the call within two minutes? We compared it with the ten most similar moments without a call, from the same caller on the same day. "Similar" covers how the caller walked before **and after** the moment, what the companion and the group were doing, and who else had called.

The **mirror** asks the same about the two minutes *before* the call. A call cannot bring anyone before it is given.

All 23 dates had been used in T-2406, whose answers we knew. This is a finer look at known recordings, not independent evidence.

## Result

| | Calls | Cases | Came | Expected | Ratio (95% range) |
| --- | ---: | ---: | ---: | ---: | --- |
| **After the call, same movement (planned)** | 248 | 894 | 124 | 122.6 | **1.01** (0.92 to 1.11), p .41 |
| Before the call (mirror) | 198 | 685 | 73 | 77.5 | 0.94 (0.77 to 1.11) |
| Without the largest group, L2019 | 152 | 474 | 80 | 74.5 | 1.07, p .10 |
| Caller matched only on its walk **before** the call | 248 | 894 | 124 | 109.0 | 1.14 (0.98 to 1.29), p .04 |

A case is one call and one companion. The unit of the test is the date.

The last row is the real forecast, since nobody knows at the call how the caller will walk on. It leans above 1, but it does not pass the rule either: against the mirror p is .051. Whatever is in it goes away once the caller's later walk is the same.

231 of the 479 first move calls had no companion that met the conditions. The result says nothing about those.

## What was wrong with our test

Found after the score. A "silent" moment only had to be silent *so far*. The caller could call later, and in **59%** of the compared moments it did so within two minutes. Often they were the run-up to the very call they were compared with. If companions answer calls, those moments hold some of the answers too, and the ratio is pulled towards 1.

The plan did not see this, because its planted effect touched only the calls. We planted again, letting each made-up call work from its own moment on:

| Planted link | Planned test: ratio shown | says yes | says no | Repaired test: ratio shown | says yes | says no |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.5 times | 1.23 | **30%** | 62% | 1.33 | 41% | 25% |
| 2 times | 1.39 | 78% | 8% | 1.72 | 99% | 0% |

The plan had promised 85.5% for 1.5 times. **So a "no" from this rule does not by itself rule out 1.5, and we withdraw that reading.** The "repaired" test takes only moments when the caller stays without a move call for the whole two minutes.

What the numbers do rule out comes from how low the ratio is. With 1.5 planted, none of 200 made-up studies came out as low as the real one, in either test. With 1.25 planted, 5.5% and 3% did. These studies share the same tracks, so real uncertainty is somewhat larger. The date ranges say the same: 1.5 times would show as 1.25 or 1.35, above the upper ends of 1.11 and 1.14.

## We tried to break it

Chosen after the score. Every version of the planned rule for move calls says no. The closest is the second row below, which misses the first condition at p .051 and meets the other two.

| Change | Ratio |
| --- | --- |
| Compared moments silent for the whole window | 0.96 (0.79 to 1.14) |
| The same, caller matched only before the call | 1.19 (0.98 to 1.45) |
| 3 or 30 compared moments instead of 10 | 1.01, 1.04 |
| 5, 15 or 20 m instead of 10 | 1.02, 1.03, 0.99 |
| Caller's walk counted once or four times instead of twice | 1.00, 1.04 |
| Lead calls counted as well | 1.00 |
| Any one date left out | 0.99 to 1.03 |

Planned rows without a vote: 15 m in any direction, the act of T-2406, gives 1.09 (0.99 to 1.18). By distance: 1.04 at 5 to 15 m, 1.03 at 15 to 30 m, 0.93 at 30 to 50 m. By group: 1.20, 1.03 and 0.91.

**One other call behaves differently.** We ran six other kinds. After **alarm calls** companions came 1.36 times as often (1.11 to 1.61, 168 calls), and 1.03 times in the mirror. With compared moments free of alarms it is 1.57 (1.18 to 2.00). It would pass the rule we had set for move calls. We picked it out of six, and both animals may be running from the same danger to the same hole. When no other animal had called an alarm just before, it no longer clearly beats its mirror (p .14). It is a lead, not a finding. Social and aggressive calls show the reverse: more coming *before* the call (1.27 and 1.37) than after it (1.03 and 1.00).

## What this means for the test on whales

- **Ask what the caller did.** A coda followed by a companion's dive says little until it is compared with the caller doing the same without a coda. In meerkats this step takes the lean from 1.14 to 1.01.
- **Compared moments must stay silent throughout the window.** Otherwise the test hides the link it looks for.
- **It takes far more pairs than we have.** Here about 120 expected acts on 23 days were enough for a link of 2 times and not for 1.5. The plan's figure of 60 acts for 1.5 times was too low. A sperm whale at the surface dived within two minutes at 3.2% of the moments in [T-128](voice-quorum.md). So 120 acts need about 3,800 first codas with a companion at the surface. If a pair of tags gave 20 such codas a day, a guess, that is about 190 pair-days with one clock. The project has two or three pairs.

## Limits

- The published playbacks ([S-BQ11](../../SOURCES.md#s-bq11-quorum-calls)) moved groups with move calls when group members called too. We do not contradict them. We followed single companions for two minutes, not the group for ten.
- If callers wait for others to come before they walk on, comparing like walks removes part of a real answer. The row without the later walk is there for that reason.
- "Without the call" means without a move call. The caller may have given other calls.
- Animals without a collar and calls not marked are missing.
- Two families, one of them followed in two years.
- We looked for open data on toothed whales first and found none that fit. The [plan](../../experiments/voice-or-mover/plan.md#why-meerkats) lists them.

## Checks

A [second program](../../experiments/voice-or-mover/check.py), written from the plan with its own code, finds the same 248 calls, 894 cases, 124 that came and 122.6 expected, the same mirror and the same repaired row ([output](../../experiments/voice-or-mover/check.txt)). It is by the same agent, so it checks the program and not the idea. No person and no other agent has checked this yet.

```
python3 -I experiments/voice-or-mover/score.py --made-up DIR   # about 5 minutes
python3 -I experiments/voice-or-mover/score.py DIR             # 6 seconds
python3 -I experiments/voice-or-mover/posthoc.py DIR           # up to 8 minutes
python3 -I experiments/voice-or-mover/check.py DIR             # 12 seconds
```

`DIR` holds the unpacked [archive](https://data.mendeley.com/public-api/zip/f6y7pcvz9p/download/1). Needs numpy (we used 2.4.1).

Data: Demartsev, Averly, Johnson-Ulrich, Sridhar, Leonardos, Vining, Thomas, Manser and Strandburg-Peshkin, [S2406D](../../SOURCES.md#s2406d-meerkat-calls-and-positions), CC BY 4.0.
