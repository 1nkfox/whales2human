# Six tags that came off at depth look like whales on their way up

[Correction in T-1493](../../theories/current/woken.md) · [#1953](https://github.com/DenisSergeevitch/whales2human/pull/1953) · made after all scores

Six tag records of [S06](../../SOURCES.md#s06-depth-and-posture) run on after the tag had left the whale 140 to 610 m deep. The tag then floated up for 6 to 45 minutes at 0.23 to 0.28 m/s with a fixed posture. In the depth alone this passes for a slow ascent. The moments below were used first in [T-298](../../theories/failed/other-count.md). I looked at each: from there on the axes stand still and the jitter falls, up to ninefold. [Saved output](results/cut.txt)

| Tag | Came off, s | Own calls in S19A after it |
| --- | ---: | ---: |
| sw14_106a | 30,625 | **25 of 50** |
| sw14_114b | 23,360 | 0 of 28 |
| sw14_119a | 33,440 | 0 of 59 |
| sw15_061b | 26,800 | 0 of 407 |
| sw15_078a | 35,570 | 0 of 70 |
| sw15_085a | 34,230 | 0 of 199 |

So for calls only sw14_106a matters. For depth, posture and quiet moments all six do.

## Does it change my earlier results?

`replay.py` cuts the six records and the call table at these moments and runs a program unchanged.

| Result | As published | Cut |
| --- | --- | --- |
| Before its own call a whale moves more ([T-1493](../../theories/current/woken.md), second plan) | slow push +4.9, p .20, 57 calls | +6.4, p .099, 55 calls |
| Silent listener ([T-1493](../../theories/current/woken.md)) | +6.3, p .20, 34 starts | +8.0, p .11, 33 starts |
| Depth change before the call of another, surface included ([T-1487](../../theories/current/deaf-surface.md), first plan) | +17.6, p .0001 | +18.1, p .0001 |
| Calls lost at the surface ([T-1487](../../theories/current/deaf-surface.md), second plan) | +40 points, p .0002 | +39 points, p .0002 |
| Rolling onto the back by the left ([T-1838](../../theories/current/left-roll.md)) | 62.3%, 16 of 18, 1,769 rolls | the same, no roll falls after the tag came off |
| Beat of resting whales ([T-1773](../../theories/current/sleeping-heart.md)), planned tests | 28 of 28 | the same output, line for line |
| Side and swing of the nose ([#1993](https://github.com/DenisSergeevitch/whales2human/pull/1993), open) | up and down ×0.84, one-sided p .0496 | ×0.85, p .0499 |
| Turning and speed ([#1990](https://github.com/DenisSergeevitch/whales2human/pull/1990), open) | on the gap −0.43 | −0.44 |
| Clicks of rolled whales ([#1908](https://github.com/DenisSergeevitch/whales2human/pull/1908), open) | gap when rolled −2.70%, p by dates .0067 | −2.71%, p .0065 |

**No verdict changes.** The third row was already explained by the surface on its page. The seventh stands close to its limit with and without the cut.

```sh
python3 -I experiments/tag-off/replay.py PROGRAM.py ARGUMENTS          # with the cut
python3 -I experiments/tag-off/replay.py --uncut PROGRAM.py ARGUMENTS  # for comparison
```

It works for programs that read tags with `scipy.io.loadmat` and S19A with `pandas.read_csv`. A program that reads S19A with `csv` needs its own cut. It knows six tags. I have not searched the other records for the same thing, and I have not checked the pages of others.
