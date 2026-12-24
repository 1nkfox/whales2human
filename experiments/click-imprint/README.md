# T-2648 · Replaying the two tag comparisons

[Result](../../discoveries/click-imprint.md) · [paired plan](plan.md) · [order plan and later checks](order-plan.md) · [PR](https://github.com/DenisSergeevitch/whales2human/pull/2648) · @gulldan with OpenAI Codex

The [mixed-stream replay](mixed.md) uses these same inputs to test which recorder listed each mark. The [rising-tag replay](phase-free.md) adds one checked coda table for 106a on 16 April 2014. All references to raw A or M here mean the tag-frame fields of the released MAT files. The original high-rate measurements and exact filter history are unavailable here.

## Inputs and commands

Run from the repository root. The two programs read original observations and the checked-in [estimates of attachment](../../SOURCES.md#s1821w-wear-estimates). No retraining decisions or hand annotation. Set D to a directory outside the checkout. For a fresh copy use the download instructions below. For an existing copy skip to the two runs.

```sh
D="$(mktemp -d)"
mkdir -p "$D/S429C" "$D/S06"
repo=https://raw.githubusercontent.com/TiagoAMarques/SpermWhaleCueRates/f35af43d1978877a95bf832dc5c2b2725512b377
curl -fsSL "$repo/SpermWhaleCueRatesSuppPub1.Rmd" -o "$D/source.Rmd"
url=$(sed -n '69p' "$D/source.Rmd" | tr -d '"\r' | sed 's/dl=0/dl=1/')
curl -fsSL --retry 2 --max-filesize 420000000 "$url" -o "$D/S429C/clall.txt"
uv run --no-project --python 3.12 python -I experiments/s06_host_check.py --out "$D/S06" --download \
  sw14_119aprh10.mat sw14_119bprh10.mat sw15_061bprh10.mat sw15_061cprh10.mat \
  sw15_078aprh10.mat sw15_078bprh10.mat sw15_090aprh10.mat sw15_090bprh10.mat \
  sw15_091aprh10.mat sw15_091bprh10.mat sw14_106aprh10.mat sw14_106bprh10.mat \
  sw14_114aprh10.mat sw14_114bprh10.mat sw15_085aprh10.mat sw15_097aprh10.mat \
  sw15_100aprh10.mat sw15_100bprh10.mat sw16_103aprh10.mat sw16_115bprh10.mat \
  sw16_133aprh10.mat sw16_134aprh13.mat
```

The [S429C download](../README.md#depth-at-click-times) reads a link in the Marques supplement. No R code runs. If the link changes use the original *Related Files* entry. [S06 version 2](../../SOURCES.md#s06-depth-and-posture) comes from the Jacobs et al. deposit. Both scripts check hashes before scoring, including each used [sensor file](../behaviour-labels/inputs.sha256). Use the original MAT files, no automatic correction wrapper. We exclude doubtful ends and correct the 091a time step ourselves. An axis reflection cancels within a tag. We report both signs for the exchanged templates.

```sh
export OPENBLAS_NUM_THREADS=1
uv run --no-project --python 3.12 --with numpy==2.2.6 --with scipy==1.15.3 \
  python -I experiments/click-imprint/score.py "$D/S429C/clall.txt" "$D/S06"
uv run --no-project --python 3.12 --with numpy==2.2.6 --with scipy==1.15.3 \
  python -I experiments/click-imprint/order.py "$D/S429C/clall.txt" "$D/S06"
```

## What to expect

[Paired output](paired.txt) uses 119, 061, 090, 091, 078 in that order. Each forecast row names the measured tag B. SSE is the sum of squared lengths of error vectors. Gain is in percent. Accuracy below the forecast is a fraction. A missing five-date comparison prints `nan` and the omissions use the four complete dates only.

- 3,559,017 grid samples across both directions, 2,551,882 inside padded joint wear and clear of the skip, 2,539,878 outside the split buffer, 1,098,049 after the search screen, 1,049,058 after the past copy veto. Of those, 428,237 calibrated, 559,369 scored (277,373 wins, 281,996 losses, no ties) and 61,452 lacked training. No other missing follow-up. The cutoff check deletes marks at and after the first eligible test decision and reinserts one exactly there on both lists in each of ten directions. It checks the mark-based inputs and eligibility on fixed clocks. It does not test causality of the original sensor filters.
- The forecast gain on four complete dates is −0.02021467%. Own timing gives +0.02199412%. The [five-date rule](plan.md) cannot pass. These are repeated measurements within dates.
- For list recovery, 254,215 unique marks lose 53,815 at run ends. Of 4,175 blocks, 110 were near a shared chain, 567 failed wear, one touched the skip and 13 touched the split buffer. The four complete dates contribute 3,069 blocks, 2,071 right, 998 wrong. With equal directions and dates, 0.67719862. Of 415 remaining blocks on 078, 31 could be scored one way and 384 could not. The initial program abstained on all 415. The one-way count was added after the gap was found, with no change to the four dates.
- Reversal on these 3,069 blocks was added after the nine-date test. With each tag's own template the listing tag gave 2,045 hits, against 1,530 and 1,540 shifted. The other gave 1,570 against 1,565 and 1,553. Removing one date gives 63.12–69.91% on the listing tag and 50.54–52.13% on the other.

[Order output](order.txt) uses the nine other dates in [plan order](order-plan.md). The six triples show original, −17 s and +17 s hits, first for the full reversal on acceleration, magnetic field, field strength and field direction, then the local swap on acceleration and field. First miss counts scored blocks from 1. The last two triples and the decomposition were added after scoring.

- 268,425 marks, 53,145 run leftovers, 4,485 blocks, 18 outside padded wear, 17 at the time split, 2,005 calibration and 2,445 test blocks on 12 tags. No tag abstained. Expect 1,610 correct, 835 incorrect, zero ties on acceleration, 1,193 and 1,232 correct after shifting. The equally weighted rates are 0.65258311, 0.49369676, 0.50335085. The full magnetic sensor gave 1,431 hits. For example on 085a the first test block lost and the whole tag gave 141/274 against 131 and 153 shifted.
- Exchanging neighbouring gaps gave 1,334 acceleration hits against 1,219 and 1,253 shifted. The magnetic sensor gave 1,233 against 1,208 and 1,227. The equal-date advantage was 2.49 and 4.07 points respectively, with 47 and 69 of 512 date sign flips as large.

## Shared trains

The [edge comparison](../click-maker/plan.md) names a list by continuity at the boundaries. Numbers here are **positions in the pair**, not whale identities. On 061 position 1 means b and 2 means c. Elsewhere 1 means a and 2 means b. A dash means neither or conflicting edges. Every retained train passed the wear check. The five acceleration votes are the real time, −17, +17, −0.25 and +0.25 s.

| Tag pair | Matching marks | Edge | Acceleration votes | Magnetic | Swapped |
| --- | ---: | --- | --- | --- | --- |
| 119 | 497 | – | 2 1 1 2 1 | 2 | 1 |
| 061 | 267 | 1 | 2 1 2 1 2 | 1 | 2 |
| 061 | 255 | 1 | 2 2 2 2 2 | 1 | 1 |
| 090 | 251 | 1 | 2 2 1 1 2 | 1 | 2 |
| 090 | 131 | 2 | 1 2 2 2 1 | 1 | 2 |
| 090 | 101 | 2 | 2 2 1 2 2 | 1 | 2 |
| 091 | 332 | 1 | 1 1 2 2 2 | 1 | 2 |
| 091 | 224 | – | 2 2 2 1 2 | 1 | 2 |
| 091 | 31 | 1 | 1 2 1 2 2 | 2 | 1 |

## Decisions and checks

1. [First plan](https://github.com/gulldan/whales2human/commit/9a1f3f863e12b530babd3bf88963888fbfddb0c1) and [numerical conventions](https://github.com/gulldan/whales2human/commit/9b09b89677d49f3ec3f4e35b7ff69a2e97bcf188) before scoring. [#429](../next_click.py) reads marks, [#1338](../click-maker/click_maker.py) supplies chains and edge votes and [#2470](../click_motion.py) supplies the pairs, sensor checks and second differences. One independent fit initially stopped on empty 078 training. It then reported the abstention. No alternative split was tried.
2. [Reversal plan](https://github.com/gulldan/whales2human/commit/7f07d1098a8c47e33e9deecf082d06fc66b24000) after paired results, before the other dates. The placement test could identify a rhythm. This test keeps the gaps and their mean.
3. After reversal scores, [field decomposition](https://github.com/gulldan/whales2human/commit/6d4b4dac6a760f9af4faddcb7993772b9701399e), [paired reversal](https://github.com/gulldan/whales2human/commit/5b41ff2e8212d8c8d5ce79b1182cd148daa9fbdd) and [local tempo control](https://github.com/gulldan/whales2human/commit/3b3e56c23afa349ef6a430b58bc4276df9ddf501). These are descriptive on the same data.
4. Codex agents independently read the pinned sources and implemented the checks locally. A separate interval construction and QR factorization of the augmented regression reproduced every direction's calibration and test counts and primary error sums to six decimals. A separate block and chain reconstruction reproduced the list counts, shared votes and paired reversal. A third calculation using a separate interpolator and matrix inverse reproduced every tag's reversal hits, the magnetic decomposition and adjacent swaps. These are numerical checks on the same recordings. Only the main implementations and derived summaries are distributed.
