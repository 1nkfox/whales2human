# T-2751 · Bryde's whales almost never call in the half minute after a neighbour's call reaches them

**The planned test said yes.** From 10 to 30 s after another whale's call arrives from 10 to 45 km, a Bryde's whale called **4 times where 61 calls were due**: 0.07 times the usual (95% range 0.02 to 0.13). In 999 made-up sets with the link cut, none was as low.

**While the sound is still on its way, whales call as usual.** In the seconds when neither whale could have heard the other, there were 95 calls where 68 were due (1.40 times, 0.98 to 1.81). So the two whales do not simply avoid calling at the same moment. The quiet begins about when the sound arrives. Why such calls are somewhat more frequent than usual we do not know.

**The likely reading is that they hear each other and wait. It is not proven.** After the score we found a fault that our planned test cannot tell from waiting: recorders that go deaf for a minute or more after each call. Later checks speak against it, but a mixture of waiting and lost calls stays possible. Someone has to look at the sound itself.

This is about Bryde's whales, not sperm whales. Nobody here has listened to the sounds.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2751](https://github.com/DenisSergeevitch/whales2human/pull/2751) · 24 December 2026 · [plan, public before the score](../../experiments/bryde-wait/plan.md) (`094fb7b40`) · [output](../../experiments/bryde-wait/output.txt) · [checks after the score](../../experiments/bryde-wait/after.txt) · [replay](#replay)

## Why this test

[T-2687](https://github.com/DenisSergeevitch/whales2human/pull/2687) looked at minke whales off Kauai. After its score it saw that slow callers make about two thirds of their usual calls from 10 to 30 s after a neighbour's call arrives. A pattern found that way needs fresh data. We found no other open table of placed minke calls, so we tried the idea on another species: same window, same distances, rule fixed in advance.

Bryde's whales cross the same field of Navy recorders on the sea floor. Each makes a short low call about every 5 minutes. [Helble et al. (2024)](https://doi.org/10.3389/fmars.2024.1305505) placed the calls and joined them into tracks, each meant to be one whale. So caller, listener and distance are known.

**What was known.** [Helble et al. (2016)](https://doi.org/10.1121/1.4967754) described 17 of these tracks. Whales calling at the same time kept almost the same gap between calls for hours. The authors saw no exact pattern of call and answer: a whale "does not necessarily respond with a call as soon as a call is heard". They suggested that calls keep travelling whales together. New here is the count against the moment the sound arrives.

## The planned test

"Due" is the listener's own pace 2 to 5 minutes before and after. Ranges come from drawing whole days or whole pairs again, whichever is wider.

| | Calls seen | Calls due | Ratio | 95% range |
| --- | ---: | ---: | ---: | --- |
| **10 to 30 s after arrival, 10 to 45 km** | **4** | **61.4** | **0.07** | 0.02 to 0.13 |
| Without the pair that carries most | | | 0.07 | |
| First 10 s after arrival | 8 | 30.7 | 0.26 | 0.10 to 0.46 |
| Neither whale can have heard the other | 95 | 68.0 | 1.40 | 0.98 to 1.81 |

1,220 calls heard, 39 pairs of tracks, 22 days. Every part of the rule for "wait" was met. All 38 pairs with calls due have fewer than due, and so do all 18 separate groups of whales. The four calls inside the quiet time fell on four days, at 16 to 17 km (three) and 44 km (one).

**Planned rows that do not decide**

| | Seen / due | Ratio |
| --- | ---: | ---: |
| 3 to 5 km | 0 / 9.3 | 0.00 |
| 5 to 10 km | 3 / 21.6 | 0.14 |
| 10 to 15 km | 0 / 29.0 | 0.00 |
| 15 to 20 km | 3 / 20.9 | 0.14 |
| 20 to 45 km | 1 / 11.6 | 0.09 |
| 5 to 45 km | 7 / 83.0 | 0.08 |
| "Usual" from all 5 minutes either side | 4 / 52.4 | 0.08 |
| Without 2014, the year already described in print | 3 / 36.8 | 0.08 |
| Up to July 2017 | 4 / 51.2 | 0.08 |
| From August 2017, with fewer recorders | 0 / 10.3 | 0.00 |

With other speeds of sound the ratio is 0.16 at 0.75 km/s, 0.10 at 1, 0.08 at 1.25, 0.07 at the true 1.5, 0.05 at 2, 0.08 at 3, and 0.31 with no travel time. The gap test for calls due 10 to 30 s after an arrival: 30% are a little longer than usual against 22% elsewhere, 10% are doubled against 11%. All steps are in the [output](../../experiments/bryde-wait/output.txt).

## The shape of the quiet time (after the score)

Every two calls of two whales 3 to 45 km apart, counted once. Zero is the moment the first call reaches the other whale.

| Seconds from arrival | −10 to 0 | 0 to 5 | 5 to 10 | 10 to 20 | 20 to 30 | 30 to 45 | 45 to 60 | 60 to 75 | 75 to 90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Seen | 39 | 23 | 2 | 4 | 5 | 13 | 25 | 27 | 40 |
| Due | 31.8 | 21.6 | 21.9 | 42.7 | 43.0 | 65.0 | 64.3 | 63.9 | 65.9 |
| Times the usual | 1.23 | 1.07 | **0.09** | **0.09** | **0.12** | **0.20** | 0.39 | 0.42 | 0.61 |

Calls stop about 5 s after arrival and come back slowly over a minute or more. From 90 to 150 s after arrival they are more frequent than usual (1.55 times).

**Does the edge follow the distance?** At the planned 10 to 45 km, the edge fits best at 1.50 km/s, the true speed of sound. But the data are few: 1.05 to 2.40 km/s when whole pairs are drawn again, and an edge at a fixed 12 s fits better in 8% of draws. With nearer pairs added, the fixed 12 s fits *better* than the travel time. That turns round again when one odd pair of tracks is left out (see below). So the link with travel time is likely, and not settled.

## Attempts to break it

| Other explanation | Check | Result |
| --- | --- | --- |
| Shared busy times, weather, hour | They have no edge at the arrival | Do not fit |
| Two whales take steady turns, by a shared clock | Turn-taking would also empty the seconds before the sound arrives | Calls there are as frequent as usual |
| The finder's background is raised for some 10 s by a loud call | The loss must be greatest at once | 0 to 5 s after arrival is as usual |
| Calls that overlap at the recorders are lost | Loss must be greatest when calls are closest in time | Those are all there |
| A few whales carry it | Groups, years, pairs | Same in all |
| One call placed twice | Would give two tracks a few seconds apart all the time | One such pair of tracks, 9 calls 4 to 8 s apart at about 6 km. It is outside the planned distances |
| **Recorders deaf for 60 to 90 s after another whale's call** | Planted with the real geometry | **Gives the same main result.** See below |

### The fault our plan missed

If each recorder caught nothing for 90 s after a call, recorders near each whale would still catch that whale's own call first when both call almost together. So calls would vanish after the arrival and not before, just as here. **On 50 made-up sets with this fault the frozen rule says "wait" in all 50.** The planned test alone can not exclude it. Our trials before the score had only a milder fault with a memory of 11 s, the one the authors describe.

What speaks against it, all chosen after the score:

1. **Calls right after arrival are there.** Eight calls fell in the first 10 s at 10 to 45 km. Deaf recorders leave none.
2. **The recorders do catch calls close together.** Six lone tracks hold 84 gaps of 30 to 90 s between a whale's own calls.
3. **Lost calls leave doubled gaps.** We put whales that called alone together in made-up pairs and then took calls away, or put them off. The table shows gaps in which the listener was due within 90 s after an arrival, against its usual gap.

| | Up to 1.05 usual gaps | 1.05 to 1.6 | 1.6 or more | Middle |
| --- | ---: | ---: | ---: | ---: |
| **Real neighbours** | .10 | **.51** | **.39** | 1.38 |
| Lone whales put together, no link | .41 | .41 | .18 | 1.10 |
| Same, calls due in the quiet time come 10 to 60 s later | .21 | .59 | .20 | 1.20 |
| Same, recorders deaf 60 s | .09 | .38 | .53 | 1.66 |
| Same, recorders deaf 90 s | .01 | .32 | .67 | 1.88 |
| Same, shared rhythm, deaf 90 s | .02 | .44 | .54 | 1.69 |

No set of 200 with 60 or 90 s of deafness had as few long gaps as the real ones. **But our simple waiting does not fit either:** the real whales have twice as many long gaps. They may wait longer, or skip a call, or some calls may be lost as well.

One check failed to help. We expected that only late calls could pile up after the quiet time. Planted deaf recorders gave a pile too (1.28 times, 1.74 with a shared rhythm).

The authors checked their tracks by eye and report under 1% of calls missed. Up to 14% were heard but could not be placed, and those are not in the table.

## What this means for T-2687

The idea passed a test in a second species, with a rule written first. The effect is far stronger here: 0.07, against 0.54 expected from minke whales at the same distances. But both tables come from **the same recorders, the same team and the same line of processing**. A shared fault could make both. This is no repeat with minke whales, and their pattern stays exploratory.

## What follows for sperm whales

- **Can follow:** an answer can be a silence. A test that only counts replies would have missed this.
- **Can follow:** the seconds *before* the sound arrives are the best comparison. Both whales are the same, the hour is the same, only the hearing is missing. To try this, a table of codas would need the caller, the places of both whales, clocks that agree within a fraction of the travel time, and whales far enough apart. Over 1 km sound needs only 0.7 s, so for codas within a group this is hard.
- **Does not follow:** that sperm whales wait, listen or answer.
- **Does not follow:** that the call means something. Waiting may serve only to hear or to be heard.

## What would settle it

The sound of a few of these hours. In 246 gaps the listener was due soon after an arrival. If it called there and the call was not placed, it is on the recordings. The reading "they wait" fails if calls are found in most of the quiet times. Another place with another finder would do as well. The team at the Naval Information Warfare Center Pacific holds the sound.

## Limits

- Small: 61 calls due, 39 pairs, 18 groups of whales, eight of them with under 2 calls due.
- The claim covers whales that call while another calls: 1,158 of 5,974 calls reach such a listener at 10 to 45 km. Silent whales are not in the table.
- A track is not a named whale. The same animals may return.
- No whale was seen while calling. The species rests on the sound.
- The open copy has no track number. We cut it where time runs back or a gap exceeds 40 minutes: 145 tracks instead of 150.
- In a pair each whale is listener and neighbour in turn, so the directions are not separate.

## Checks

A second program with the standard library only gives the same counts: 4 of 61.4, 8 in the first 10 s, 95 of 68.0 ([output](../../experiments/bryde-wait/check.txt)). The same agent wrote it. No person and no second agent has checked the result yet.

Before the score, on 200 made-up sets a row: "wait" in 2.5% with no link and in at most 0.5% with the seven faults we had thought of. A wait of ratio 0.59 was found in 80%, 0.64 in 64%, 0.71 in 46% ([output](../../experiments/bryde-wait/made-up.txt)).

## Replay

Python 3.11 or newer. All but `check.py` need numpy. `CALLS` is a file outside the repository, SHA-256 in [inputs.sha256](../../experiments/bryde-wait/inputs.sha256).

```sh
cd experiments/bryde-wait
python3 -I bryde.py fetch CALLS                  # a minute
python3 -I bryde.py counts CALLS                 # counts.txt
python3 -I bryde.py made-up CALLS 200 20261225   # made-up.txt (rows in another order), about an hour
python3 -I bryde.py score CALLS                  # output.txt
python3 -I check.py CALLS all                    # check.txt
python3 -I after.py CALLS                        # after.txt, about 5 minutes
```

Data: Guazzo, R. (2024), *Bryde's whale localized acoustic detections off Kauai 2013-2022*, version 1.0.0, Naval Information Warfare Center Pacific, [OBIS-SEAMAP dataset 2284](https://seamap.env.duke.edu/dataset/2284), CC BY-NC 4.0, read through [OBIS](https://obis.org/dataset/b267a13a-f251-4bc8-90cc-5ddbdca96ba8). The table is not copied here.
