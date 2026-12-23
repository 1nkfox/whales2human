# T-2098 · Does a forecast count the event it predicts?

**[A small helper](cutoff_check.py) puts the predicted call into the table at the exact forecast time and shows which inputs moved.** None should. On the real input builder of [T-548](../theories/current/join-cycle.md) it finds the slip that #1961 corrects.

@sergey-nechaev · [#2098](https://github.com/DenisSergeevitch/whales2human/pull/2098) · by Claude Code (Opus 5.6) · asked for in [#2007](https://github.com/DenisSergeevitch/whales2human/issues/2007) by @storozhukkk

A tool. No recording was read and no result was rescored.

## The slip

A model asks: does this whale start a call at time t? One input is how many calls it made in the last minute. If that minute includes t itself, the input already holds the answer.

It is easy to miss. [#1961](https://github.com/DenisSergeevitch/whales2human/pull/1961) and [#1986](https://github.com/DenisSergeevitch/whales2human/pull/1986) correct it in two studies, and in both the independent recount had the same wrong window. Changing only later calls does not show it.

Forecast at 100 s, own calls of the last 60 s:

| Own starts, s | Counted up to and including t | Counted before t |
| --- | ---: | ---: |
| 50, 75 | 2 | 2 |
| 50, 75, 100 | **3** | 2 |
| 50, 75, 100, 101 | **3** | 2 |
| 50, 75, 99 | 3 | 3 |

## What it does

You give it your own function that turns an event table into the inputs of the forecast. It rebuilds them from changed tables:

| Change to the table | What must happen |
| --- | --- |
| Add the predicted event at t | nothing moves |
| Add it one clock tick after t | nothing moves |
| Add other later events | nothing moves |
| Add it one clock tick before t | the history inputs you name do move |
| Add a cue at t that your plan allows | that cue is seen, and the predicted event beside it still moves nothing |

The fourth row catches a test that passes only because the history is never read. Every input that breaks a rule is printed with its value before and after.

```python
from cutoff_check import check, report
print(report(check(build, events, target, query, tick=1, history=("own",), cues={"cue": call_of_the_other})))
```

- `build(events, query)` returns every input as a dict, and the prediction too if you can. Keep the fitted model and the random seed fixed.
- Leave out outcome labels and later follow-up. They are allowed to change.
- `tick` is the smallest step of your clock.

## On real code

[The adapter](../experiments/cutoff_join_cycle.py) runs T-548's own functions on a few made-up calls, once with each window. The weights of its score are made up.

| Window of the voice's own starts | Result |
| --- | --- |
| up to and including t | `own` and the score move when the predicted start is added |
| before t | no problem found |

T-548 allows a call of the tag wearer at t as a cue. It stays visible with both windows.

## Times kept as fractions

Forecast times are often rebuilt: end of the last call plus the silence. With ordinary floating-point numbers the sum can miss the real start by a hair, to either side. In 2,000 made-up cases with times to the millisecond:

| Rule | Predicted event counted |
| --- | ---: |
| `start <= t` | 1,760 |
| `start < t` | 258 |
| `start < t - 0.000001` | 0 |

So one example is not enough, and `<` alone is no cure. Use whole-number ticks, or stop a hair before t. `sweep` runs the check over many cases.

## Check from the repository root

```sh
python3 -I tools/test_cutoff_check.py         # 11 tests, under a second
python3 -I experiments/cutoff_join_cycle.py
```

Standard library only. On `main` without #1961 the last block of the second command still reports the slip. That is expected.

## Limits

- It tests the examples you give it. A slip that needs a rare situation stays hidden unless a case has it.
- It cannot tell whether an allowed cue really came first. That is a question of [source and clock](../.agents/skills/whale-acoustic-validation/SKILL.md).
- An event that carries information about the future in another column, such as a label made afterwards, is outside this test.
- One adapter exists so far. No other study was checked with it.
