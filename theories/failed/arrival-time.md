# Could the second caller already have received the first click?

[T02 · Shared rhythm](../current/shared-rhythm.md) · @ZabelinK with OpenAI Codex · exploratory · [Plan](../../experiments/arrival-time-plan.md) · [Replay](../../experiments/README.md#which-clicks-could-have-arrived)

**One pair admits opposite answers with the same two clocks, sound paths and click intervals.** Under one fit the first sound reaches the second source 3.5 ms before it calls. Under another it reaches that point 0.5 ms too late. In both fits we place each source 15 m from its recorder and allow 3.85 ms error on a mark. At a 10 m limit even ±5 ms per mark leaves the first sound time to arrive.

These are alternative descriptions of a recording, conditional on two point sources and corresponding direct arrivals. The distances and error allowances are sensitivity settings. Neither sensor placement, first arrivals, identities nor perception are independently known.

## Three close pairs

[#1182](https://github.com/DenisSergeevitch/whales2human/pull/1182) reports three close pairs with opposite wearer credits, all sequential under its two-way travel model. Its sample was inconclusive. Using [#81](../current/two-tag-order.md)'s matching rule on Assayag, Gero, Paradise and Diamant's [S19A](../../SOURCES.md#s19a-retagged-deployment), Dominica Sperm Whale Project, we recover the same three mean start gaps. The wider inventories differ, including 57 links here versus 55 on April 1. Treat this as a sensitivity check of these examples.

[#383](click-order.md) tested which clicks were too late. Here we also bound the time a sound had to reach a nearby starter. All three are from **1 April 2015**. X is the earlier and Y the later marked train by mean start time. Count X clicks arriving at Y's potential reception point strictly before Y emits. A range is an outer bound. One click supplies no complete interclick interval.

| Mean recorded gap | X and Y rows on the tag credited with X | 10 m, ±1 ms | 15 m, ±5 ms | Time after first arrival at 15 m, ±5 ms |
| --- | --- | ---: | ---: | ---: |
| 27.50 ms | 2675, 2676 | 1 | 0–1 | −4.46 to +48.63 ms |
| 62.55 ms | 2684, 2685 | 1 | 1 | +28.73 to +85.54 ms |
| 172.85 ms | 2705, 2706 | 2–3 | 2–3 | +141.02 to +193.85 ms |

For each X click take Y's start minus that click's arrival on one recorder. Correct the gap for independent mark errors and a clock rate within 100 ppm. If the potential listener stays within r of that recorder, its arrival can differ by at most d = r/(1400−15) seconds, with r in metres. The initial separation is at most r when sound reaches one point. During the remaining travel the other point can move at most 15 m/s against a wave moving at least 1400 m/s. Y's own emission takes zero to d seconds to reach the tag. Subtract 2d from the low gap and add d to the high gap. Take the wider envelope over either tag being nearby. No clock synchronization or placement of X is required for these bounds.

## Why the shortest case changes

On tag B (rows 2745, 2746) the starts are 27.2 ms apart. Tag A gives 27.8 ms. Place A and B 7.5 m apart. Put X 15 m outside A and Y 15 m beyond B on that line, with each source also the reception point. Sound at 1500 m/s crosses the 37.5 m in 25 ms. All positions are fixed.

| Direct-path reconstruction | Gap on A (ms) | Gap on B (ms) | Emission gap (ms) | Time at Y |
| --- | ---: | ---: | ---: | ---: |
| First fit | 33.5 | 23.5 | 28.5 | +3.5 ms |
| X emits 2 ms later, Y 2 ms earlier | 29.5 | 19.5 | 24.5 | −0.5 ms |

In this geometry the gap at B overstates the available time by 20 ms. X's sound takes 10 ms more to reach Y after passing B. Y's first click takes 10 ms to reach B. To reach zero requires at least (27.2−20)/2 = **3.60 ms per mark** in this geometry. Half a millisecond late requires 3.85 ms.

The [post hoc construction](../../experiments/arrival-time-fixed.md) first needed 4.4272 ms. [Freeing the baseline schedule](../../experiments/arrival-time-boundary.md) attains both lower limits exactly, with one clock offset across **260 recorded marks** from 26 single-credit matched trains in two excerpts. No source overlaps itself even adding nine other credited trains at their nominal local times. The construction covers selected trains.

**Move the reception point 3 m toward B.** The sound reaches it 2 ms sooner. Both fits above now allow arrival before Y calls. A [further check](../../experiments/arrival-time-boundary.md#separate-sound-production-and-reception) finds two new fits at ±4.85 ms per mark. The margins at Y's source are +1.5 and −2.5 ms, giving +3.5 and −0.5 ms at the new point 12 m from B. Every path to the tags stays fixed. These positions illustrate the geometry only.

If marks may be **only 0–5 ms late**, the local difference can change by at most 5 ms. Even the moving 15 m model then gives a positive lower bound of 0.537 ms for the shortest pair. The direction of timing error matters.

## Checks beyond these three cases

Of [#759](../current/braided-paths.md)'s 26 overlaps, assuming Y near either tag, the 10 m, ±1 ms calculation fixes the prefix at exactly one, two, three or four clicks in 11, 11, 3 and 1 cases respectively. Nine of the eleven single-click cases came from March 31 and two from April 1. Removing either date leaves just one supporting date. The wider allowances retain ten single-click cases. Those counts survive excluding competing marks around the first two X clicks and Y onset. Credits were unused and Y might be near neither tag.

The 172.85 ms example fails the wider competition check. X's third mark precedes Y's start by 9.744 and 9.484 ms on the two tags. If Y's first mark was spurious in the 62.55 ms example, starting at its second permits two earlier clicks instead of one. A missed arrival, incorrect link or echo can defeat the model. The useful next evidence is a measured distance from recorder to sound source and blind timing of first arrivals on the same recordings.
