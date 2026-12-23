# T-2408 · Humpback whales reply to each other within seconds

**Not shown.** Taken as labelled, humpbacks start calling right after another whale 1.31 times as often as chance (p = .0035). Among calls whose caller is clear, nothing is left: **13 such starts against 15.4 by chance**. Two calls in a hundred given to the wrong whale are enough to make the effect.

**What stands: they call in the same minutes.** In a pair, 48% of calls are followed by one of the other whale within 100 s, against 22% if each kept its own time. That is not a reply. It looks the same when one whale's calls are moved by 8 to 16 s.

This does not show that humpbacks ignore each other. Whales side by side may well answer, and exactly there the tags cannot tell who called.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2408](https://github.com/DenisSergeevitch/whales2human/pull/2408) · 23 December 2026 · [plan, public before the score](../../experiments/humpback-reply/plan.md) · [output](../../experiments/humpback-reply/output.txt) · [later checks](../../experiments/humpback-reply/after.txt)

## The claim we tested

[Zeh et al. (2024)](https://doi.org/10.1098/rsos.231608) put a sound tag on every whale of small groups. A call belongs to the whale whose tag recorded it loudest. They write that "most calls received a likely response from a conspecific within 100 s": when the caller changes, 58% of the changes come within 100 s. The paper gives no chance level and leaves open whether this is call and response.

Their tables need a login. We used the next release of the same team with the same rule, [Shearer et al. (2026)](https://doi.org/10.5281/zenodo.18530673): 12 tags, five groups, 3,668 calls with a caller. So this is a test on **other whales**, and its authors make no claim about replies.

## Result

"Start" is a call after 10 quiet seconds. We count starts that come while the other whale calls or at most 5 s after. Chance is the same count after moving the other whale by 8 to 16 s.

| Calls used | Starts | Right after the other | By chance | Ratio | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| All, as labelled, five groups | 999 | 141 | 107.8 | **1.31** | .0035 |
| **Clear caller, groups B and C, planned** | 279 | **13** | **15.4** | **0.84** | .88 |
| B and C, as many calls picked at random, after the score | | | | 1.26 | |

"Clear" means at least 6 dB louder on the caller's tag than on any other, or not on another tag at all. B and C are the groups where most calls are clear.

By the rule fixed before the score: **no reply seen.** With a fifth of the starts planted as replies the ratio is above 1.19 in 97.5% of trials. Rarer replies may be missed: 10% are found in 60% of trials. None of 200 random picks of calls came as low as 0.84.

## Why the labels matter

| Group | Calls | Caller's copy louder by, median | Our measurement contradicts the label |
| --- | ---: | ---: | ---: |
| B | 356 | 9.5 dB | 9% |
| C | 833 | 11.5 dB | 4% |
| D | 885 | 4.7 dB | 10% |
| E | 861 | **0.6 dB** | **43%** |

A was not measured. When a whale calls several times and one call is given to its neighbour, the neighbour seems to answer at once. We planted this in pairs of whales from different groups, which never met:

| Calls given to the wrong whale | Ratio | Trials with p ≤ .05 |
| --- | ---: | ---: |
| 0% | 0.98 | 1% |
| **2%** | **1.46** | **100%** |
| 10% | 1.67 | 100% |

Group E, with the least certain callers, has the strongest effect (1.61). Without it the other four give 1.14.

**One of our own ideas failed.** We had suspected that in D and E a single whale was split in two. Then the caller would change at random from call to call. It changes only about 0.6 times as often, so the labels do carry information. A few errors among them are enough, and we cannot say which calls they are.

## 100 seconds cannot tell

| Changes of caller within 100 s | Share |
| --- | ---: |
| This data set | 84% |
| One whale moved by 8 to 16 s | 83% |
| One whale moved anywhere in the record | 68% |
| Whales from different groups, which never met | 70% (60 to 77) |
| Zeh et al., their groups | 58% |

Whales that never met reach the published share. Groups differ in how much they call, so compare the 58% with care.

**Shared minutes are real, though.** They hold for clear calls in B, D and E, for example 67% of calls against 8% in B. In C they do not stand out.

## What this means for sperm whales

- **Give a chance level that keeps the shared minutes.** "Answered within so many seconds" means nothing without it.
- **Ask how sure the caller is, and repeat the test on the sure ones.** Quick exchanges are what a labelling error looks like. [T-2381](https://github.com/DenisSergeevitch/whales2human/pull/2381) found the same in dwarf sperm whales, by another route.

## Limits

- **Clear calls come from whales that are apart.** If they answer only side by side, we threw the answers away. Directions of the sound at each tag, or an array, would settle it.
- Replies slower than about 8 s are hard to see. With 20 s allowed, clear calls give 32 against 30.1.
- The clear result rests on two groups and few starts. All five groups together give 17 against 18.3.
- The levels are our measurement, from sound cut around each call. The team compared levels on screen. Zeh et al. report a mean difference of 15 dB, so their labels may be better than these.
- In part of the time an untagged whale was near. Its calls go to the loudest tag.
- We knew the level differences when we wrote the plan, and nothing about who calls after whom. The tables on wrong labels and random picks were made after the score.

## Checks

The clear result stays near 1 with 3 or 10 dB as the limit, 3, 10 or 20 s for a reply, 5 or 20 s of quiet, and other moves: ratios from 0.75 to 1.12, no p below .33. A second program by the same agent, with its own matching and its own measure of loudness, gives 139 against 106.8 for all calls and 13 against 16.9 for clear ones ([output](../../experiments/humpback-reply/check.txt)). No person has checked this, and nobody listened to the calls.

Replay: the [commands in the plan](../../experiments/humpback-reply/plan.md#replay), then `after.py` and `check.py` with the same two folders. Python 3.14.3, numpy 2.5.5. The ten sound archives are 2.9 GB to download and 4.6 GB unpacked, and `shrink.py` makes 264 MB of them.

Data: Shearer, Parks, Gillespie, Shorter, Wiley, Smith and Jensen, CC BY 4.0. Claim: Zeh, Perez-Marrufo, Adcock, Jensen, Knapp, Robbins, Tackaberry, Weinrich, Friedlaender, Wiley and Parks.
