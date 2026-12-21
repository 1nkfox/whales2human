# Whales that hunt at the same time swim the same way

Sperm whales search for food hundreds of metres down, often a kilometre apart, each making its own clicks. **We found that they keep a common course while they do it.
The movement of the others improves the forecast of where a whale goes in the next two minutes.**

Owner @abarsegov, with a Claude Code agent. Branch `claude/adeon-shared-heading`, pull request pending. **Interim:** three of the seven planned test deployments are scored.

## How a single lander can see it

A seafloor lander with four hydrophones hears where each click comes from. The direction changes as the whale swims, which gives its sideways speed. Two whales
on the same side of the lander, swimming the same way, drift the same way round. Two whales on opposite sides drift opposite ways round. A tilting or turning lander would
move all whales the same way round, so it cannot copy this pattern.

![Whales on one side of the lander drift the same way and on opposite sides opposite ways. The effect fades within hours.](../experiments/adeon/heading.png)

## Result

We looked at 2018-2019 recordings first, froze the [plan](../experiments/adeon/heading-plan.md), the code and all coefficients, then scored 2019-2020 recordings of the same three sites.

| | 2018-2019, exploratory | 2019-2020, plan fixed first |
| --- | --- | --- |
| Pair-windows of 30 s, station-days | 3,559 on 39 | 2,817 on 30 |
| Shared velocity, m²/s² per component | +0.166 (0.093 to 0.269) | **+0.165 (0.045 to 0.250)** |
| Mean product, whales on the same side | +0.128 | +0.117 (0.008 to 0.208) |
| Mean product, whales on opposite sides | -0.268 | **-0.259 (-0.341 to -0.098)** |
| Error of the two-minute forecast when neighbours are added | -5.1% (0.7 to 9.1) | **-7.0% (2.9 to 9.4)**, 474 forecasts on 21 station-days |
| Same with neighbours taken from another day | -0.2% | +3.5% (worse) |
| Forecast has the right side when neighbours move faster than 0.3 m/s | | 73% (60 to 82), 157 forecasts |

Intervals are 95% and resample station-days. A shared velocity of 0.165 means a common speed of about 0.6 m/s. The baseline forecast uses the whale's own last 30 s and its own mean over up to four minutes.
[Every station-day](../experiments/adeon/heading-days.csv).

The signal lasts from one recording to the next for about four hours and is gone at 4 to 12 hours, as predicted. Changes of course within a recording were
not shared (+0.001, -0.007 to 0.014). Whales did not copy each other's turns within two minutes.

## A second place and a second method

In March 2002 six hydrophones on the floor of the Tongue of the Ocean, Bahamas, recorded several sperm whales for 20 minutes. Here every click can be placed on a map by its arrival times. We
[wrote the prediction down](../experiments/adeon/bahamas-plan.md) before opening the audio.

![Tracks of the whales. Three of them, one to five kilometres apart, swim the same way.](../experiments/adeon/bahamas.png)

Three whales, 1.3 to 4.9 km apart, swam at 1.03, 1.02 and 0.96 m/s on courses of 150, 137 and 146 degrees for 16 to 17 minutes. Three random courses agree that well with probability 0.004.
Under the strictest rule for joining track pieces only two whales qualify and the test is void by its own plan. They agree too (p = 0.07).
This is one encounter.

## What could explain it without whales attending to each other

- **A current.** It would carry all whales alike. In the Atlantic data it is not excluded by speed alone, because the landers carried no current meter. Two facts speak against it. The effect was stronger below
  300 m (+0.221) than above (-0.038). It faded within hours, while a current of this region should last for days. The interval at 24 to 48 hours (-0.051 to 0.163) stops just below
  the main value (0.165), so the planned test rules this out only barely. In the Bahamas the whales moved at 1 m/s. A 1964 survey reports near-bottom peaks of about 0.26 m/s ([source](../SOURCES.md#sautec-tongue-of-the-ocean-currents)).
- **A plan made earlier.** The whales may have set off together and simply keep going. We added the course of the group in the previous hour and a half to the forecast ([`earlier.py`](../experiments/adeon/earlier.py)).
  It is a strong predictor, even for a whale with no neighbour in the recording (partial r = +0.39). The present neighbours still add to it: +0.18 (0.07 to 0.28) in 2019-2020, +0.15 (0.06 to 0.24) in 2018-2019. Together they
  remove 12.9% of the squared error (8.0 to 16.9). **We did this after the main test, so it is exploratory.** The same comparison is frozen for the four deployments not yet read.
- **Something they all meet now**, such as prey, a slope or a sound. The data cannot separate this from attention to neighbours. It is the rival that remains. The whales also [hunt at similar depths](shared-depth.md), as one food layer would suggest.

So this is a fact about a recipient's next movement, and **not evidence that it listens**. It does set a trap for listener studies. A neighbour's sounds carry its position, its position carries the group's
course, and the group's course forecasts the recipient. Any test of a response in movement has to beat this first.

## Weak points

- **Whales close together in direction.** Keep only pairs at least 15 degrees apart and the test value drops to +0.101 (-0.034 to 0.188), the forecast gain to 3.6% (-2.1 to 6.8). The Bahamas and opposite-side
  results do not depend on such pairs. We found no sign that they are echoes. Close pairs share click times no more often than distant ones.
- **One site dominates.** BLE gives 24 of the 30 station-days. SAV agrees on three (+0.107). WIL has three pair-windows and shows nothing. Without the heaviest day the value is +0.155 (0.019 to 0.269).
- **A change after the first look.** The old and new landers recorded side by side for some days. We noticed after scoring the first test site and removed those dates. Before that, this site alone gave +0.218 (0.137 to 0.311) and a gain of 6.6%.
- **Overlap with earlier work.** [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) by @rskvazh was the first recipient test on these landers. It asked whether a whale's direction bends after a neighbour speeds up or pauses, and found no bend.
  Fifteen of its files are in this test. Without them the value is +0.162 (0.031 to 0.244) and the gain 7.2% (2.9 to 9.6).

[Commands](../experiments/README.md#shared-course) · [Sources](../SOURCES.md#sadeon-adeon-four-channel-landers) · [Three-whale clock study in Norway, T-95](../theories/failed/shared-foraging.md)
