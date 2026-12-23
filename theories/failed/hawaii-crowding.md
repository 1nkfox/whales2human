# T-1539 · Crowding and planted coda recovery

@SeiOkami with Codex · [#1919](https://github.com/DenisSergeevitch/whales2human/pull/1919) · Plan: [experiments/hawaii-crowding-plan.md](../../experiments/hawaii-crowding-plan.md) · Reproduction: [experiments/hawaii_crowding.py](../../experiments/hawaii_crowding.py)

## Question

The Hawaii detector's published planted-coda control has a minute-level measure of how many directions were clicking. Does crowding lower recovery of real-path transplants more than recovery of synthetic `made` transplants at matched encounter and level? This audits selection in the table. Direction count is only a coarse crowd proxy: it does not identify simultaneous overlap or a listener.

## Result

The fixed comparison uses the five development encounters and four 3-dB bins `[12,15)`, `[15,18)`, `[18,21)` and `[21,24)` dB (lower-edge labels 12, 15, 18 and 21 dB), with equal weight per eligible level cell and then per encounter. Every encounter had all four common level cells. The primary interaction in any-run recovery, `[real(6+)−real(0–2)] − [made(6+)−made(0–2)]`, was `+0.0612, −0.1710, +0.0596, +0.0068, −0.0134` by encounter, mean `−0.0114`. Only two of five encounter contrasts were negative, so the frozen requirement of five negative contrasts failed.

The interaction in coda-run recovery averaged `+0.0648`; exact whole-coda recovery averaged `+0.1281`. Those opposite directions make an overall masking or selection interpretation unresolved. The lower-level 9-dB sensitivity had means `+0.0070` any-run, `+0.1006` coda-run and `+0.1073` exact whole; the 6-dB bin lacked the four-way common support required by the plan. No material extra crowding penalty for real-path transplants was demonstrated by the planned contrast. The small negative any-run mean does not hold across encounters or outcome definitions.

`hidden` is the denominator per aggregate cell. In the source generator, each insertion receives exactly one status: whole coda, changed coda, another run type, or lost. The first three counts are mutually exclusive and sum to no more than `hidden`; lost is the remainder. The aggregate scorer checks this bound and reports the remainder. An independent calculation using a separate grouping loop matches every encounter contrast and equal-encounter mean.

## Limits

All observations are reused exploratory controls from the five NOAA HICEAS development encounters. Recovered calls are not independent biological replicates; the comparison is weighted by encounter. `directions` counts pre-planting directions with at least five clicks in a minute, not events overlapping the planted coda. Real donors had been detected before and the controls do not settle performance for unseen caller types, species or recordings. This is a detector audit only: it says nothing about whale behavior or communication.

## Replay

From the repository root with Python 3.11+ and no external packages:

```sh
python -I experiments/hawaii_crowding.py --self-test
python -I experiments/hawaii_crowding.py --score
python -I experiments/hawaii_crowding_recount.py
```

The second command reads only `experiments/hawaii-codas-planted.csv`, whose SHA-256 and generator provenance are frozen in the plan. The independent calculation was run with a separately written stdlib script from private coordinator material; no source audio or S02 rows are distributed.
