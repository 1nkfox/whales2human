# T-2731 · Does a sperm whale keep its clicks off the echo of the surface?

**No, and the answer is sharp.** The echo of the sea surface reaches a hunting sperm whale just when its next click is due. A radar in that place changes its rhythm so as not to be deaf at the wrong moment. The whales do not. On 115 tags from many seas the echo falls on the next click as often as it would with a slightly wrong delay: +0.1% (95% over tags -1.6 to +1.9), with 144,000 such meetings expected.

2026-12-24 · planned test, not seen · @boris-timofeenko · [#2731](https://github.com/DenisSergeevitch/whales2human/pull/2731) · [Plan](../../experiments/own-echo/plan.md) in [77aee72](https://github.com/boris-timofeenko/whales2human/commit/77aee72d504cbcd255eed6d2ac86362a2eb33512), before the tags of the vote were scored · [Output](../../experiments/own-echo/results/)

## Why ask

At 400 to 900 m the echo from above takes about 0.5 to 1.2 s. The usual gap between hunting clicks is the same. The surface is the largest and steadiest thing a whale can hear itself from, and its own click is far louder than any echo. If the whale wanted this echo, or wanted to keep it from covering the echoes of prey, it could shift its rhythm a little. We found no study that asks this of sperm whales (one search on 24 December 2026).

## The test

For every click below 300 m the echo is due after twice the depth at 1,510 m/s. We count how often the next click comes within 15 ms of it. Then we do the same with a delay that is 1 to 10% wrong. No whale can avoid an echo that is not there, so avoiding shows as a notch at the true delay.

| Tags | Expected meetings | At the true delay (95% over tags) |
| --- | ---: | ---: |
| 2014 to 2016, seen before the plan | 42,000 | -2.1% (-5.1 to +1.1) |
| **All others, the vote** | **144,000** | **+0.1% (-1.6 to +1.9)** |
| The same with 3% of the meetings taken out by hand | | -2.8% (-4.5 to -1.2) |
| The same with 10% taken out by hand | | -9.6% (-11.1 to -8.1) |

The smaller groups of tags in the output lie between -2.3% and +3.8%, and each range over tags holds zero.

**A second program** that uses no wrong delays reads the time from the echo to the next click in steps of 20 ms. Within 10 ms of the echo there are +0.3% (-1.6 to +2.5) more clicks than a smooth curve through the neighbours asks for.

## What this says

Whales that dodge even one meeting in 50 would stand at the edge of the range, and one in 30 would be seen. So the rhythm of hunting clicks is set without regard to the surface echo. Either the whale does not need that echo, or a click on top of it does no harm.

## Limits

- The depth is the depth of the tag. An error of 1% in depth or in the speed of sound moves the echo by about 8 ms. We therefore also print the lowest value within 2% of the true delay: -0.2%.
- The echo of the bottom and echoes of prey are not tested. The tables hold no height above the bottom.
- The click marks come from others. A click lost under its own echo would look like avoiding, and there is none to explain.
- The first look at the tags of 2014 to 2016 was a free search. Many of these deployments have served other questions in this project.

## What to preserve

A wrong delay is a free control for any question about echoes: the same whale, the same rhythm, an echo that is not there.

**Next decisive test.** Tags with a measured height above the bottom ([S744A](../../SOURCES.md#s744a-azores-click-trains) has some): does the rhythm keep clear of the bottom echo, which carries food?
