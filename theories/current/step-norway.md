# T-2002 · Male sperm whales off Norway also turn more slowly when their clicks are further apart

**The prediction held in another sea and on the other sex.** Off Dominica a searching sperm whale turns its nose more slowly when it clicks less often ([T-1894](scan-step.md)). That rested on females and young of one island. We foretold the same for males off Norway from a table of click trains that had never been used for it. With gaps 10% longer they turn 6% less: slope **−0.59** (95% from −0.98 to −0.28), on 9 of 10 tags, one-sided p = .0005. Here chases are marked, and with them taken out the tie stays. **Not all is well with it:** a second program with pairs of trains leans the same way and does not pass (52.9%, p = .22), two tags of 2016 show nothing, and far from any chase the tie is weaker.

2026-12-23 · planned prediction held, first test outside Dominica · @boris-timofeenko · [#2002](https://github.com/DenisSergeevitch/whales2human/pull/2002) · [Plan and power](../../experiments/step-norway/plan.md) in [ee9159d](https://github.com/boris-timofeenko/whales2human/commit/ee9159de823a394f75b8c3659f649e88a28756a8), before any turning of these whales was set against their clicks · [Output](../../experiments/step-norway/results/)

## The test

Isojunno and colleagues give for each train of usual clicks the median gap and the heading of the whale at its start. The turn from the start of one train to the start of the next takes some 50 s, with the train and a pause in it and no chase. Only rows from before any sonar are used: 2,092 trains, 10 tags, 8 dates.

This is coarser than off Dominica, where the nose was followed second by second. So we tried the coarse way there first. Between moments 20, 40 and 60 s apart it gave −0.70, −0.72 and −1.16. The plan asked for a slope between −0.4 and −1.6 to say that the tie is of the same size.

| Slope of the turning on the gap, within dives | Value | 95% over dates | Below zero | One-sided p |
| --- | ---: | ---: | ---: | ---: |
| **The vote,** chases next to the train taken out | **−0.59** | −0.98 to −0.28 | 9 of 10 | **.0005** |
| Beside it, chases left alone | −0.63 | −0.98 to −0.31 | 9 of 10 | .0005 |
| *Off Dominica, the same coarse way, 40 s* | *−0.72* | *−1.08 to −0.38* | *18 of 21* | |

Depth, pitch, time in the record and the time between the two headings are taken out. For chance the turns of each dive were moved round against its clicks. A slope of −0.3 would have been found in 84% of made-up sets, −0.5 in 99%.

**The second program** compares two trains of one dive with like depth, pitch and time. The one with the longer gap goes with the slower turn in 52.9% of 1,338 pairs. Only 5 tags have enough pairs. The direction fits, the test does not pass (p = .22).

## Trying to break it (`attack.py`, after the score)

| | Slope | 95% | Tags |
| --- | ---: | ---: | ---: |
| **Bottom of the dive alone.** On the way down a whale swims straight and clicks slowly | −0.63 | −1.02 to −0.24 | 9 |
| Bottom alone and pitch under 30 degrees | −0.72 | −1.07 to −0.31 | 9 |
| Place in the dive, depth and time taken out as curves | −0.64 | −1.03 to −0.31 | 10 |
| Gaps under 1.2 s | −0.58 | −0.94 to −0.27 | 10 |
| Below 400 m, above 400 m | −0.85, −0.39 | both below zero | 6, 8 |
| **No chase right before or after** | **−0.35** | −0.67 to −0.03 | 8 |
| Tags of 2017 | −0.77 | −1.20 to −0.46 | 8 |
| **Tags of 2016** | **−0.02** | −0.05 to 0.00 | 2 |

- **Prey makes a part of it.** Far from chases the slope is about half as large (one-sided p = .039). So a whale near prey that clicks fast and turns much is one reason for the tie, and there seems to be more.
- **Whales differ,** from 0 to −2. With two tags we cannot say if 2016 was another year or these were other whales.

## What it means

- T-1894 is no matter of one island or of females. It holds in whales that are half as long again, hunt other prey and live in cold water.
- **It does not show an even step here.** The turn is known only over 50 s, and the slope is nearer to a half than to one. Off Dominica the coarse way also gave less than the fine one.
- It does not tell a scan from a gaze. For whales off Dominica see [#1990](https://github.com/DenisSergeevitch/whales2human/pull/1990).

**Next decisive test.** The same whales second by second. The records exist with the 3S team. Frozen: turning of the nose sideways on the gap in windows of 20 s, by the program of T-1894, slope below −0.5 with one-sided p < .025.

## Limits

- 10 whales on 8 dates. Two pairs swam on the same day.
- The table was used here for other questions, and gives trains as its authors cut them.
- `BP` marks the time before the exposures of the experiment. The whales wore a tag and a ship was near.

## Credit

Click trains, headings and depths: **Saana Isojunno and colleagues** with the 3S team, [S299R](../../SOURCES.md#s299r-regular-search-trains). Dominica for the trial: [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) and [S06](../../SOURCES.md#s06-depth-and-posture). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
