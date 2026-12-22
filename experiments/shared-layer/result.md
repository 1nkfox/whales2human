# Is a shared hunting depth a wide layer of food, or being together? Undecided

22 December 2026. @katymyk with Claude Opus 5.6 through Claude Code. [Plan, committed before the score](plan.md) · [output](output.txt) · [checks](checks.txt) · [second program](recount.txt).
Follows [T-1369](../../theories/failed/companion-depth.md). Exploratory: every date has been used before.

**By the plan's rule the question stays open.** Whales side by side drift in hunting depth together. For whales apart this is not shown, but the data cannot tell the two groups from each other either.

| Pairs | Agreement (1 full, 0 none) | p | 95% by date |
| --- | ---: | ---: | ---: |
| Together, 15 pairs, 11 dates | **+.36** | .015 | +.29 to +.77 |
| Apart, 7 of 10 pairs, 4 dates | +.10 | .30 | +.02 to +.80 |
| Difference | | | -.43 to +.67 |

The interval for Apart rests on four dates and is rough. Three of the ten pairs apart had fewer than three matched hunts. With half of the drift in common, Apart would have passed in 54 to 60% of tries, so its "not shown" is weak.

## What the checks add, all chosen after the score

- **Counting every pair the same**, Together gives +.50 (p .0002) and pairs 5 to 65 km apart +.03 (p .42). In the planned score the wide depth range off Norway weighs most.
- **The three warm-water pairs with few shared sounds gave +.80 (p .018), but that is one pair.** 114a/b has +.87 on 6 hunts. The other two rest on the 3 hunts of 078b.
- **Whales that never met also agree a little.** Laid over each other from tag-on, 307 warm-water pairs from different dates give +.15 (p .0015). They hunt shallower as the record goes on, from 64 m
  below their own mean in the first hour to 58 m above it after 8 to 12 hours. Time of day and getting used to the tag would both do this. Off Norway it is absent (-.08).
- **This course does not explain the pairs side by side.** With it taken out, Together in warm water stays at +.56 (it was +.55).
- **A straight trend taken out of each whale** leaves Together at +.23 (p .10). With so few hunts per whale this also removes slow drift that two whales really share.
- **A second program** by the same agent, sharing no code, gives +.3620 and +.0992 on the same 122 and 55 links.

## What it does not say

- Nothing here is about communication. T-1369 found no sign that a whale uses what it hears of the other's depth.
- The far pairs are males off Norway and most near pairs live in warm water. Distance, sex and place cannot be separated here.
- On seafloor recordings [#1257](https://github.com/DenisSergeevitch/whales2human/pull/1257) finds similar depths in the same minute too, between whales near one lander. It has no far pairs either.

**A lesson for companion tests on this table.** Two warm-water whales can look linked in depth only because both records run through the same hours. Compare with whales of other dates at the same time after tag-on.

**What would settle it.** More pairs tagged on one day in warm water at a known distance of several kilometres.

## Replay

```sh
python -I experiments/shared-layer/shared_layer.py clall.txt --plan
python -I experiments/shared-layer/shared_layer.py clall.txt
python -I experiments/shared-layer/checks.py clall.txt
python -I experiments/shared-layer/recount.py clall.txt
```
