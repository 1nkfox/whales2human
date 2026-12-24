# T-2620 · The hunting depth of sperm whales moves with the main tide in a second sea too, but not in every whale, and only a little

**The planned test held.** At one place in the Atlantic, whales hunted 30 m deeper at one moment of the 12.42-hour tide ([T-1977](tide-depth.md)). There the depth was worked out from echoes, and the tide could have bent the sound. We tried it with pressure sensors, which have no such error, on eight whales in two other waters. Their hunting depth swings by **25 m** (95% 13 to 37, p = .005). We expected about 30 m if the tide moves whales in general and 0 if it was bent sound or luck.

**It is not one rule for all whales.** Two whales of the Gulf of California carry most of it. A third, in the same water on the same days, kept its depth all through the tide (0 m, at most 20). The three Bahamas whales alone show nothing and are too few to tell.

**The tide is not the clock behind the [depth that companions share](../../discoveries/shared-depth.md).** It goes with 0.3 to 5.7% of the ups and downs in the depth of a Gulf whale. The rest needs another reason.

Nothing here is about sound or listeners.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2620](https://github.com/DenisSergeevitch/whales2human/pull/2620) · 24 December 2026 · [Plan](https://github.com/NikitaZhidkov/whales2human/blob/88d6f6fb1389a0e580635c80595afd52b17ce96d/experiments/tide-by-pressure/plan.md), pushed before the score · [output](../../experiments/tide-by-pressure/result.txt) · [later checks](../../experiments/tide-by-pressure/checks.txt) · [replay](../../experiments/tide-by-pressure/README.md)

## The planned test

Hunting depth is the middle depth of the deep part of a dive. We take out each whale's own daily and half-daily rhythm. Then we ask how well a wave of 12.42 hours fits, against waves of other lengths. A swing of 25 m means 25 m deeper than average at one moment and 25 m shallower six hours later. High water comes at another hour in every place, so each whale has its own moment.

| Rule | Asked | Found | |
| --- | --- | --- | --- |
| All eight whales together | p ≤ .05 | .005 | passed |
| Without the whale that carries most | p ≤ .10 | .014 | passed |
| Other periods as strong | at most 10% | 0 of 48 | passed |
| Stronger at 12.42 than at 12.0 hours, half a day by the sun | yes | yes | passed |

In made-up whales this rule finds a 30 m tide in 83% of sets, and a tide that is not there in 2%.

| Whale | Dives | Days | Swing (95%) | p |
| --- | ---: | ---: | ---: | ---: |
| **Gulf of California, 5 whales** | 1,675 | | **28 m (17 to 41)** | **.0001** |
| `4405883`, April 2007 | 418 | 13.0 | 66 m (33 to 103) | .0003 |
| `4405963`, March 2007 | 214 | 9.2 | 51 m (14 to 93) | .010 |
| `4810843`, June 2008 | 596 | 26.6 | 23 m (3 to 44) | .021 |
| `4700837`, April 2008 | 234 | 8.1 | 18 m (0 to 73) | .26 |
| `4405910`, April 2007 | 213 | 7.2 | **0 m (0 to 20)** | .75 |
| **Bahamas, 3 whales** | 274 | | **0 m (0 to 40)** | .80 |
| `111674`, June 2013 | 110 | 7.6 | 9 m (0 to 60) | .33 |
| `111666`, April 2012 | 55 | 5.1 | 0 m (0 to 208) | .91 |
| `133068`, April 2014 | 109 | 12.2 | 0 m (0 to 81) | .72 |

Eight more records, five from the Gulf and three from the Bahamas, are shorter than five days. The plan left them out ([counts](../../experiments/tide-by-pressure/count.txt)).

## Attempts to break it, all chosen after the score

| Attack | Result | Reading |
| --- | --- | --- |
| **A half-day habit by the sun that slips.** It should be as strong on the other side of 12 hours, at 11.61 h | Gulf: 29 at the tide, 12 at 11.61 h, 9 at 12.0 h. Chance gives about 10. The strongest period from 10.5 to 14.5 h is 12.46 h | Speaks for the tide. In made-up whales a habit of 60 m that slips every three days still fooled our rule in 20% of sets |
| Periods close to the tide as the yardstick | Gulf p < .0001, without the strongest whale .010 | Holds. The planned rule compared all whales together only with periods outside 10.9 to 13.8 h |
| **Other periods near the tide**, 16 of them tried | In the Gulf 11.80 h reaches 24 and 13.0 h reaches 22, against 29 at the tide | **A narrow lead.** The planned rule did not look there. Whale `4810843` by itself is stronger at 11.78 h (11) than at the tide (7) |
| Chance from stretches of 3 to 24 hours, turned or not | p .002 to .008 for all eight | Holds |
| Ranks or logarithms of depth | all eight p .003 and .001 | Holds |
| **Without the two strongest whales** | 8 m (0 to 25), p .29 | **Rests on two.** Taking out the strongest always weakens a link |
| Without `4405883` alone, not corrected for picking the strongest | 17 m (0 to 30), p .056 | Weaker |
| **Rare very deep and shallow dives pulled in to the 5th and 95th percent** | p .001, but swing 8 m | **The size in metres is loose.** The whale with the steadiest depth then counts most, and it shows no tide |
| Only dives over 300 or 400 m | 21 m (p .011), 27 m (p .020, four whales) | Holds in the Gulf |
| **Does the first half of a record foretell the moment in the second?** | Within an hour in 2 of 5 whales, 1.8 h off in one, about 4 h in two. Chance is 3.1 h (p .17) | **Not shown** |
| Do the five Gulf whales share a moment? | no more than chance (p .26) | Not shown |
| A second program from the plan's text | the same strengths for all eight whales | Reproduced |

**Two whales side by side in time, and only one follows.** `4405883` and `4405910` swam the same water, 27.8 to 28.5° north, and share 7.2 days. In those days the first swings by 66 m (0 to 141, p .051) and the second by 0 m (0 to 20). If the tide simply lifted the food of both, both would go up and down. So a whale's own way of hunting must matter. `4405883` made 14% of its dives below 500 m in one sixth of the tide and 43% in another. `4405910` hunted near 326 m at every hour. This was seen after the score.

## What a reader should believe

- In the Gulf of California the hunting depth of some whales goes with a 12.42-hour clock. Bent sound cannot explain it, since no sound was used.
- That does not prove what T-1977 saw at its own place. Our rule cannot check that. With those data it would notice a swing of 30 m in 40% of tries, and it sees none.
- When two whales share a depth, the main tide can be only a small part of the reason.

## Limits

- **Few whales.** Five in the Gulf, of about four groups. The two that carry the result were tagged a week apart in the same water, and their records share some days.
- **The Bahamas do not count as a repeat.** Their range, 0 to 40 m, holds both answers. Only the greatest depth of each dive is known there.
- The common size assumes that every whale swings alike. They do not, so read 25 m as an average of unlike whales.
- We did not measure the tide. Sea level near these whales is moved more by the *daily* tide: 0.28 m against 0.10 m for the 12.42-hour one at Santa Rosalía ([Argote and others 1995](https://doi.org/10.1029/95JC01500), read in an extract only). Tides inside the water can be larger. A daily tide cannot be told from day and night in these records.
- Why depth goes with the tide is open. The layer may move, or currents may carry the whale over deeper ground.
- One agent wrote the plan and both programs. No person has checked this.

## Next decisive test

Depth and position of whales in one water for a month or more, with temperature on the tag. If the tide lifts the food, whales follow the depth of one temperature. If currents carry the whales, depth goes with the ground below them. The satellite tags of 14 males in the Gulf of Alaska ([Wild and others 2024](https://doi.org/10.3389/fmars.2024.1394687), 7,573 dives) could test the first step, but the repository named in the paper was empty on 24 December 2026.

## Credit

Gulf of California: Irvine, Mate, Palacios and Follett 2019, [S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags), CC0. Bahamas: Joyce, Durban, Claridge and colleagues 2018, [Dryad](https://doi.org/10.5061/dryad.14v89), CC0. The question, and the numbers for Blake Escarpment, are @abarsegov's ([T-1977](tide-depth.md)).
