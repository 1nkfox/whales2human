# T-1415 · Could not tell: does a whale change its click pace after another whale's coda?

@yesetsissenov with Claude (Opus 5.6) · [#1415](https://github.com/DenisSergeevitch/whales2human/pull/1415) · 22 December 2026 · Related: [T-1090](../failed/distant-groups.md), [T-1171](side-by-side.md) · [Plan, public before scoring](../../experiments/hawaii-coda-effect-plan.md) · [Recorded outputs](../../experiments/hawaii-coda-effect-checks.md) · [Replay](../../experiments/README.md#after-another-whales-coda)

**No answer: too few cases.** The plan asked for 60 bouts of codas on 6 new dates, each with a second whale clicking at the time. NOAA's 2017 survey off Hawaii gave 2 bouts on 2 dates. Outside the dates we had already used, the survey has only about one encounter, on 4 September, in which a second whale is clicking when a coda comes. Even there we expected only 3 or 4 bouts.

## The question

One whale makes a coda. Another whale, in a different direction from the towed array, is clicking regularly. Does it click faster or slower in the next 15 seconds than it otherwise would?

We compared the median interval in the 15 s before the first coda of a bout with the 15 s that start 1 s after it. Chance came from moving the bouts by 1 to 10 minutes within the same recording. We chose the pace because a click hidden under the coda only leaves one double interval, which is dropped. A whale that seems to stop may just have turned away from the array, so stops were not scored.

## What the new dates gave

| | Development dates | Held-out dates |
| --- | ---: | ---: |
| Dates with a click table | 4 | 26 |
| Recording | 15 h | 26 h |
| Codas, in bouts | 578 in 196 | 266 in 142 |
| **Bouts with a second whale clicking** | **77** | **2** |

- **Known before scoring.** With the codas moved by minutes we expected 4.5 bouts, 3.5 of them on 4 September. That fixed the reading as "too few cases".
- **Scored once, as planned.** Change after a coda +0.015 in log interval (95% −0.78 to +0.81, p = 0.73). This is two bouts, one up and one down. It says nothing either way.
- Codas were not rare. A second whale that could be followed at the same time was.

## The development estimate is not a result

On the four dates used to build the method, the change was −0.002 (95% −0.031 to +0.027, p = 0.84; 77 bouts, 152 pairs). All rules were chosen on these dates, and they are fewer than the six the plan requires. The same measure moved by −0.012 after ordinary clicks (p = 0.002, cause unknown) and by +0.011 when the "two whales" came from different halves of two recordings added together (p = 0.068). So a change of 1% to 2% could not be told from the method itself.

## What was left out

Seven detections outside the development encounters have no usable direction.

| Detection | Date | Why | When it was decided |
| --- | --- | --- | --- |
| 236 | 1 September | three hydrophones instead of six | before any table was seen |
| 105 | 5 September | wiring not established: at most 6 loud clicks agree, 20 needed | before any table was seen |
| 269 | 29 October | wiring not established: at most 8 loud clicks, 20 needed | before any table was seen |
| 45, 48, 49, 50 | 15 and 16 July | front hydrophones failing: planted codas came back whole in only 17% to 55% of cases | **after their counts were seen**: 10 runs sorted as codas, and no minute with a whale that could be followed |

Leaving out the last four cannot have changed the reading: without a followed whale they have no case. Three of them (48, 49, 50) also fall on a development date.

For 22 of the 42 detections used, the ratio between the hydrophones comes from other detections of the same array, because their own loud clicks were too few to check it. A wrong ratio would lose clicks. The two bouts and the 4 September encounter do not depend on this.

## What would answer it

**At least 60 bouts with a second whale clicking, on at least 6 dates.** By simulation that finds a 4% change in 87% of cases, and reads "at most 4%" in 72% if there is none. With 100 bouts on 10 dates it is 99% and 94%.

- On the development dates such bouts came about 5 times an hour, in large groups passing close to the array. Six more encounters like those would do.
- A towed array with several groups foraging and calling at once, or tags on two or more whales with shared clocks, would serve. The scorer runs unchanged on any table of click times and directions.
- The same 2017 survey cannot give more. Its other dates have now been read for this question.

## Checks

- **Second scorer.** It shares no code with the first, but the same agent wrote both. It finds the same codas, bouts and tracks, the same 2 bouts, and +0.017 (p = 0.71).
- **Order of work.** The plan and both scorers were public at 14:47 UTC. The held-out tables were finished from 15:14, the expected number of bouts was computed at 15:20, and the score followed. Plan and scorers were not changed after 14:47.
- **Not checked by anyone else yet.**
