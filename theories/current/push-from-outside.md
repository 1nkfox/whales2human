# T-2507 · Does calling that is started from outside keep itself going?

**Undecided.** People played a sonar ping to groups of dolphins every 25 seconds, and the dolphins whistled more after it. We asked whether such a burst lasts as long as one the dolphins start themselves. Half of the expected rise came (share **0.50**), but the range runs from **−3.34 to 1.94**. It holds both answers: 0, nothing carries on, and 1, all of it does.

**Why it matters for whales.** When one whale calls, others call more in the next seconds. Either calls draw calls, or the whole group is in the same mood. Watching free animals cannot separate the two. Starting the calls from outside can. No open recording does this with sperm whales and calls timed to the second, so we used common dolphins.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2507](https://github.com/DenisSergeevitch/whales2human/pull/2507) · 24 December 2026 · [plan, public before the score](../../experiments/push-from-outside/plan.md) · [output](../../experiments/push-from-outside/output.txt) · [checks made before](../../experiments/push-from-outside/check-output.txt) · [checks chosen after](../../experiments/push-from-outside/after-output.txt)

## The comparison

Data: Casey and colleagues 2024, [doi:10.5061/dryad.d2547d88r](https://doi.org/10.5061/dryad.d2547d88r), CC0. A program counted the whistles that began in each second. Eight groups on eight dates heard 191 usable pings. Eight other groups had the same schedule with no sound.

First we learned from 17,763 seconds without sonar how long a natural burst lasts. After a burst of 1 unit in seconds 3 to 6, a group is still 0.42 units louder in seconds 7 to 14. A unit is the usual spread (standard deviation) of that group's counts per second. Then we made the same forecast for the bursts after a ping.

| | Extra burst, seconds 3–6 | Rise promised for 7–14 | Rise that came | Share (95% range) |
| --- | ---: | ---: | ---: | ---: |
| **All pings, planned** | +0.34 | +0.14 | +0.07 | **0.50 (−3.34 to 1.94)** |
| Same schedule, no sound | +0.04 | +0.02 | +0.12 | no burst |
| Schedule moved 12 s earlier | −0.08 | −0.03 | +0.12 | no burst |
| Schedule moved 12 s later | −0.08 | −0.03 | 0.00 | no burst |

The burst after a ping is real (t 2.92, 2.37 needed) and does not appear when the schedule moves by 12 s. (Of all 25 shifts, the true one is fourth. The three above it start 1 to 3 s earlier, because whistling already rises in seconds 1 and 2.) The rise after it is too small to see: groups **without any sound** rose by +0.12 on the same schedule, simply because their level drifted.

Each group, planned:

| Group | Extra burst | Promised | Came |
| --- | ---: | ---: | ---: |
| 2019_01 | +0.78 | +0.33 | +0.61 |
| 2019_07 | +0.34 | +0.14 | +0.02 |
| 2019_08 | +0.08 | +0.03 | −0.08 |
| 2021_08 | +0.72 | +0.30 | +0.28 |
| 2021_09 | +0.12 | +0.05 | +0.07 |
| 2021_10 | +0.62 | +0.26 | −0.24 |
| 2021_12 | +0.10 | +0.04 | +0.03 |
| 2021_13 | −0.06 | −0.02 | −0.13 |

Leaving out any one group keeps the answer undecided. So do all four other choices of seconds in the plan. Three experiments were left out by the plan for too few whistles: 2019_10, 2021_11 and 2021_05.

## The first ping is the real push

Chosen after the score, so a lead and not a finding.

| | Extra burst | Promised | Came | Share (95% range) |
| --- | ---: | ---: | ---: | ---: |
| First ping, 8 groups | **+2.23** | +0.94 | +0.78 | 0.84 (−0.37 to 1.88) |
| First ping without 2019_01 | | +0.87 | +0.36 | 0.41 (0.09 to 0.79) |
| Pings 2 to 24 | +0.26 | +0.11 | +0.04 | burst too weak to judge |

- The first ping starts a burst almost nine times as large as the average later one.
- After it the groups stay about as loud as after natural bursts of the same size: +0.78 against +0.96 (0.16 to 1.89 in sets of eight). After seconds with no burst the value is −0.02 (−0.28 to 0.34).
- **One group carries much of this.** Without 2019_01 less than half of the promise came. For seconds 10 to 17 that is a third, and the range reaches zero.
- A first ping may also alarm the group. Then the mood itself has changed, and a burst that lasts says nothing about calls drawing calls.

## How fast do they answer?

We hoped for a reaction time to replace the 0.15 s that other tests here borrow from trained dolphins. **These data cannot give it.** They are timed to whole seconds, and the files do not list the moment of each ping.

- **Planned:** over all pings no single second passes the corrected limit (highest t 2.9, 3.75 needed).
- **After the score, first ping only:** in the second from 2 to 3 s after the ping begins, all eight groups are louder than before it, by 4.1 units on average. The rise is there in seven groups from 1 to 2 s, and lasts to about 8 s. The ping needs about 0.7 s to reach the dolphins. Before 3 s, leftovers of the ping may have been counted as whistles. From 4 s on they cannot explain it.

## What this does not show

- **Nothing here says that calls draw calls, or that they do not.**
- The test had moderate power. For a burst of this size it finds the right answer in 39 to 48% of made-up cases, as the plan said.
- A group is one voice. Nobody knows which dolphin answered whom.
- These are dolphins and whistles, not sperm whales and codas.
- A finer comparison that removes slow drift looked useful after the score. On made-up bursts that carry on fully it gave 0.4 instead of 1, so we do not use it.

## What would decide it

**Single sounds, far apart, and more groups.** A train of pings wears off after the first one, and each later cycle adds mostly noise. About 20 groups that each hear one sudden sound, with calls timed to 0.1 s and the time of the sound on the same clock, would serve better than 24 pings to eight groups. For sperm whales, the tag recordings of the Norwegian sonar and killer-whale trials would do if the codas around each start, and the second it began, were published. The open tables we know of give the start by the minute.

## Replay

Download `data.zip` from the [open copy](https://zenodo.org/records/10791008) (SHA-256 `3da91aa602561a4b85ed4de795cbc702af929f24c61309c5e792332e32f75abc`) and unpack it into CSV_DIR. Needs numpy.

```sh
python3 -I experiments/push-from-outside/push.py CSV_DIR score
python3 -I experiments/push-from-outside/after.py CSV_DIR
```

A second program, written from the plan in plain Python by the same agent, gave the same slope, promise, rise and share (0.4200, 0.1419, 0.0708, 0.499). Nobody else has checked it.
