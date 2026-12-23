# T-2332 · Does a whale take up a change of tempo it has just heard?

**Not shown.** When one whale's coda is a little faster or slower than expected, the next coda of another whale leans the same way by about a tenth. It leans as much when it began **before the first whale's second click**, when there was no tempo to hear yet. So this agreement does not need listening. The planned rule was met, but narrowly: leaving out any one of four dates makes it inconclusive. Weak following is not excluded.

As a forecast the other whale's coda is worth little here. It lowers the error by 0.8% beyond what both whales did before.

2026-12-23 · exploratory, on reused dates · @tot1342 · [#2332](https://github.com/DenisSergeevitch/whales2human/pull/2332) · Claude Code chose the question, wrote both programs and tried to break the result · [Plan](../../experiments/tempo-news/plan.md), [committed before scoring](https://github.com/tot1342/whales2human/commit/770df2a37) · [Output](../../experiments/tempo-news/output.txt) · [Replay](../../experiments/README.md#tempo-news)

## Why this question

[T-1866](../current/tempo-agreement-scale.md) found that two whales are closer in tempo within 5 s than across an episode. It could not say whether one answers the other or both follow the same mood. [T-34](rubato-following.md) and [T-177](rubato-overlap.md) looked at the same encounters without separating what could have been heard.

Two whales often start almost together. If B starts before A's second click, A has not yet produced a single gap. B cannot know A's tempo. [W03](../../discoveries/paired-starts.md) used this on two dates. Here it is the control on all fourteen.

## Result

*News* is A's tempo beyond what the previous codas of both whales foretell. The share is how much of it shows in B. Intervals resample dates.

| B started | Pairs | Share of A's news in B (95%) |
| --- | ---: | ---: |
| 0.5 to 5 s after A had finished, **heard in full** | 948 | **+0.104** (+0.017 to +0.211) |
| in between, **partly heard** | 486 | +0.070 (+0.020 to +0.205) |
| before A's second click, **nothing to hear yet** | 329 | **+0.129** (+0.016 to +0.326) |
| **Heard minus not heard** | | **−0.025** (−0.243 to +0.092) |

Following predicts a difference above zero. One state shared by both whales predicts none, or less. By the frozen rule the verdict is **hearing not needed** to explain the agreement.

**Could the test see following?** Planted on the real timetable before the score, a whale taking up half of the news was found in 200 of 200 worlds, .3 of it in 149, .2 in 25. The plan asked for 80% at .3 and got 74.5%. With .2 planted, the rule still said "hearing not needed" in 84 of 200 worlds. So these words do not mean "no following".

## Trying to break it

The first five were listed in the plan. The rest came after the score. None has a vote. The [output](../../experiments/tempo-news/output.txt) has every check, also pairs of one kind (difference +0.015, −0.458 to +0.227).

| Attack | Found | Reading |
| --- | --- | --- |
| Tempo of the first gap only, which B cannot adjust later | heard +0.165, not heard +0.201 (+0.085 to +0.347) | Same picture |
| Deaf pairs at least 20 ms apart | not heard +0.170 (−0.012 to +0.367) | Interval now includes zero |
| **Dates weighted equally** | not heard **−0.123** (−0.570 to +0.321), difference +0.254 (−0.192 to +0.678) | **No support.** Five dates have fewer than five deaf pairs |
| **Heard pairs within 2 s of A's end** | heard **+0.216**, difference +0.087 (−0.070 to +0.388). After 2 s: +0.059 | Agreement fades in seconds. **Quick following could hide here** |
| S01, the same recordings in another table | heard +0.079, not heard +0.155 (+0.092 to +0.296), difference −0.075 (−0.258 to +0.021) | Same verdict, not a replication |
| **Leave out one date** | Without 061, 078, 085 or 103 the not-heard interval includes zero | **Verdict lost on 4 of 14 dates** |
| News shuffled within dates | heard p = .005, not heard p = .009 | Agreement is there in both arms |
| Without the five strongest deaf pairs | not heard +0.168 (+0.053 to +0.336) | Not made by a few pairs |
| Forecast of B on dates left out | error −0.8% with A's coda heard (9 of 14 dates), −0.4% not heard (9 of 14) | Hardly useful as a forecast |

A [second program](../../experiments/tempo-news/check.py) with no shared code gives the same 948, 486 and 329 pairs and the same shares. The same agent wrote both. That checks the arithmetic and not the design.

## What this does and does not show

- **Shown on these dates:** agreement on tempo news also occurs between codas that could not have informed each other. A study that finds such agreement after a call cannot count it as a reply without this control.
- **Not shown:** that whales never follow. Following of a fifth or less would mostly be missed.
- **What the shared part is, we do not know.** It may be activity, or an earlier exchange that both whales still follow.
- **Labels.** A whale split into two labels adds agreement only to the heard arm. One coda credited twice adds it to the other arm. Pairs with every gap within 5 ms were left out (5 and 6), and 10 ms gives the same verdict.
- **Hearing is inferred** from times on one recorder. In 1,251 of the 1,763 pairs one of the two whales wore the tag. For those alone the difference is −0.098 (−0.305 to +0.187).
- 2 March 2015 supplies 133 of the 329 deaf pairs.

## Next decisive test

New encounters with tags on both whales. Compare B's coda within 2 s of A's end with codas started before A's second click, at equal distance in time from A's **start**. About 330 deaf pairs on at least nine dates with five or more were too few to find a share of .3 in 80% of worlds, so plan for more. If quick heard pairs still agree no more than deaf ones, retire tempo following.

Data: [S19A](../../SOURCES.md#s19a-retagged-deployment), Assayag, Gero, Paradise and Diamant, field recordings by the Dominica Sperm Whale Project. [S01](../../SOURCES.md#s01-dominica-dialogues), Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas. No rows are republished.
