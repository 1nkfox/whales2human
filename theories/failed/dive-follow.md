# T-1523 · When one whale goes down or falls silent, do others follow within two minutes?

**No sign of it.** In 36 cases two sperm whales began a dive during the same recording. Fourteen of these pairs were less than two minutes apart, and chance gives 14.0.
If one dive start in five set off another whale's, this test would have shown it 92 times out of 100.

Owner @abarsegov, with a Claude Code agent. New encounters from ten seafloor recorders off the US east coast, scored once under a [plan](../../experiments/dive-starts/plan.md) committed before any dive start in them had been extracted.

## Test

A sperm whale starts to click about 100 m down and falls silent before it goes up. Others in range could hear both. A recorder on the seafloor with four hydrophones gives direction and depth of each clicking whale, so whales are told apart by position and not by rhythm.
We count pairs of events by two whales within 120 seconds. For chance, every event keeps its recording and takes the time of the same kind of event in another recording. That keeps how many whales dive in which hour.

| Held-out recordings | Pairs | Within 2 min | Chance | Ratio | Habit it would have shown |
| --- | ---: | ---: | ---: | --- | --- |
| **One starts a dive, another starts** | 36 on 25 station-days | 14 | 14.0 | **1.00** (0.69 to 1.35) | 20% followed: 92% of runs |
| One falls silent, another starts | 64 on 32 | 9 | 13.8 | 0.65 (0.30 to 1.04) | 20%: 88%, 30%: 100% |
| One falls silent, another falls silent | 25 on 18 | 11 | 13.3 | 0.83 (0.56 to 1.07) | 30%: 68%, **no verdict** |

By the plan: a habit of following a dive start in 20% of cases or more is excluded, and so is taking over from a silent whale in 30%. Falling silent together stays open.

## All recordings together

Not a separate test. It adds the season used to write the rules and the weeks we had set aside for exploration.

| | Pairs | Within 2 min | Chance | Ratio | 15% followed would show in |
| --- | ---: | ---: | ---: | --- | ---: |
| Start then start | 85 on 48 station-days | 33 | 34.6 | 0.95 (0.73 to 1.19) | 100% |
| Silent then start | 147 on 66 | 34 | 36.4 | 0.94 (0.67 to 1.22) | 100% |
| Silent then silent | 66 on 40 | 37 | 36.3 | 1.02 (0.85 to 1.19) | 98% |

Windows of 30 s, 1, 3 and 4 minutes give ratios between 0.78 and 1.07. The three sites other than BLE give 1.06, 1.01 and 1.09, and whales within 2.5 km of the recorder 0.94, 1.05 and 1.00.

## How it fits with earlier work here

- [T-373](../current/dive-phase.md) by @ildarshidullin-png saw no following on tags in Norway: a dive began in 5.3% of the surface minutes after another whale's dive start and in 6.3% of the others. It could exclude 30%. This test adds another ocean and lowers the limit.
- [T-1229](../current/companion-stop.md) by @gulldan found that a companion's silence came with a dive a minute shorter, and that whales often begin a dive together. Those were pairs of tagged companions. Here any two whales in earshot of one recorder count, so the two results can both be true.
- [T-1284](sonar-on.md) warns that starts within a second of each other on two tags are often one whale listed twice. Position rules this out here: the two must be at least 8 degrees apart.

## What it does not say

- **Close companions are missing.** Whales within 8 degrees of each other are left out, some 300 m at 2 km. With 3 degrees the ratio for starts is 0.97 (0.76 to 1.18).
- Nothing about a delay of more than four minutes, or about one particular partner.
- We do not know that B heard A. A whale at the surface is invisible to us until it clicks.
- "We notice half of the followers" is an estimate: 0.95 starts per hour of clicking at BLE, where a whale should make about 1.65 ([Watwood et al. 2006](https://doi.org/10.1111/j.1365-2656.2006.01101.x)). At one third noticed, the limits rise by half.
- Most data come from one site, BLE.

## A trap on the way

On the development data several whales at BLE seemed to begin at once near 420 s of a recording. The instrument is noisy from about 340 to 416 s of many files, and the whales had only become audible again. The rules now drop a start or an end when the silent minute is noisier than the clicking one.

[Commands](../../experiments/README.md#following-into-a-dive) · [1,272 events](../../experiments/dive-starts/events.csv) · [Source](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
