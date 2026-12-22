# T-1331 · How many recording days would a listener test need?

**Two or three days are not enough, and short days are expensive.** Suppose one call in five made the listener clearly change how much it moves. A simple test would need about **6 or 7 independent days** if every day held many calls, and about **26** if each day held only ten. With three days it would notice the reaction 41% of the time at best.

This is a design calculation for [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062). It does not show that whales react, or that they do not. No real response was scored.

[Plan](plan.md), frozen in [`0218bab`](https://github.com/boris-timofeenko/whales2human/commit/0218bab4d16936e33b0dd0d2178c4cd6c3c6e6bc) before any power was computed, with one [amendment](plan.md#checks) made before the first result · [Output](results/)

## What to ask a partner for

Days needed for an 80% chance to notice the reaction in **effort**, the change in how fast the body rotates over 10 s. "Calls" are codas of other whales heard on the tag.

| Calls used per day | 1 call in 10 | 1 call in 5 | 1 call in 3 |
| --- | ---: | ---: | ---: |
| First 10 | 116 | 27 | 11 |
| First 20 | 53 | 14 | 6 |
| First 40 | 28 | 9 | 5 |
| First 80 | 20 | 7 | 4 |
| All (median 88) | 15 | 6 | 4 |

The curve flattens between 40 and 80 calls. **A useful target is at least 40 calls of other whales per day on at least 9 independent days.** That covers a reaction to one call in five. If only half of the days show the reaction, at twice the rate, 14 days are needed even with every call used.

The rows by number of calls were added after the first result. The first row differs slightly from the planned run (99, 26 and 11) because the random draws differ.

## Which reaction to measure

| Reaction | False alarms at 14 days | Days at 1 in 10 | Days at 1 in 5 | Second program | Usable? |
| --- | ---: | ---: | ---: | ---: | --- |
| Effort | 3.7% | 15 | 6 | 13 and 7 | Yes |
| Turn | 4.9% | 28 | 9 | 33 and 9 | Yes |
| Dive speed | 5.4% | 78 | 15 | over 160 and 57 | No, the programs disagree |
| Voice | 8.5% | 7 | 4 | 7 and 6 | No, too many false alarms |

Voice, meaning the wearer starts a coda within 10 s, looks cheapest. It failed the guard we set in advance, and the second program gave 14% false alarms. A test of replies on shifted or matched moments can therefore raise false alarms by itself. We did not find the cause. Calls come in bunches, which is one candidate.

## Result against the plan

| Prediction | Observed | |
| --- | --- | --- |
| P1. One call in 10 is out of reach with today's 14 dates | Effort has 78.7% power at 14 dates. It needs 15 days in one program and 13 in the other | Undecided. The answer sits on the threshold |
| P2. One call in 3 is within reach | Effort and Turn need 4 and 5 days | Held |
| P3. Movement needs fewer days than Voice | Voice is uncalibrated. Its raw figure is lower, against the prediction | Cannot be judged |
| P4. Using all calls instead of the first 10 saves less than half of the days | 26 falls to 6, a saving of 77% | **Failed** |

P4 is the useful surprise. We expected independent days to matter and the length of a day to matter little. Below about 40 calls a day, more calls help a great deal.

The two programs share no code. They agree within the planned margin for Effort at every rate and for Turn at one call in ten or more. They disagree for Dive speed except at one call in three, and for Turn at one in twenty. Without 2 March 2015, the date with the most calls, Effort needs 17 and 6 days in place of 15 and 6.

## Limits

- **These are lower bounds.** The planted reaction has a known direction and moment and reaches the top tenth of the animal's own movement. A weaker, later or varied reaction needs more days.
- **A day is not a new group.** The 14 dates come from a few Dominica social units and some whales recur. Days with different whales are worth more.
- The noise comes from calls moved by 30 to 600 s. If a real reaction exists, a little of it remains in that noise.
- "Clear" is relative to each tag. Partial annotation affects how many calls are found and makes Voice hard to interpret.
- The result does not transfer to males in Norway or the Azores, whose movement differs.
- All dates are spent. Nothing here is a test of a biological claim.

**Next decisive step.** Before accepting a recording, count the calls of other whales with continuous movement 5 minutes either side. Freeze one Effort test and reserve 9 or more days that pass.

## Repeat it

Python 3.11 or newer with NumPy, SciPy and pandas. Tested on 3.14.11, 2.5.5, 1.18.1 and 3.1.2. Place the [S19A](../../SOURCES.md#s19a-retagged-deployment) table and the 23 [S06](../../SOURCES.md#s06-depth-and-posture) tag files in a folder `D` outside the checkout. The [Chorus before a dive](../README.md#chorus-before-a-dive) section has the download commands.

```sh
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06"
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06" --cues
python3 -I experiments/listener-days/power.py "$D/retagged/codas.csv" "$D/S06" --drop 2015-03-02
python3 -I experiments/listener-days/check.py "$D/retagged/codas.csv" "$D/S06"
```

Expect 14 dates, false alarms of 0.085, 0.0535, 0.0492 and 0.0372, and an Effort `N80` of 48, 15, 6 and 4. The last command prints 51, 13, 7 and 6. Each takes under half a minute. Compare with [the saved output](results/).
