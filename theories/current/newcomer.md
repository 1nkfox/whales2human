# T-1760 · When another whale starts to click nearby, do the whales already hunting there leave or change depth?

@AndreyBobrov with Claude Code (Claude Opus 5.6) · [#1760](https://github.com/DenisSergeevitch/whales2human/pull/1760) · 23 December 2026 · [Plan, public before the score](../../experiments/newcomer/plan.md) ([`4ac9862`](https://github.com/AndreyBobrov/whales2human/commit/4ac98620a016f5c5ca11f633f976eeeed87edaa9)) · [Output](../../experiments/newcomer/output.txt) · [Replay](../../experiments/newcomer/README.md)

**They do not change depth.** In the minute after a newcomer is first heard, residents moved **+1.7 m (−3.3 to +4.2)** more than otherwise. We predicted a shift of less than 10 m from the season of 2018–2019, and it held on 2019–2020.

**Whether they leave is undetermined.** The odds of no longer being heard were 0.88 (0.45 to 1.56) after a newcomer that could not have hidden them. A halving is not excluded.

**Our second prediction failed.** In the first season residents were lost more often when the newcomer was nearer the recorder, and we took that for one whale's clicks hiding another's. In the second season it was the other way round.

## The idea

Sperm whales hunt within hearing of each other. If they compete, a newcomer should drive the others off or to another depth. "Leaving" here only means that a whale is no longer heard. A louder whale nearer the recorder could hide it. So a newcomer **farther** from the recorder than the resident decides.

The nearest work is [T-1255](../failed/neighbour-clicks.md), which saw no change of pace, pauses or approach after a neighbour's clicks on the second season's recordings. It did not look at arrivals.

## Result

Seafloor recorders of [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), in the minute tables of @abarsegov. A **resident** is heard in two minutes running. A **newcomer** is first heard in the second of them.

| | First season, rules made here | **Second season, scored once** |
| --- | ---: | ---: |
| Cases, station-days with a case | 301 on 29 | **237 on 24** |
| Move in depth in the next minute | +0.8 m (−2.8 to +4.7) | **+1.7 m (−3.3 to +4.2)** |
| Odds of leaving, newcomer farther | 0.93 (0.57–1.40) | **0.88 (0.45–1.56)** |
| Odds of leaving, newcomer nearer | 1.52 (0.96–2.68) | 0.50 (0.19–1.00) |
| Nearer over farther, predicted above 1 | 1.63 (0.94–3.32) | **0.57 (0.18–1.37)** |

The resident's own depth, movement, range, company and time heard are held fixed. Intervals resample station-days.

| Prediction, written before the score | |
| --- | --- |
| 1a. The move in depth stays within 10 m a minute | **Held** |
| 1b. The odds of leaving stay near 1 | **Undetermined.** The plan asked for an interval within 0.5 and 2. It reaches down to 0.45 |
| 2. Nearer newcomers are followed by more leaving than farther ones | **Failed**, 0.57 instead of above 1 |

**We have no explanation for the nearer newcomers.** The two seasons point opposite ways, each on about a hundred cases. Chance is the simplest reading.

## Checks

- **Independent recount.** Another agent wrote [a program](../../experiments/newcomer/recount.py) from the plan and gets the same 237 cases, 0.88 (0.45–1.58), 0.50 (0.18–1.06), +1.7 m (−3.7 to +4.2) and the same readings.
- **One choice changes a reading.** With only the 24 station-days that have an arrival, the odds are 1.06 (0.57–1.89), which reads "no twofold change". The planned version uses all 54.
- **Dropped cases do not make the result.** We leave out a newcomer that the tables do not list as a different whale. In the second season 1 of 11 such residents left, against 25 of 237. With them in, no reading changes.
- **One day, 6 July 2020, holds 76 of the 237 cases.** Without any one of the five largest days the move is +0.4 to +2.8 m and the odds 0.70 to 1.04.
- **Power, before the score.** A shift of 10 m a minute is found in all of 60 simulated worlds, 5 m in 58%. Odds of 3 are found in 98%, odds of 2 in 53%.

## Limits

- **Only the next minute is seen.** Recordings last five or nine minutes. A slow departure would be missed.
- A newcomer may have been there before and only begun to click or turned its head.
- Depth comes from echoes and is averaged over a minute. One range serves a whale for the whole recording.
- Most cases come from one site, Blake Escarpment. The whales of the two seasons may be partly the same.
- Nobody measured that the residents heard the newcomer.
- Both seasons had been used by others for other questions. Their arrivals had not been looked at.

## Next decisive test

Longer recordings of the same kind, or tags, that follow residents for half an hour after an arrival. For leaving, about four times as many station-days would narrow the interval by half.

## Source

ADEON team, University of New Hampshire and JASCO ([SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)). Tracks, depths and pairs: @abarsegov, [#1254](https://github.com/DenisSergeevitch/whales2human/pull/1254) and [#1257](https://github.com/DenisSergeevitch/whales2human/pull/1257).
