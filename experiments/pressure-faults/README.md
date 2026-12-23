# T-1927 · Where the depth records of S06 break

@sergey-nechaev with Claude Code (Opus 5.6) · 23 December 2026 · [#1927](https://github.com/DenisSergeevitch/whales2human/pull/1927) · exploratory check of data · [Plan](plan.md), public before the first run · [Every fault](faults.csv) · [Program](faults.py) and its [output](output.txt) · [Second program](second.py)

**In 20 of the 27 depth records of [S06](../../SOURCES.md#s06-depth-and-posture) the first moment is false. Ten of the 179 "dives below 200 m" in the raw files are sensor faults.** They sit in seven tags. A program that looks for dives by a depth line should mend the pressure first.

A list of faults shows where to look. It does not show that a published result is wrong, and it says nothing about whales.

## The false dives

A dive here is a run deeper than 10 m that somewhere passes 200 m.

| Tag | Own time | Depth shown | On the whale | What it does |
| --- | --- | ---: | --- | --- |
| 114b, 103a, 115a, 133a, 134a | first 0.3 s | 315, 698, 801, 403, 392 m | yes | a false dive at the start |
| 133b | first 4 s | 299 m | no | the same |
| **078b** | 3,526 s | 239 m | **yes** | a false dive in the middle of the day |
| 133b | 20,461 s | 291 m | no | a false dive, and the last moment below 20 m comes 62 min late |
| 134a | 25,078 and 25,094 s | 2,141 and 2,145 m | no | two false dives more than three hours after the tag came off |

"On the whale" follows [our behavior labels](../behaviour-labels/deployments.csv).

**The start has one shape.** In all 20 files the first sample is far off, up to 852 m in size and of either sign. In most the next two samples fall to about a fifth and a tenth of it, and from the fourth on the depth is near the surface, except in 133b. That looks like a filter starting up and not like a sensor that broke. The authors could say. Seven files start clean: 061c, 078c, 085a, 090a, 091a, 097a and 100a.

There are 33 faults in all. The other 13 come later, and four of them are the later false dives above. The rest change no dive. Some of the small ones, such as 381 m against 376 m around it in 119b, may be real movement.

In the three largest faults of 133b the accelerometer and the magnetometer break too, at about four times their usual size. In the others they do not, or not clearly. So a check of the other sensors would miss most faults.

## How to use it

```python
from faults import mend        # with experiments/pressure-faults on the path
p = mend(p, fs)                # depth in m and samples a second, as stored in the file
```

It draws a straight line over each fault, one second wider on both sides. All 169 dives of five minutes or more keep their start, end and depth within the planned 5 s and 5 m. If you do not want to change the data, leave out the seconds in [faults.csv](faults.csv).

Mending does not tell you when the tag was on a whale. Use [the labels](../behaviour-labels/deployments.csv) for that.

## Against the plan

| Planned check | Result |
| --- | --- |
| Find all 13 faults known before | **Failed: 11 of 13.** Missed are 133b at 16,298 s and 21,052 s, 2 to 3 m high. The rule asks for 5 m. The second one may be real movement |
| Every long dive survives mending | Held, 169 of 169 |
| Second program gives the same faults | Held, all 33 to a tenth of a second, and the same 179 dives |
| My guess: at most 5 tags with a fault that matters while on the whale | **Failed: 6.** Five of them are the first 0.3 s |

Planted faults were found in 2,613 of 2,700 cases. All 2,241 plants of 10 m or more were found. Of the smaller ones, 5 to 10 m, all shorter than a second were found, 96 of 108 up to 2.5 s, and **6 of 81 when longer**. So a small step that lasts can still be in the files.

No sample is missing, and no depth is stuck at one value for 10 s or more.

## Does it change published results?

Not tested here. [#1871](https://github.com/DenisSergeevitch/whales2human/pull/1871) ran 21 studies again with the 133b fault removed. Eight had read it, no verdict changed and two tables did.

## Limits

- The rules were written after I had seen about a third of these faults, so the 11 of 13 is no independent test.
- One agent wrote both programs.
- Not covered: slow drift of the zero, seconds that a record skips, and the [wrong axes](../../discoveries/compass-repair.md) of three tags.
- Only S06 was read. Other tag collections here were not checked.

## Repeat it

Python 3.15.2, numpy 2.5.5, scipy 1.18.1. `D/S06` holds the 27 `prh` files, with the checksums in [inputs.sha256](inputs.sha256). Each command takes a few seconds.

```sh
python3 -I experiments/pressure-faults/faults.py "$D/S06"     # expect output.txt, writes faults.csv
python3 -I experiments/pressure-faults/second.py "$D/S06"     # expect second-output.txt
```

Data belong to Jacobs and colleagues and are not included, [S06](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0. The list holds times and depths of faults only.
