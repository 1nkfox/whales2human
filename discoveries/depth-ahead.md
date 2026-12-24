# NEW · Where whales hunt now foretells how deep another whale hunts later

Whales heard at the same time hunt at [similar depths](shared-depth.md). That is a likeness and no forecast. **Now there is one: the depth of a hunting whale foretells the depth of another whale that is first heard 1 to 45 minutes later. It held in a planned test, +0.29 (0.23 to 0.42).** The later whale cannot be the earlier one, because it is too far away for the time between them.

It does not show that whales listen to each other. A layer of food that moves slowly would do the same, and some of what we saw fits that better.

Owner @abarsegov, with a Claude Code agent. [Plan](../experiments/depth-ahead/plan.md) committed as `46780b675` before any earlier whale of the test seasons was compared with a later one. We expected it to hold.

![Each later whale against the mean depth of the whales heard before it. The means rise together in the first seasons and in the test.](../experiments/depth-ahead/depth-ahead.png)

## Result

| Earlier and later whale | Correlation of their depths (95%) | Later whales, days |
| --- | --- | --- |
| Blake Escarpment 2018 to 2020, where the question arose | +0.30 (0.17 to 0.42) | 1,009 on 60 |
| **All other seasons, planned vote 1** | **+0.29 (0.23 to 0.42)** | 634 on 50 |
| **Without the two heaviest days, planned vote 2** | **+0.32 (0.17 to 0.46)** | 234 on 48 |
| **Less the usual course of the day and other whales at the same spot, planned vote 3** | **+0.29 (0.22 to 0.43)** | 583 on 48 |
| Whales of other days, 3 days or more apart | -0.02 | |

**As a forecast it is modest.** With the coefficient of the first seasons, the whales heard before take 12% (7 to 18%) off the squared error of the later whale's depth. In the middle the later whale still lies 121 m from an earlier one.

The test seasons are Blake Escarpment 2017 to 2018, Savannah Deep and Wilmington 2017 to 2020. An earlier and a later whale lie farther apart than 2.5 m/s for the time between them, and 300 m.

## Tried to break it

All of this was looked at after the score, in the test seasons ([output](../experiments/depth-ahead/after.txt)).

- **Is the later whale the earlier one after all?** With 5 m/s, faster than sperm whales travel, it stays at +0.32 (0.24 to 0.46). With whales 45 degrees apart or more, where a wrong range cannot make two whales of one, +0.23 (0.17 to 0.45).
- **A few days?** +0.33 (0.15 to 0.49) without the three heaviest. 19 of 26 days with three later whales or more are above 0.
- **Bent sound?** It shifts far whales most. Both nearer than 2.5 km give +0.41 (0.28 to 0.57).
- **A slip in the program?** [A second program](../experiments/depth-ahead/recount.txt) that shares no code gives the same pairs, +0.288 and +0.322.

## Does it add to the whale's own past?

Exploratory, at Blake Escarpment only ([output](../experiments/depth-ahead/own_past.txt)). Here we follow one whale. From its own depth and vertical speed over 150 s we foretell its depth five minutes later, and ask what the depth of the others adds.

| Season | What 1 m of the others adds (95%) | Error left by its own past that they take off |
| --- | --- | --- |
| November 2018 to November 2019 | +0.15 (0.05 to 0.21) | 7% (-2 to 15%) |
| October 2019 to November 2020 | +0.14 (0.07 to 0.21) | 7% (-1 to 14%) |
| June to October 2018 | +0.14 (0.06 to 0.18) | 5% (-1 to 13%) |
| All three | +0.15 (0.11 to 0.19) | 7% (3 to 12%) |

- **Whales on their way up or down gain most:** 9% (3 to 16%), against 3% (-1 to 6%) for whales that keep their depth.
- **It looks like the hour and not the company.** Whales of recordings 15 to 45 minutes before or after say as much: +0.18 (0.10 to 0.25). Once they are known, the others of the moment add nothing (0%, -1 to 1%). One reserve: among them can be the same whale, heard again.
- Over two minutes ahead we had found [nothing beside a whale's own past](https://github.com/DenisSergeevitch/whales2human/pull/2331) (0.1%). Five minutes ahead leaves more to foretell.
- Savannah Deep and Wilmington have 42 such moments, too few to test this elsewhere.

## Beside other results

- Tags have shown the same slow drift among companions. The depth of a partner's hunt before or after still agrees by [+0.22 to +0.26](https://github.com/DenisSergeevitch/whales2human/pull/2040) (@katymyk), and a companion's next hunt told more than [the one just heard](../theories/failed/companion-depth.md). That speaks against use of the sound, and for something both follow.
- Where a whale on its way down stops was [not surely foretold](https://github.com/abarsegov/whales2human/blob/claude/depth-elsewhere/theories/failed/newcomer-depth.md) in our own planned test, +0.17 (-0.11 to 0.51). That test had 46 stops.

## Weak points

- **Two days hold most pairs.** 10 and 11 September 2018 have 2,687 of 3,081. We knew from an earlier look how the depth of all whales went up and down on them. Vote 2 leaves them out.
- **Nearly all of it is Blake Escarpment.** Savannah Deep alone gives +0.16 (-0.18 to 0.55) on 39 later whales. Wilmington has too few.
- **How long it lasts is not settled.** +0.35 (0.27 to 0.47) after 1 to 5 minutes, +0.20 (-0.18 to 0.32) after 5 to 15, +0.15 (0.04 to 0.62) after 15 to 25.
- The later whale may have been there all the time and only be heard later. The forecast is about what we hear next, not about a whale's arrival.

[Commands](../experiments/README.md#the-depth-of-a-later-whale) · Outputs: [test](../experiments/depth-ahead/test.txt), [first seasons](../experiments/depth-ahead/development.txt), [power](../experiments/depth-ahead/power.txt) · [Every whale](../experiments/depth-ahead/whales.csv) · [Source](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
