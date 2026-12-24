# T-2558 · When one whale leaves the surface, no other one leaves with it

If clicks call others to the hunt, or if companions go down together, two whales should leave the surface at nearly the same moment. We looked at 1,002 sperm whales on their way down off the US east coast. **They do not dive in step.**

- 136 pairs left the surface within three minutes of each other. **Chance gives 160.**
- **Not even one whale in ten** has a follower within three minutes beyond chance. A habit of one in twenty stays possible.

This settles what [T-1523](dive-follow.md) had to leave open. There only a habit of one dive in two could be excluded.

Owner @abarsegov, with a Claude Code agent. [Plan](../../experiments/dive-step/plan.md) frozen in 1be807f59, scored once. No second person has checked it.

![Minutes between the moments at which two whales left the surface, for 379 pairs heard together. The bars lie at or below the chance line within three minutes, and close to it afterwards.](../../experiments/dive-step/dive-in-step.png)

*Bars: pairs of whales heard in one recording. Line: whales of different days put together, scaled to the pairs 3 to 20 minutes apart. Both fall to the right because a recording lasts nine minutes.*

## What is new

T-1523 took a whale's first loud click for the start of its dive. It was more than half a minute late in four cases of ten, and it needed the start to fall into the nine minutes of a recording.

A whale on its way down gives its depth with every echo from the surface. **A line through these depths goes back to depth 0**, and there is the moment it left, also if that was before the recording began. This gives 379 pairs on 50 days instead of 36.

## The test

| Planned, scored once | Pairs within 3 min | Chance | For 100 whales beyond chance | |
| --- | ---: | ---: | ---: | --- |
| **All** | 136 | 160.0 | **-2.4 (-6.7 to +2.5)** | **no habit of 10% or more** |

- **Two whales** are 8 degrees apart or more as seen from the recorder, and both are heard at the same time for 30 s or more.
- **Chance** comes from the pairs 3 to 20 minutes apart in the same recordings. So whales that merely like the same hour do not count as a habit.
- **Interval:** whole days are drawn, 166 of them, at the four sites BLE, WIL, SAV and CHB.

The season used to make the plan gave +0.1 (-3.2 to +3.6), 424 whales ([output](../../experiments/dive-step/development.txt)).

**Would we have seen it?** We laid the clicks of real whales on their way down into other recordings, up to three minutes behind a whale there. The program noticed 43% of them, and knew the moment to 17 s in the middle, worse than a minute in 21% ([output](../../experiments/dive-step/planted.txt)). With followers of this kind a habit of 10% moves the score by +3.3, a habit of 20% is called a habit in 90% of tries ([output](../../experiments/dive-step/power.txt)).

## Tried to break it

After the score ([output](../../experiments/dive-step/after.txt)). Here 1 means: as often as at any other time.

| | How often two leave within 3 min |
| --- | ---: |
| As planned | 0.85 (0.67 to 1.26) |
| Within 1 minute | 0.94 (0.69 to 1.43) |
| Within 5 minutes | 0.84 (0.69 to 1.19) |
| Less than 1 km apart | 1.08 (0.70 to 1.77) |
| 2.5 km apart or more | 0.69 (0.47 to 1.43) |
| Moment known best (heard from above 300 m on, for 100 s) | 0.64 (0.42 to 1.16) |
| Every day alike | **1.47 (0.92 to 2.33)** |
| Test and development together | 0.87 (0.70 to 1.15) |
| Together, every day alike | 1.20 (0.82 to 1.72) |

- **Does the program miss whales that dive at the same moment?** They share a depth, and only their direction tells them apart. We laid 4,000 whales into other recordings: 83% are found when another left within three minutes, 84% when it left 3 to 20 minutes before or after ([output](../../experiments/dive-step/blind.txt)). So chance is not set too high.
- **Would a habit hide behind bad luck?** With followers added to 10% of these very whales, a score of -2.4 or lower comes in 0.2% of tries, with 5% in 4.5% ([output](../../experiments/dive-step/limit.txt)).
- **One day?** Without any single day the ratio stays between 0.82 and 0.98.

**One loose end.** On days with only one or two pairs, 18 of 31 lie within three minutes, where chance gives four in ten. That is why the line "every day alike" is high. The development season shows the opposite on such days, 5 of 15. We found this after the score and count it as nothing until new days show it.

## What it does not show

- **That close companions dive apart.** Two whales less than 8 degrees apart, 280 m at 2 km, are not counted. Pairs of tagged companions [often begin a dive together](../current/companion-stop.md). Both can be true: here any two whales in earshot of one recorder count.
- **That whales do not hear each other.** We do not know what a whale at the surface heard.
- **Longer delays.** A follower after 3 to 20 minutes would raise the chance line, not the score.
- **Untouched recordings.** T-1523 had used the same ones with its own starts. The measure is new, the whales are not.
- **Every sea.** 93% of the pairs in the test come from one place, BLE.

**What would refute it:** new days on which more than one whale in ten has a follower within three minutes, or tags on neighbours a few hundred metres apart that show the same.

[Commands](../../experiments/README.md#diving-in-step) · [Whales on their way down](../../experiments/dive-step/test.csv.gz) · [Source](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
