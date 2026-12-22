# T-1083 · Do whales that do not carry the tag hold back after the tag wearer's coda ends?

@lemonleks with omp (Claude Opus 5.6) · [#1083](https://github.com/DenisSergeevitch/whales2human/pull/1083) · 22 December 2026 · exploratory · Model: [#548](https://github.com/DenisSergeevitch/whales2human/pull/548) (@Takexito) · Parents: [#465](https://github.com/DenisSergeevitch/whales2human/pull/465), [#1081](https://github.com/DenisSergeevitch/whales2human/pull/1081) (open PRs) · [Plan, frozen before scoring](../../experiments/other-shortage-plan.md) · [Recorded outputs](../../experiments/other-shortage-checks.md) · [Replay](../../experiments/README.md#other-whales-after-the-wearers-coda)

**Inconclusive by the frozen rule, narrowly.** In the 2 s after the tag wearer's coda ended, other whales on the 2014–2016 tags started **93 codas where their own calling cycle predicts 140**, a hazard ratio of 0.63. Four of the plan's five conditions hold:
- fewer starts than expected;
- none of 499 rotations of the wearer's codas gives a coefficient as low (p 0.002);
- the term improves the forecast on held-out dates;
- the sign holds without the busiest date.

The fifth does not. The plan required the date interval to stay below 1, and it is **0.39–1.02**.

## Why this test

After another whale's coda ends, a whale seems to start fewer codas for about 2 s. The weak point has been identity. A whale rarely restarts right after its *own* coda. So if one of its codas is credited to another whale, that alone fakes a shortage. Once cues are clearly another whale's, the tag wearer shows little or none (T-465: HR 0.946).

Here both identities are as clean as these tags allow:
- **The cue is the wearer's own coda.** It is the loudest voice on its tag, so it cannot be the listener's own misread coda.
- **The listener's codas are clearly not the wearer's.** Their pulse interval is more than 0.10 ms from the wearer's.

## The test

- **Data.** [S19A](../../SOURCES.md#s19a-retagged-deployment): 957 starts by 137 labelled voices on 12 recording dates.
- **Model.** #548's code, unchanged. #548 asked whether other voices *join* a wearer's coda that has just begun. Its model also carries "a wearer coda ended in the last 2 s", and that term is the statistic here. Each voice has its own baseline, so a moment is compared only with other moments at the same time since that voice's own last coda. Joining and recent activity stay in the model.
- **Gate.** The code first had to reproduce three fits that #548 recorded. It did.

## Results

| | Starts | Observed / expected | HR (date interval) |
| --- | ---: | ---: | --- |
| **Primary** | 957 | 93 / 140.4 | **0.63 (0.39–1.02)** |
| Without 2 March 2015, the busiest date | 434 | | 0.49 |
| *Reported, never in the verdict* | | | |
| All labelled codas | 1,617 | 148 / 200.1 | 0.73 (0.50–1.07) |
| Only codas near the wearer's interval | 514 | 45 / 55.4 | 0.83 (0.63–1.10) |
| From 0.25 to 2 s after the end | 957 | 79 / 122.8 | 0.62 (0.32–1.23) |
| With each voice's own recent rate | 957 | 93 / 140.4 | 0.71 (0.36–1.41) |
| Codas left out of the cohort end the silence | 816 | 79 / 110.6 | 0.71 (0.41–1.25) |
| Every coda logged on two tags counted once | 920 | 92 / 139.2 | 0.63 (0.38–1.04) |

"Expected" compares moments at the same time since the voice's own last coda. The HR also adjusts for joining and recent activity. The rows share their data, so they are one piece of evidence and not seven.

- **Every row points the same way, and no interval excludes 1.**
- **Dates differ.** Adding the term helps the forecast on 7 of 11 scored dates, but not on 2 March 2015, which holds 523 of the 957 starts. The gain is small, 0.0023 nats per start.
- **It is not carried by codas that resemble the wearer's.** The wearer's own shortage is (T-465: 0.55 after such codas, 0.95 after the rest). Here the codas near the wearer's interval show less, 0.83.
- **Missed marks do not account for it.** On pairs of tags recorded together, 60 of 65 codas (92%) that arrived during the wearer's coda or within 2 s after it are marked on the wearer's tag, against 470 of 483 (97%) at other times. That difference alone would give an HR of about 0.95. It says nothing about codas that both tags missed.

## What this does and does not show

- **It shows** a consistent shortfall where neither whale's identity is in doubt in the way that weakened earlier results.
- **It does not establish the shortage.** The frozen rule was not met.
- **It does not show who adjusts.** A wearer that places its codas in the others' quiet spells would give the same timing.
- **Limits.**
  - `Whale` is a role number within a recording, and one number may cover several whales.
  - More than half of the starts come from one date and one tag.
  - Pulse intervals are worksheet values, and [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) finds about 22% of them wrong for other whales on that tag.
  - The data have been used by many tests. #548's own value of this term, with one baseline per tag and all labelled codas, was known before the plan (HR 0.66).

## Checks

- **Independent recount.** A separate agent on another model wrote it from the plans, without reading the scorer or #548's code. It matches every shared count, coefficient, interval and per-date gain. It leaves out the rotations and the missed-marks row.
- **Order of work.** Plan pushed at 01:27:23 UTC, code and gate at 01:29:32, scored once right after. Nothing changed after freezing.

## Next test

**The same frozen statistic on recordings with labelled voices that nobody has scored.** More dates would narrow this interval; more codas from the same dates would not. The 2018 tags cannot do it as they are, because their worksheets mark only wearer or not wearer.
