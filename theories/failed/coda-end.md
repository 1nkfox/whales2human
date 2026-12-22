# T-1085 · Does it matter whether the other whale's coda has ended?

@lemonleks with omp (Claude Opus 5.6) · [#1085](https://github.com/DenisSergeevitch/whales2human/pull/1085) · 22 December 2026 · exploratory · Parents, all open PRs: [#548](https://github.com/DenisSergeevitch/whales2human/pull/548), [#465](https://github.com/DenisSergeevitch/whales2human/pull/465), [#738](https://github.com/DenisSergeevitch/whales2human/pull/738), [#929](https://github.com/DenisSergeevitch/whales2human/pull/929), [#1083](https://github.com/DenisSergeevitch/whales2human/pull/1083) · [Plan, frozen before scoring](../../experiments/coda-end-plan.md) · [Recorded outputs](../../experiments/coda-end-checks.md) · [Replay](../../experiments/README.md#has-the-other-coda-ended)

**No difference detected. When the other whale's coda *began* is enough to explain the joining reported after it. For holding back after its end, this test is weak.**

Two effects have been reported on these recordings. Whales start more often within a second after another whale's coda begins, and less often in the 2 s after it ends. If a listener reacts to the coda, it should matter whether that coda is still running. We compared moments at the *same* time since the other coda began. Whales started 568 codas while it was still running, against 571 expected from everything except its end (617 against 612 if a listener needs 0.15 s to notice the end).

If both effects followed the coda's end, none of 400 simulated data sets would have looked this flat. In the simulations all listeners of a cohort keep the same pace.

## Why this comparison

The usual objection is that the caller picks its moment: it starts a coda when the listener is about to call, or has just gone quiet. That story is about when a coda *begins*. How long it then lasts should not matter. A second after a coda begins, about half are over and half are still running, so the two stories can be told apart.

Two other common objections cannot fake a difference here. Starts that annotators miss under a running coda give *fewer* starts while it runs, the opposite of joining. Misread callers leave this comparison unchanged in our simulations (mean z +0.09).

## The test

- **Data.** 2,810 starts on 16 recording dates: tag wearers listening to other whales (2014–2016 and May 2018), and other whales listening to the tag wearer (2014–2016). Silences, cue codas and duplicate rules are the parents', unchanged.
- **Model.** Each start is compared with the same listener's other silences at the same time since its own last coda. The time since the other coda began enters in 13 steps, together with recent calling.
- **Null.** All starts stay where they are. Only the *durations* of the other whales' codas are shuffled, among about ten neighbouring codas at a time.
- **Two edges.** The end edge asks whether the coda is still running. The release edge asks, at longer lags, whether it ended less than 2 s ago. Each is tried with 0, 0.15 and 0.3 s for the listener to notice the end, and the p-value pays for the three tries.

## Results

| | z | p | Hazard ratio at 0, 0.15 and 0.3 s (date interval) |
| --- | ---: | ---: | --- |
| **End edge: still running** | **+0.92** | **0.67** | 0.93 (0.70–1.23), 1.21 (0.77–1.89), 1.11 (0.67–1.85) |
| Release edge: over for less than 2 s | −2.29 | 0.057 | 0.95 (0.44–2.05), 0.81 (0.43–1.53), 1.12 (0.61–2.05) |
| End edge, wearer listens | +1.42 | 0.33 | |
| End edge, others listen | −0.48 | 0.94 | |
| End edge, without 2 March 2015 | −1.19 | 0.47 | |

A positive z at the end edge would mean more starts while the coda runs. Each z is the one furthest from zero over the three delays.

- **The frozen reading is "the coda's start is enough".** It asked for p above 0.05 and hazard ratios whose upper limits stay below 1.9, the joining effect #548 reported. The largest is 1.89, so that condition was met only just. The simulations below are the stronger argument.
- **What the test would have seen** (400 simulated data sets per world, post hoc; the plan has the same worlds with 200):

| If… | A z this small or smaller |
| --- | ---: |
| both effects followed the coda's **start** | 66% |
| both effects followed the coda's **end** | 0 of 400 |
| the same, the end noticed 0.3 s late | 0 of 400 |
| only joining followed the end, with no holding back | 1.8% |
| only holding back followed the end | 26% |

- **The release edge comes close** (p 0.057). At the delay chosen, every part of the data has fewer starts just after the end. It cannot tell holding back from misread callers, though. A whale pauses after its own coda, and when a quarter of the simulated cue codas were the listener's own, the mean z was −2.15, the size seen here. The plan ranked this edge second for that reason.
- **What a listener could hear gives the same answer.** A listener cannot see a coda's last click. It hears silence, and a long gap inside a coda can sound like the end. @abarsegov [counted](https://github.com/DenisSergeevitch/whales2human/pull/1085#issuecomment-7935388481) how often: a rule of 0.3 s without a click relabels 11.6% of the moments between 0.2 and 1.6 s, nearly all of them before the third click (not recomputed by us). So we also asked, post hoc, whether starts depend on the coda not *sounding* over yet, with whole click patterns shuffled among neighbours. They do not: z −0.57 (p 0.56) if 0.3 s of silence means it is over, −0.13 (p 0.89) for 0.45 s, and +0.09 (p 0.94) for 0.3 s once three clicks have been heard, each rule tested alone.

## What this does and does not show

- **It speaks against** a reaction to the coda's end, or to whether it is still running, as the source of joining, alone or together with holding back.
- **"Holding back after the end" should be read as timing, not cause.** Earlier results, ours included, measured from the end. The shortage they found may simply be a fixed time after the start.
- **It does not separate the two remaining explanations.** A listener that answers the coda's *start*, and then waits a fixed time, looks the same here as a caller that picks its moment.
- **It cannot rule out holding back alone.** In the last world of the table the test rarely finds anything.
- **Limits.**
  - The recordings are the parents', so this is no new evidence from new whales.
  - One date holds 1,169 of the 2,810 starts.
  - `Whale` numbers may cover several whales, which costs power.

## Checks

- **Independent recount.** A separate agent on another model wrote it from the plan, without reading the scorer or the parents' scripts. Every observed count is the same, and so is the reading. Its expected counts differ by up to 0.03%, for two reasons it traced: it compares bin edges exactly where the scorer uses floating point, and it leaves a lag of exactly zero out of the block terms, as the plan's notation says. With both changed, all totals agree.
- **A wrong number in the plan.** It says the interval covers 14 dates. There are 16: 14 from 2014–2016 and 2 from 2018. All 16 are used. Deleting only the 14 gives a largest upper limit of 1.60 instead of 1.89 (recount), so the reading does not depend on this.
- **Order of work.** Plan pushed at 02:55:13 UTC, code, gate and power table at 02:55:49, scored once from 02:55:54. Nothing changed after freezing.

## Next test

**The same statistic where callers are told apart by direction.** NOAA's 2017 towed-array recordings off Hawaii contain coda exchanges that nobody has scored. There a coda's direction says who called, without pulse intervals or labels.
