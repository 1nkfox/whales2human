# T-1331 · How many recording days would a listener test need?

**About ten days, if the calls are chosen well.** Suppose one call in five made the listener briefly move much more. A simple test would need 11 to 18 independent days when it scores every call. It would need 9 to 10 when it scores only calls that follow at least 21 quiet seconds. Three days would show such a reaction about 20% of the time.

This is a design calculation for [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062). It does not show that whales react, or that they do not. No real response was scored.

[Plan](plan.md), frozen in [`0218bab`](https://github.com/boris-timofeenko/whales2human/commit/0218bab4d16936e33b0dd0d2178c4cd6c3c6e6bc) before any power was computed · [Output](results/) · **[Corrected after review](#corrected-after-review).** The first version said 6 or 7 days, which was too few.

## Why bunched calls cost so much

Calls come in bouts, a few seconds apart. We compare 10 s after a call with 10 s before it. If the whale reacts to one call, that reaction also fills the "before" window of the next call and hides part of the effect. A call after a silence has a clean "before".

This holds for a reaction that fades. A lasting change, such as a new course, stays visible, and then it helps to use every call.

## What to ask a partner for

Days needed for an 80% chance to notice the reaction. **Any figure above 14 is an extrapolation** that draws again from the same 14 dates. Ranges cover both programs and several random seeds. Single numbers come from one run of `power.py`.

| Reaction | Calls scored | 1 call in 10 | 1 in 5 | 1 in 3 |
| --- | --- | ---: | ---: | ---: |
| **Effort**, a brief rise in body rotation | All | 32–64 | 11–18 | 7–10 |
| | Only after 21 quiet seconds | 25–40 | **9–10** | 5–7 |
| | First 40 of a date | 84 | 23 | 12 |
| | First 10 of a date | 187 | 53 | 25 |
| **Turn**, a lasting change of course | All | 14–18 | **7** | 5–6 |
| | Only after 21 quiet seconds | 43–68 | 13–17 | 7–8 |
| | First 40 of a date | 42 | 12 | 6 |
| | First 10 of a date | 200 | 41 | 17 |

**A useful target is 10 or more independent days, each with at least 5 calls of other whales that follow 21 quiet seconds, and continuous movement around them.** On our dates that means long recordings. Only 9 of 14 dates reach 5 such calls, and those 9 have a median of 16. If only half of the days show the reaction, at twice the rate, Effort needs 19 days in place of 9.

"Calls" are codas of other whales marked on a tag. They are counted per tag, so a call heard on two tags counts twice.

## Which reaction to measure

| Reaction | False alarms at 14 days, all calls | Second program | Usable? |
| --- | ---: | ---: | --- |
| Effort | 4.1% | 4.8 to 6.3% | Yes |
| Turn | 5.1% | 4.9 to 6.4% | Yes |
| Dive speed | 5.0% | 8.3 to 9.8% | No. The second program raises too many false alarms, and the need is far above 14 days |
| Voice | 9.4% | 9.6 to 19% | No, too many false alarms |

Voice, meaning the wearer starts a coda within 10 s, fails the guard we set in advance. A test of replies on shifted or matched moments can raise false alarms by itself. We did not find the cause.

## Result against the plan

| Prediction | Observed after the correction | |
| --- | --- | --- |
| P1. One call in 10 is out of reach with today's 14 dates | Effort has 32% power at 14 dates and Turn 71%. Some runs of the second program put Turn at 14 days | Held, close to the limit for Turn |
| P2. One call in 3 is within reach | Effort needs 10 days and Turn 5 | Held |
| P3. Movement needs fewer days than Voice | Voice is uncalibrated | Cannot be judged |
| P4. Using all calls instead of the first 10 saves less than half of the days | Turn falls from 41 to 7, Effort from 53 to 18 | **Failed** |

The two programs share no code. At one call in five they agree within the planned 25% for Turn and for quiet calls. For Effort on all calls they give 16 to 18 and 11 to 17 days, so read that cell as a range. At one call in ten they scatter widely. Without 2 March 2015, the date with the most calls, Effort needs 16 days with all calls and 10 with quiet ones.

## Corrected after review

[@DenisSergeevitch](https://github.com/DenisSergeevitch/whales2human/pull/1331) found that both programs added a separate reaction to each call's score. That ignored the overlap of windows, and the agreement of the programs could not reveal it. Reactions are now written into the movement record itself, before any window is computed, and matched moments see them too.

| Effort, 1 call in 5 | First version | Now |
| --- | ---: | ---: |
| All calls | 6 days | 11–18 |
| First 40 | 9 | 23 |
| First 10 | 26 | 53 |

The earlier advice of 9 days with 40 calls has 39% power, not 80%. Scoring only calls after a silence was added after the review and was not in the plan.

## Limits

- **These are still lower bounds.** The planted reaction has a known direction and moment and reaches the top tenth of the animal's own movement. A weaker, later or varied reaction needs more days.
- Effort is planted as a rise that ends after 10 s and Turn as a step that stays. A real reaction may lie between them.
- **A day is not a new group.** The 14 dates come from a few Dominica social units and some whales recur.
- The noise comes from calls moved by 30 to 600 s. If a real reaction exists, a little of it remains in that noise.
- A silence means no marked coda. Annotation is partial, so some quiet seconds were not quiet.
- The result does not transfer to males in Norway or the Azores.
- All dates are spent. Nothing here tests a biological claim.

**Next decisive step.** Before accepting a recording, count the calls of other whales that follow 21 quiet seconds. Freeze one test of Effort on those calls and reserve 10 or more days that qualify.

## Repeat it

Python 3.11 or newer with NumPy, SciPy and pandas. Tested on 3.14.11, 2.5.5, 1.18.1 and 3.1.2. Place the [S19A](../../SOURCES.md#s19a-retagged-deployment) table and the 23 [S06](../../SOURCES.md#s06-depth-and-posture) tag files in a folder `D` outside the checkout. The [Chorus before a dive](../README.md#chorus-before-a-dive) section has the download commands.

```sh
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06"
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06" --lead
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06" --first 40
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06" --drop 2015-03-02
python3 -I experiments/listener-days/check.py "$D/retagged/codas.csv" "$D/S06"
```

Expect Effort `N80` at one call in five of 18, 9, 23 and 16 for the first four commands. Add `--seed N` to `power.py`, or a number after the folder to `check.py`, for the [other runs](results/seeds.txt). Each takes one to two minutes.
