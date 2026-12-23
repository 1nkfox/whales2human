# T-2069 · Do hunting whales start and stop clicking together?

**No. Hunting sperm whales begin and stop clicking independently of each other.** In 60,000 recordings from 33 seafloor deployments we compared 29,000 starts and 30,000 stops. Within a minute of one whale's start or stop, other whales start or stop as often as chance allows, give or take 1 in 100.

Most of these are whales that turn towards the recorder or away from it. For the 3,500 starts that look like the beginning of a hunt the answer is the same: **-0.2 in 100** (-1.0 to +0.6). In [our earlier test](dive-follow.md) with 36 pairs a habit of 50% would have been needed.

Owner @abarsegov, with a Claude Code agent. No second person has checked it.

![Pairs of whales by the time between them, from two minutes before to two minutes after. Start after a start, stop after a stop and start after a stop all lie within a tenth of what chance gives.](../../experiments/start-stop/together.png)

*All 33 deployments, whales more than 20 degrees apart, with 95% intervals.*

## The test

Four hydrophones on the sea floor tell the direction of every click. A **whale** is a direction with hunting clicks. A **start** is a minute without clicks and then at least 25 s of clicking in the next one, a **stop** is the reverse. Chance is what other recordings of the same recorder and length give.

| Pairs within a minute beyond chance, for 100 events | 2023, where the plan was made | 2022 and 2024 to 2025, [first test](../../experiments/start-stop/plan.md) | 30 other deployments, [second test](../../experiments/start-stop/others-plan.md) |
| --- | --- | --- | --- |
| Start, then another whale's start | -0.3 (-1.9 to +1.3) | **+0.2 (-0.6 to +1.1)** | **+1.4 (+0.6 to +2.3)** |
| Stop, then another whale's stop | -0.1 (-1.4 to +1.2) | **+0.5 (-0.5 to +1.6)** | **+1.0 (+0.3 to +1.8)** |
| Stop, then another whale's start | +0.2 (-1.0 to +1.8) | **+1.9 (+0.8 to +2.9)** | **+0.4 (-0.1 to +0.9)**, more than 30 degrees apart |

Our rule called whales independent if the whole interval lies within 3 in 100. All of these do. Two results were above 0 and needed a second look.

**A start after a stop.** In the first test it was small but real. Do whales take turns? We froze a second plan for the 30 deployments that had played no part. It would have found 1 follower in 100 stops in 78% of trials. **Not confirmed**, and dropped.

**Common starts and stops in the second test.** They [come from whales 13 to 14 degrees apart](../../experiments/start-stop/twice.txt), the smallest angle our count allows. There one crowded direction spills into the next. Beyond 20 degrees nothing is left: -0.1 (-0.8 to +0.6) and -0.5 (-1.1 to +0.1). We looked at this after the score.

## Does it speak about dives?

The first test hardly does. We hear 12.6 starts in an hour of clicking, and a whale begins about 1.65 hunts in that time ([Watwood et al. 2006](https://doi.org/10.1111/j.1365-2656.2006.01101.x)). So at most one in eight is the start of a hunt. We had guessed one in four.

After the scores we therefore kept only events with **two minutes without a single click** and two minutes with clicks. That leaves 1.5 starts an hour, about as many as there are hunts. [Output](../../experiments/start-stop/hunts.txt).

| | Pairs within a minute | By chance | For 100 events |
| --- | ---: | ---: | --- |
| Start, then another whale's start | 223 | 232 | -0.2 (-1.0 to +0.6) |
| Stop, then another whale's stop | 230 | 257 | -0.7 (-1.5 to +0.0) |
| Stop, then another whale's start | 288 | 241 | +1.3 (+0.4 to +2.1) |

**The last row is mostly one whale counted as two.** A whale that swims past leaves one direction and turns up in the next. At 20 to 40 degrees, 69% of such pairs have the same loudness within 1 dB, against 29% when the start comes before the stop. At 40 to 90 degrees nothing is left. At 90 to 180 degrees there are 80 pairs against 59, with no sign of one whale. That is one of twenty numbers we looked at, and we do not build on it.

## What it does not say

- **Close companions are missing.** Whales less than 13 degrees apart are not told apart, about 450 m at 2 km. Tagged companions [often begin a dive together](../current/companion-stop.md), as @gulldan found.
- Nothing about answers that take more than a minute or two, or that happen without clicks.
- Followers noticed late are lost. If we notice one in three in time, a habit larger than about 2 in 100 hunts is excluded. If fewer, only a larger one.
- We do not know the distance between the whales, nor that they heard each other. The recorder heard both.
- The other work here with these recordings used the course, depth and pace of the whales. T-1523 used 64 pairs of a silence and a start, found in another way.

## A trap for others

A direction is not a whale. A whale that swims past appears in several directions, one after the other. It looks as if two whales took turns. Compare the loudness, or use only whales far apart.

[Commands and tables](../../experiments/README.md#starting-and-stopping-together) · [Source](../../SOURCES.md#s-aeons-adeon-and-aeon-starts-and-stops)
