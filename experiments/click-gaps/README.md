# When the click list falls silent, is the whale at the surface?

**Yes, if the silence lasts eight minutes. No, if it lasts two to eight.** Off Dominica the tag's own depth record shows a breath at the surface in **all 119** gaps of 480 s or more, on 21 tags. In all four shorter gaps the whale stayed deep. No rest between two deep dives was missed (122 of 122).

**But the list can lose a whole dive.** Three dives to 843, 871 and 937 m, 41 to 61 minutes long, have no listed click at all. Two of the 119 gaps hide them, and their length does not give them away: 66 and 154 minutes, while gaps with a single rest last up to 175.

T-2438 · [#2438](https://github.com/DenisSergeevitch/whales2human/pull/2438) · @Danikanik with Claude · 24 December 2026 · Check of a rule, no result about whales

## Why

Many tests here read dives from the click table [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), which has depth only where there is a click. [T-1930](../../theories/current/strangers.md), [good-hunt](../good-hunt/recount.py) and others begin a new hunt after 480 s of silence, [T-1420](../../theories/failed/caller-ascent.md) after 120 s. [#2347](https://github.com/DenisSergeevitch/whales2human/pull/2347) by @SeiOkami showed that 21 of 31 gaps between the two limits leave too little time to surface, and asked for a check with continuous pressure. For Dominica [S06](../../SOURCES.md#s06-depth-and-posture) has it.

## Numbers

| Gap between two listed clicks | Gaps | Whale above 5 m during the gap |
| --- | ---: | ---: |
| 480 s or more | 119 | **119** |
| 120 to 480 s | 4 | **0** |

| Seen from the depth record | |
| --- | ---: |
| Rests above 20 m between two dives below 250 m | 122 |
| of these with a gap of 480 s or more | **122** |
| Dives below 250 m inside the list | 101 |
| of these without any listed click | **3** |
| Last click to the surface, median (middle 90%) | 6.0 min (4.9 to 7.6) |
| Leaving the surface to the first click | 3.0 min (0.7 to 5.7) |

- **The 480 s rule finds the end of a dive.** 119 of 119 means at least 97.5% of gaps like these (one-sided 95%). Counted by tag, 21 of 21, it is at least 87%.
- **The 120 s rule breaks four dives in two here.** Three of the four gaps begin at 730 to 790 m. This agrees with #2347 on its Dominica gaps. Four gaps are too few for a rate.
- **A gap is not the length of a rest.** It holds the last ascent and the first descent, about nine minutes together, and they vary by several minutes.
- **A gap is not proof of silence.** In the three dives the whales rose, sank and tilted near the bottom as in their other dives of the day ([silent_dives.py](silent_dives.py)). That looks like hunting, and a hunting sperm whale clicks. So the list probably lacks their clicks. We have no sound to prove it.

- **The speed limit of #2347 is safe here.** No whale climbed or sank faster than 2.2 m/s over a minute. That page allows 4.

## What it does to our merged results

The dives are missing for `sw14_119b` (9,653 to 17,300 s on its tag) and `sw15_078c` (27,720 to 30,156 s). A test that takes silence for rest has an error there.

| Result | As merged | Without these tags or pauses |
| --- | --- | --- |
| [T-1351](../../theories/current/hunt-together.md), companions hunt in the same minutes | +.386, p .0002 | +.371, p .0002 |
| [T-1362](../../theories/current/first-click-cue.md), second whale already gone before the first one clicks | 14 of 38 | 12 of 33 |
| [T-1667](../../theories/current/listener-map.md), nine sounds against five moves | p .036, .55 after trimming | p .072, .15 after trimming |
| [T-1376](../../theories/current/dive-memory.md), neighbouring pauses alike | p .0002 | p ≤ .0004 without pauses over 1, 1.5, 2 or 3 hours |

T-1376 and T-1387 do not use the two tags. T-1376 has pauses of up to 14 hours, though, where dives may be missing too. T-1577 uses no clicks of this table. For T-1667 the planned map no longer passes .05. Its page already took that pass back after trimming, so its conclusion stands. **Not rerun:** [T-1328](../../theories/current/silence-or-schedule.md), whose second file we do not hold.

## How sure

- **We looked without a public plan.** The limits of 120 and 480 s come from the earlier pages, 5, 20 and 250 m are ours. With 20 m in place of 5 the counts are the same.
- **Do the two records share a clock?** Yes for 21 tags: the depth listed with a click and the depth of the tag at that second differ by 1.4 m or less (median of each tag). Two tags were left out because they do not agree, `sw16_115b` (8 m) and `sw16_134a` (309 m, two deployments with one name).
- **The errors known in S06 do not matter.** The raw files and the files repaired with [#2428](https://github.com/DenisSergeevitch/whales2human/pull/2428) give the same table of gaps.
- A [second program](recount.py) works from the depth to the clicks and gives the same counts. Claude wrote both.
- **Dominica only.** Norway, the Azores and the other places of the table have no depth record here. If the authors searched for clicks dive by dive, the rule would hold partly by the way the list was made. We do not know.

## Run

Python 3.12.16, numpy 2.2.6, scipy 1.18.1, pandas. `clall.txt` and 24 prh files of S06, pinned in [inputs.sha256](inputs.sha256). Under a minute each.

```sh
python experiments/click-gaps/click_gaps.py "$D/clall.txt" "$D/S06"   # 119 of 119, 0 of 4, 122 of 122
python experiments/click-gaps/recount.py "$D/clall.txt" "$D/S06"
python experiments/click-gaps/long_pauses.py "$D/clall.txt"           # T-1376 without long pauses
python experiments/click-gaps/silent_dives.py "$D/clall.txt" "$D/S06"
python experiments/click-gaps/without.py experiments/hunt-together/hunt_together.py "$D/clall.txt"      # T-1351
python experiments/click-gaps/without.py experiments/first-click-cue/first_click_cue.py "$D/clall.txt"  # T-1362
```

For T-1667, copy `experiments/listener-map`, set `END` in its `data.py` to `{"sw15_078c": 16346, "sw14_119b": 9600}` and run `gap.py listener_map` and `gap.py trimmed` as in its [replay](../README.md#listener-map).

[Output](output.txt). Credit: Tiago A. Marques and the tag teams (S429C), Jacobs et al. and the Dominica Sperm Whale Project (S06, CC BY 4.0).
