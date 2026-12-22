# Does the second whale stop hunting because the first fell silent, or because they come up together?

**Unclear, and the lead did not carry over to the one new date.** [T-1229](companion-stop.md) found that a whale which begins its dive
3 to 15 minutes after a companion tends to stop clicking early once the companion has stopped. We looked at the minutes
**before** the companion stopped as well. A whale that reacts to silence has nothing to react to yet. A whale on a shared schedule may already be leaving.

On nine dates, 13 of these dives ended in the ten minutes after the companion's last click, where the whale's own other dives predict 8.8.
In the ten minutes before it 3 ended, against 2.5. The excess after is not clearly larger than the one before (p = .11), so the rule we wrote down gives no verdict.

**Two facts speak against a simple reaction to silence.**

- On the new date, two whales off Norway that could hear each other, 3 dives ended after the stop where 4.0 were expected.
- On the dates T-1229 used, whales that began **under** 3 minutes later heard the same silence. They stopped early no more often than usual, 8 against 10.3.

Plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, committed before the score](../../experiments/silence-or-schedule/plan.md)
· [full output](../../experiments/silence-or-schedule/output.txt) · [replay](../../experiments/README.md#silence-or-schedule).
Exploratory on eight reused dates. The ninth was new to this question, though other tests here have used it.

## The score

Dives begun 3 to 15 minutes after a companion's. Ends of the listener's dive against its own other dives that lasted as long.

| Dates | Later starts | 10 min before the stop | 10 min after | Before and after, p | After minus before, p | By the rule |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Nine near dates, which decide** | 24 | 3 vs 2.45 | 13 vs 8.82 | .041 | .109 | **Unclear** |
| Eight reused dates | 17 | 3 vs 2.36 | 10 vs 4.78 | .003 | .036 | Silence |
| New near pair, 2019-08-29 | 7 | 0 vs 0.09 | 3 vs 4.04 | .778 | .734 | No early quitting |
| Far pair, 2017-07-05, 40–54 km apart | 2 | 0 vs 0.00 | 1 vs 0.25 | .249 | .249 | Two cases, no use |

p is one-sided, from 9,999 shuffles of each listener's own dive lengths over its true dive starts.

**The reused row is not a confirmation.** The 3 to 15 minute band was picked on those dates because it looked strong.
It adds one thing: the early quitting T-1229 saw really does sit after the stop and not before it.

**The pooled result hangs on single dates.** Without any one of six of the nine dates the combined p rises above .05.
A window of 15 minutes instead of 10 would have given "silence", one of 5 minutes "no early quitting". Ten was fixed in advance.

## Trying to break it

Chosen after the score, in [checks.py](../../experiments/silence-or-schedule/checks.py).

- **The same silence, another listener.** Ends in the ten minutes after the stop, by when the listener began:

  | Listener began | Eight reused dates | Nine near dates |
  | --- | ---: | ---: |
  | 3–15 min later | 10 vs 4.78 (p .002) | 13 vs 8.82 (p .037) |
  | 0–3 min later | 8 vs 10.28 (p .88) | 9 vs 10.37 (p .75) |
  | 0–3 min earlier | 6 vs 5.75 (p .46) | 6 vs 5.75 (p .46) |
  | 3–15 min earlier | 3 vs 1.96 (p .20) | 3 vs 2.63 (p .43) |
  | All | 27 vs 22.76 (p .08) | 31 vs 27.56 (p .17) |

  Choosing the best of these four bands by luck does as well as the real one in 0.3% of shuffles on the reused dates, and in 12% once the new date is in.
- **Could a schedule look like this?** One that aims at the companion's stop itself rarely does: at most 1% of simulated worlds have as few ends before
  and as many after as the reused dates. One that aims 3 to 5 minutes **later** does so in 2 to 8%. Coming up shortly after a companion would leave the same trace as hearing it stop. So the schedule is not excluded.
- **Runs that are not one dive.** Six Norwegian runs of clicks hold a visit to the surface, because those whales kept clicking. Two on 241b last 88 and 125 minutes, and
  gave two listeners a companion's "stop" that was no such thing. Without them the nine dates give 13 vs 9.03 after the stop (combined p .046, after minus before p .118) and the new pair 3 vs 4.25. Same verdict.
- **Drift over the day.** Rotating a whale's dives instead of shuffling them gives p .044 and .090.
- **Recount.** [recount.py](../../experiments/silence-or-schedule/recount.py) shares no code with the scorer or T-1229 and uses plain loops. Every count and expected value agrees. The same agent wrote both.

## What this does not say

- **It does not refute T-1229.** The new date has seven cases. If seven listeners in ten truly reacted, it would have shown that only 35% of the time.
  With all nine dates a strong reaction gets the verdict "silence" in 62% of simulated worlds, and one of four in ten in 20%.
- Few dives could have ended before the stop at all (2.5 expected), so "no excess before" is weak evidence too.
- Shared prey stays open. Two whales may leave a spent patch a few minutes apart.
- Nothing shows that a listener heard a particular stop. On the new date the two tags share 2,319 clicks, so sound passed between the whales that day.
- The new date is from Norway, six of the eight reused ones from Dominica. A difference in habit could hide a real effect.

## What would settle it

A date where the companion stops and **stays down**, or surfaces while still clicking. Silence and surfacing then come apart, which no larger count of ordinary dives achieves.
Failing that, new close pairs scored with this rule unchanged, and with listeners that began 0 to 3 minutes later named in advance as the control.

Data: click times from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Marques and colleagues, no licence stated, read for local analysis. Baseline minutes from
[S148M](../../SOURCES.md#s148m-norwegian-minute-records), Isojunno and the 3S teams, CC BY 4.0, and [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags), Wensveen and colleagues. No source rows included.
Dive rules and code imported from @gulldan's T-1229, clocks from @lazarevtill's [#429](https://github.com/DenisSergeevitch/whales2human/pull/429) and @weals-theater's
[#996](../failed/gulf-tag-depth-clock.md), distances from @antonakulov's [T-401](../failed/norway-pair-separation.md).
