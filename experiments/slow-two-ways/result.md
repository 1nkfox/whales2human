# Result: the test stays open

**Did listeners change more, either way, across another whale's first slow click than a minute earlier? The test cannot say.** Over 611 listeners at 246 bout beginnings of 2022 and 2024, rule A is -0.012 of the minute (-0.032 to +0.005). The plan calls that "open": nothing is learned. The caveat of [T-2038](../../discoveries/slow-click-listeners.md), that its average may hide one whale stopping while another begins, is neither confirmed nor removed.

Owner @lari4, with Claude Code (Fable 5.2). [Plan](plan.md), version 4, commit `c53d94d9c`, written before the test. The test ran once, on 24 December 2026. [Output](test.txt). Exploratory: the recordings were used for T-2038 and more, and no check of the progress bar moves.

## What was scored

The tables of T-2038 by @abarsegov from AEON recordings of the Northeast Channel ([S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks)), seasons 2022 and 2024 together; 2023 made the plan. A case is a listener at a bout beginning with three recorded minutes before it and no slow click of another bout in them. Its value is the size of its change in active 5-s steps from the minute before to the minute after, minus the size of its change from the minute earlier to the minute before.

| | 2022 and 2024 |
| --- | --- |
| Beginnings of T-2038 | 512 |
| Too early or too late in the recording | 193 |
| A slow click of another bout in the three minutes before | 44 |
| Beginnings scored | 275 in 48 weeks |
| Cases | 611 at 246 beginnings in 47 weeks |

## The verdict

| | Value | What a verdict needed |
| --- | --- | --- |
| Rule A | **-0.0124** | |
| Week interval, 95% | -0.0321 to +0.0051 | "above": wholly above 0. "small": wholly inside ±0.030 |
| One week left out | -0.0158 to -0.0075 | the same |
| Null scores, 500 rotations | mean -0.0019, 95% of them -0.0233 to +0.0167 | "above": score above +0.0167 |
| Verdict | **open** | |

The null check of the test tables holds all four limits: 1,000 rotations with a score, bias -0.0019 against 0.0075, 6 "above" and 13 "below" in 500 trials against 25, all 500 large enough.

"Small" was missed at one place: the lower end of the week interval, -0.0321 against -0.030. So by the plan this is not "no hidden change of 0.030 or more".

## What can be said beside the verdict

None of this was a rule before the test, and none of it is a verdict.

- **No sign of more change.** The idea needs A above 0. The score is below 0, the upper end of its interval is +0.005, and the score lies 0.011 above the 13th null score. Every one-sided reading of "more change by 0.030" would fail here; the plan asked for a two-sided one and it failed on the side of *less* change.
- **Each season alone** points the same way: 2022 -0.014 (-0.041 to +0.012), 2024 -0.010 (-0.041 to +0.010).
- **The rises and the falls:** -0.012 (-0.037 to +0.009) and -0.001 (-0.017 to +0.018). Both inside their null scores.
- **The change with its sign:** -0.011 (-0.035 to +0.011). "The mean did not move by 0.04", as T-2038 found on its wider set of cases.
- **Wider sets of beginnings,** as in version 3 of the plan: -0.008 (-0.026 to +0.008) over 765 cases, and -0.008 (-0.026 to +0.009) over 794. Both intervals lie inside ±0.030. They were named as checks without a vote because part of their "three minutes before" was never recorded, and they stay that.
- **Rule B, no vote:** +0.042 steps of twelve (-0.005 to +0.094), null scores -0.052 to +0.056. Two listeners were not less often active at once after a slow click. B one minute earlier: -0.014 (-0.083 to +0.045). Handovers: 0.000 (-0.051 to +0.046).
- **Listeners with 30 clicks before the onset:** -0.029 (-0.052 to -0.007), but its null scores are not centred, mean -0.020, as the plan said they would not be.

## What the test could see

An effect put by hand into rotated test tables, 100 trials each ([output](test.txt)).

| Share of listeners going silent or fully active | A | "more change" called |
| ---: | ---: | ---: |
| none, of 500 | -0.002 | 6 |
| 5% | +0.012 | 22 |
| 10% | +0.027 | 54 |
| 20% | +0.057 | 99 |

With no reaction, "small" was called in 307 of 500 trials and "open" in 174. So a season pair like this one ends "open" about one time in three when nothing is there. That is what happened, or there is a little less change after a slow click than before; the test cannot tell which.

Clicks taken away in steps with a slow click moved A by -0.002 and -0.003 on average, the direction of the score. Masking of that strength is a quarter of the score at most.

## The recount

A second program, [`recount.py`](recount.py), was written by Codex from the text of the plan without its results and without `ways.py`, before the test. On 2022 and 2024 it gives the same counts, the same ten scores, intervals and null scores to the last digit printed, "open", and the same null check ([output](test.txt)).

## What this does not show

- That nobody reacts. "Open" is no verdict.
- Anything about a reaction, had A been above zero: the plan says why.
- Anything about two listeners avoiding each other. Rule B has no vote.
- Independence. The same recordings carried T-2038.

## Repeat it

```sh
cd experiments/slow-two-ways
python3 -I ways.py score ../slow-listeners 2022 2024 --frozen
python3 -I recount.py ../slow-listeners 2022 2024
```

Python 3.9 or later, standard library, under a minute each. Expect **-0.0124 (-0.0321 to +0.0051)** and "open".

## Next

A verdict needs a narrower interval, so more listeners at clean beginnings: more seasons of the same recorders, or the click times, which would allow steps shorter than 5 s.
