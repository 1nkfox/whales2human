# T-NNNN · Does the voice of a whale change with depth and after a deep dive?

**Undecided for the old question, useful for the new one.** The time between the pulses inside a click (IPI) depends on the oil in the whale's head. Clarke proposed that whales cool this oil to sink. A cold head would shorten the IPI. After a deep dive it was +0.1% (−0.9 to +1.2, p = .66) on five dates, so a shift of more than about 1% is unlikely and a smaller one cannot be seen. Depth does not move it clearly either (+0.1% per 100 m, −1.2 to +1.4).

**For this project the size of the drift matters more.** On its own tag, one whale's IPI stays within about 2% through a day. But half of the 15 named wearers differ from the next one by less than 2%. The IPI can tell some whales apart and not all.

2026-12-22 · exploratory · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/cold-head/plan.md) frozen in [ba4bd58](https://github.com/boris-timofeenko/whales2human/commit/ba4bd58a231cac23efb2ea346f5bf3ec2115e9eb) before any IPI was compared with depth or a dive · [Output](../../experiments/cold-head/results/)

## Why ask

Sound runs faster in the head oil under pressure and slower when it is warm ([Goold, Bennell and Jones 1996](https://doi.org/10.1016/0967-0637(96)00066-0)). So the IPI is a thermometer inside the whale. Clarke's idea of cooling ([1970](https://doi.org/10.1038/228873a0), [1978](https://doi.org/10.1017/s0025315400024395)) has been debated for decades. [Bøttcher and others (2018)](https://doi.org/10.1121/1.5047657) found a spread of about 0.2 ms inside one whale that growth, depth and angle of recording do not fully explain. We separated depth from the last dive.

## Result

The wearer's own codas on its own tag, 2 to 260 m deep. *After a deep dive* means deeper than 300 m less than 15 minutes before. Such codas are compared with rested ones of the same tag within 25 m of depth.

| | Change of the IPI | p, limit .025 | By tag |
| --- | --- | ---: | --- |
| Per 100 m of depth, rested codas | +0.10% (−1.23 to +1.43) | .67 | 061b −1.0, 078a +0.6, 085a −0.3, 090b +1.7, 106a −0.5 |
| After a deep dive | +0.14% (−0.92 to +1.20) | .66 | 061b +0.4, 085a −0.4, 090a +0.6, 091b −1.0, 106a +1.1 |

The plan calls a head *not cold* only if the interval lies inside ±0.5%. It does not. A second program with single clicks and vertical speed as a rival gives +0.03% and +0.42%, each with an interval of about ±1% or more. Before looking, a shortening of 1% was found in 84% of tries, one of 0.5% in 26%.

## How steady is the voice?

Looked at after the scores, on 15 tags with two exchanges or more.

| Change of the IPI of one whale | Size |
| --- | ---: |
| From click to click inside a coda | 0.3% |
| From coda to coda inside an exchange | 0.6% |
| From exchange to exchange on one tag | 0.5% |
| Largest shift between two exchanges of one day | 2.2% |
| FORK on 19, 26 and 31 March 2015 | 3.27, 3.32 and 3.33 ms, 1.7% |
| JOCASTA in 2014 and 2016, LAIUS in 2015 and 2016 | +1.0% and +1.1% |

The 15 named wearers range from 2.83 to 3.89 ms. Put in order, 7 of 14 neighbors differ by less than 2%. TWEAK (2.91), TBB (2.92) and SALLY (2.94) cannot be told apart, nor can ATWOOD and SAM (both 3.09).

## What to do with it

- Do not take a change of the IPI below 2% as a change of whale, or as a sign of anything else.
- Do not correct the IPI for depth. No correction is supported by these data.
- A difference above 4% on one kind of recording speaks for two whales. These figures hold for the wearer on its own tag. For distant whales the reading itself is far less sure ([audio check](audio-ipi.md)).

## What to test next

Echolocation clicks from the same tags, from the surface to 1,000 m and back, with the way down against the way up. They cover the depths where cooling should matter most. That needs the sound.

## Limits

- Only five dates could be scored in each question, and one tag, 061b, has a third of the codas.
- Codas are made above 260 m. A head that is cold at 800 m may be warm again there.
- The IPIs are those of the source table. 6% of them, more than 5% from the median of their tag, were left out as likely misreadings. That also removes any true change larger than 5%.
- We could not get the figures that turn percent into degrees, so we make no statement on temperature.
- The IPI also depends on muscle and air around the oil.
