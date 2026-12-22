# T-1090 · Do groups of whales kilometres apart answer each other's codas?

@lemonleks with omp (Claude Opus 5.6) · [#1090](https://github.com/DenisSergeevitch/whales2human/pull/1090) · 22 December 2026 · new recording, plan frozen before scoring · Parents: [#548](https://github.com/DenisSergeevitch/whales2human/pull/548), [#1085](https://github.com/DenisSergeevitch/whales2human/pull/1085) · [Plan](../../experiments/far-groups-plan.md) · [Recorded outputs](../../experiments/far-groups-checks.md) · [Replay](../../experiments/README.md#groups-kilometres-apart)

**No answers detected. Three groups off Hawaii were calling at the same time, 7 km or more from each other, and none of them started codas at a steady lag after another's.**

**A control passed on the way.** On tags, whales start more codas within a second of each other. Between these groups, too far apart to react that fast, the effect is gone.

## Why this recording

Codas are thought to carry about 4 km (median; the model's 5% to 95% range is 0.1 to 21 km), so talk between social groups seems unlikely ([Jacobs et al. 2024](https://doi.org/10.1242/jeb.246442)). [Rendell and Whitehead](https://doi.org/10.1242/jeb.247784) disagree. Jacobs et al. ask for recordings of two units "known to be in acoustic contact". This is one.

On 19 July 2017 a NOAA ship towed six hydrophones through the area for hours. Sound reaches the front and the rear hydrophones at slightly different times, which gives each coda's direction. The ship sailed five headings in 80 minutes, but the compass bearings of three groups changed only slowly. So the callers were far away, and the ship's own movement tells how far. ([#241](https://github.com/DenisSergeevitch/whales2human/pull/241), [#311](https://github.com/DenisSergeevitch/whales2human/pull/311) and [#313](https://github.com/DenisSergeevitch/whales2human/pull/313) used six minutes of this recording, for regular click trains.)

| Group | Codas used | Distance from the ship's array | Pulse interval of the clicks |
| --- | ---: | --- | --- |
| A, west-south-west | 350 | 17–21 km (11–33) | 4.0–4.1 ms |
| D, west | 73 | 25–29 km (17–39) | 3.5–3.7 ms |
| C, south-south-west | 84 | about 49 km (at least 24) | 4.3 ms on one leg, else not clear |

Medians between minutes 48 and 100, with 95% limits. Larger errors in the ship's heading and faster whales move the lower limits to 11, 20 and 19 km. Two signs that do not use the bearings agree. Seawater swallows high frequencies, and the clicks from D and C lack more of them than those from A. And the pulse intervals are those of sperm whales. NOAA's own log gives 10.7 and 18.8 km for the same encounters.

## Test 1: answers across the water

An answer has to wait for the sound to arrive, and then it should come at much the same lag each time. We counted each group's starts by lag after every other group's starts, up to 40 s: 240 counts. Chance came from shifting the groups' codas against each other by 20–60 s.

- **The largest count is not unusual enough: p = 0.081.** Group C started 12 codas 8–10 s after group D's, against 3.9 by chance. The frozen limit was 0.05.
- **It is no hidden answer either (post hoc).** On legs 1–4 these counts lie above chance at *every* lag, not at one. The groups seem to call in the same half-minutes a little more than chance. Changing noise behind the ship would do that too, and we did not test which it is. With each pair of groups measured against its own average, the largest count has p = 0.62.
- **The test errs towards finding answers (post hoc).** Shifting loses about 9% of the pairs at the ends of a leg, so 7% of days without answers would pass the 5% limit.
- **What it would have seen.** If 20% of all codas had answered another group at a steady lag, 99% of simulated days would show it. At 10% it would be 60%.

## Test 2: joining within a second

[#548](https://github.com/DenisSergeevitch/whales2human/pull/548) found that whales on tags start 1.9 times as many codas within a second after another whale's. A reaction needs the sound to arrive first. So the same statistic was computed between callers at least 15° apart here, and between the tag wearer and other whales on the Dominica tags.

| Pairs of codas, relative to 3–10 s apart | Whales on tags | Groups kilometres apart |
| --- | ---: | ---: |
| within 0.15 s | 2.80 | 0.71 |
| **0.15–1 s** | **1.42 (1.24–1.64)** | **0.95; 1.01 (0.80–1.28) when corrected** |
| 1–2 s | 0.42 | 0.81 |
| 2–3 s | 0.38 | 1.07 |
| 3–5 s | 1.35 | 1.03 |
| 5–10 s | 0.86 | 0.99 |

The correction allows for close pairs that our detector loses. Known codas hidden in the recording showed how many. The tags' ratio is 1.41 times the groups' (1.07–1.85), so the frozen reading is **"joining needs whales near enough to react"**.

## What this does and does not show

- **Audible is not answered.** Codas reached a hydrophone 11 km away or more. Whether the other whales heard them, nobody knows.
- **Answers at a changing lag stay hidden.** A group that answers after 2 s once and after 10 s the next time would not be found. Group C may also be so far away that its answers would come after more than 40 s.
- **The control removes one rival, not all.** Joining on tags is not activity that whales share over kilometres. Activity shared *within* a group stays possible. The groups here share fewer bouts of calling than whales on tags do (3–10 s against 20–60 s apart: 1.19 against 1.49).
- **One side row stands out.** Between callers 8–15° apart the ratio is 1.51 (1.03–2.20). It is one of several rows, and those closer together do not show it (0.79 and 1.11).
- **One day, three groups, one clan at most each.** Off Hawaii live other clans than off Dominica.

## Checks

- **Independent recount.** A separate agent on another model wrote it from the plan, without reading our scripts. It finds the same 895 codas, the same groups, the same 61 and 529 pairs and the same J. For test 1 it gets p = 0.070 with its own estimate of the current and its own shifts. Both readings are the same.
- **An error it caught.** S19A spells three recording dates in two ways, so our frozen scorer left out 17 "dates" where there are 14. Its intervals for the tags are slightly too narrow (1.26–1.61, quotient 1.08–1.84). This page gives the recount's. The reading does not change.
- **Order of work.** Plan, scripts, tables and gate pushed at 04:24:15 UTC, scored once from 04:24:23. Nothing changed after freezing.
- **What was dropped first.** The first draft of the plan took every direction for one whale within reach of the others. The distances showed that this was wrong, before any timing between callers was computed.

## Next test

**Whales inside group A, one by one.** Its callers are a few degrees and perhaps a kilometre apart, and their pulse intervals differ. Where direction and pulse interval together name the caller, joining can be tested against distance without any tag.
