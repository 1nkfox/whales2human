# When the click list falls silent, is the whale at the surface?

**After eight minutes without a listed click, yes: 119 of 119 gaps off Dominica and 206 of 209 off Norway hold a visit to the surface.** The depth comes from the tags themselves.

**But off Norway eight minutes is too long.** The gap around a rest is often shorter there. The rule misses 40 of 222 rests and joins the two dives around them. **Six minutes works in both places:** 263 of 267 gaps off Norway and 119 of 119 off Dominica are surface visits, and 10 of 222 and 0 of 122 rests are missed. We chose six minutes after seeing the score. Gaps of two to four minutes are mostly no visits.

**And the list can lose a whole dive.** Three Dominica dives to 843, 871 and 937 m, 41 to 61 minutes long, have no listed click. The length of the gap does not show it.

T-2438 · [#2438](https://github.com/DenisSergeevitch/whales2human/pull/2438) · @Danikanik with Claude · 24 December 2026 · Check of a rule, no result about communication

## Why

Many tests here read dives from the click table [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), which has depth only where there is a click. [T-1930](../../theories/current/strangers.md), [good-hunt](../good-hunt/recount.py) and others begin a new hunt after 480 s of silence, [T-1420](../../theories/failed/caller-ascent.md) after 120 s. [#2347](https://github.com/DenisSergeevitch/whales2human/pull/2347) by @SeiOkami showed that 21 of 31 gaps between the two limits leave too little time to surface, and asked for a check with continuous pressure. [S06](../../SOURCES.md#s06-depth-and-posture) has it for Dominica, [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) has one depth a minute for 2019 off Norway.

## Norway, planned

[Plan](norway-plan.md), pushed at [de4e2ce7f](https://github.com/Danikanik/whales2human/commit/de4e2ce7f) before the score. 14 tags on 13 whales. A visit is a minute mark above 20 m.

| Gap | Visits | Mean over whales (one-sided 95% limits) | Planned verdict |
| --- | ---: | ---: | --- |
| 480 s or more | 206 of 209 | .981 (.955 to 1) | the rule holds |
| 120 to 480 s | 80 of 128 | .561 (.422 to .679) | often visits |

| Length of the gap, min | 2 to 3 | 3 to 4 | 4 to 6 | 6 to 8 | 8 to 10 | 10 to 15 | over 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Visits | 5 of 36 | 6 of 13 | 12 of 21 | **57 of 58** | 47 of 48 | 132 of 134 | 27 of 27 |

**The plan used 20 m, while Dominica was read at 5 m.** @siriusfreak pointed this out before seeing the Norway score, which was already made. At 5 m, added afterwards, the numbers are 203 of 209 (mean .969, limit .94) and 70 of 128, the same as at the planned 10 m. The rule holds at each depth.

One depth a minute can miss a short visit. In 10 of the 48 short gaps without one there was time for it at 4 m/s. No Norwegian dive below 250 m lacks its clicks (228 dives).

## Dominica, looked at without a plan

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

- **The 120 s rule breaks four dives in two.** Three of the four gaps begin at 730 to 790 m. This agrees with #2347. Four gaps are too few for a rate.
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

**With six minutes in place of eight** four merged results that read hunts from this table keep their verdicts. T-1376: silence and depth p .0002, length p .022, where its rule asks for .017. T-1387: still not shown. [T-1229](../../theories/current/companion-stop.md): 1.27 minutes both times, p .035 after .038. T-1930: strangers in step pass for companions in 55% (scatter), 32% (slide) and 4% (shuffle) of studies, before 52, 30 and 5%. T-1362 waits for five silent minutes, not eight. With six it is 14 of 37. T-1351 uses no such limit. [six_minutes.py](six_minutes.py) runs them.

**Corrected:** an earlier version of this page said that T-1362 gave the same 14 of 38 with six minutes. Our program had not changed the limit which that test uses.

## How sure

- **Six minutes is a choice after the score.** Another place with depth has to test it. Dominica has no gap between five and eight minutes, so it cannot tell the two limits apart.
- **Norway 2019 was a trial with sonar.** That can change how long whales stay up. It does not change whether a gap was a visit.
- **Do the records fit together?** Dominica: for 21 tags the depth listed with a click and the depth of the tag at that second differ by 1.4 m or less (median of each tag). Two tags were left out. `sw16_134a` (309 m) holds two deployments under one name. `sw16_115b` (8 m) shares the clock but has another scale of depth: times .987 the difference is 0.5 m, as @siriusfreak found. It has no gap over 120 s, so nothing changes with it. Norway: 0.08 to 0.24 m after one shift for each tag.
- **The errors known in S06 do not matter.** The raw files and those repaired with [#2428](https://github.com/DenisSergeevitch/whales2human/pull/2428) give the same Dominica gaps.
- **Second programs** ([Dominica](recount.py), [Norway](norway_recount.py)) work from the depth to the clicks and give the same counts. Claude wrote all of them. @siriusfreak [rebuilt the Dominica counts](https://github.com/DenisSergeevitch/whales2human/pull/2438) from the full records with separate code and got the same.
- The Azores, the Gulf of Mexico and the other places of the table are not checked.

## Run

Python 3.12.16, numpy 2.2.6, scipy 1.18.1, pandas. `clall.txt`, 24 prh files of S06, pinned in [inputs.sha256](inputs.sha256), and `Supplementary_data.Rdata` of S160W. Norway needs rdata 1.1.0 as well. A minute or two each.

```sh
python experiments/click-gaps/click_gaps.py "$D/clall.txt" "$D/S06"   # 119 of 119, 0 of 4, 122 of 122
python experiments/click-gaps/recount.py "$D/clall.txt" "$D/S06"
python experiments/click-gaps/long_pauses.py "$D/clall.txt"           # T-1376 without long pauses
python experiments/click-gaps/silent_dives.py "$D/clall.txt" "$D/S06"
python experiments/click-gaps/without.py experiments/hunt-together/hunt_together.py "$D/clall.txt"      # T-1351
python experiments/click-gaps/without.py experiments/first-click-cue/first_click_cue.py "$D/clall.txt"  # T-1362
python experiments/click-gaps/norway.py "$D/clall.txt" "$D/Supplementary_data.Rdata"          # 206 of 209, 80 of 128
python experiments/click-gaps/norway_recount.py "$D/clall.txt" "$D/Supplementary_data.Rdata"
python experiments/click-gaps/six_minutes.py 360 experiments/dive-memory/dive_memory.py "$D/clall.txt"   # also good-hunt, companion-stop, first-click-cue, strangers
```

For T-1667, copy `experiments/listener-map`, set `END` in its `data.py` to `{"sw15_078c": 16346, "sw14_119b": 9600}` and run `gap.py listener_map` and `gap.py trimmed` as in its [replay](../README.md#listener-map).

[Output](output.txt). Credit: Tiago A. Marques and the tag teams (S429C), Jacobs et al. and the Dominica Sperm Whale Project (S06, CC BY 4.0), the 3S project and the authors of S160W.
