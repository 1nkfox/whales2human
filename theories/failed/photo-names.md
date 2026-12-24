# T-2547 · A photograph shows which sperm whale dived. Do its clicks name the same whale?

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2547](https://github.com/DenisSergeevitch/whales2human/pull/2547) · 24 December 2026 · [Plan](../../experiments/photo-names/plan.md), public before the score ([3428026](https://github.com/NikitaZhidkov/whales2human/blob/342802636a78bc386f623eaef7ecd506215ba107/experiments/photo-names/plan.md)) · [Output](../../experiments/photo-names/output.txt)

**Not shown.** The clicks named the photographed whale in 48% of cases. Shuffled names reach 30% (p = .084, we had asked for .02). A name tag as sharp as the field often assumes should have given about 74%.

**The published naming rule hardly works on these numbers.** On 32 dives it refused to answer 28 times, was right once and wrong three times.

**This does not prove that the tag is useless.** The whales of one family turned out more alike in size than our plan assumed, so the test was weaker than we had said.

## Why ask

A sperm whale's click is a short row of pulses. The time between two pulses (pulse interval, IPI) grows with the size of the head, so researchers use it to tell callers apart. In the Dominica coda table the callers of 2005 to 2010 were named by this rule ([Gero and others 2016](https://doi.org/10.1098/rsos.150372)): the interval lies within 0.05 ms of the whale's own, and every other whale present is at least 0.1 ms away. Others warn that whales closer than about 0.2 ms cannot be told apart ([Bøttcher and others 2018](https://doi.org/10.1121/1.5047657)).

Many results in this project need to know who called. A fair check needs a name that does not come from the sound. [T-1950](../../experiments/caller-truth-screen.md) looked for such data on codas and found none.

## What is new

Two open archives fit together by the second, and we found no earlier page that joins them.

- **Sound:** 105 recordings of 2015 and 2016 made where a whale had just dived, with the interval of each click ([Mevorach and others 2025](../../SOURCES.md#s120-dominica-pulse-intervals)). The table does not say which whale.
- **Photographs:** tails of named whales as they go down ([Konrad and others 2018](../../SOURCES.md#s1645b-dominica-sighting-records)).

In 2016, 49 of 59 recordings start 20 to 80 s after a tail photograph. When the clocks are shifted by more than five minutes it is 7 at most. In 2015 the recorder runs three hours ahead of the camera. **62 of the 105 recordings get one name.**

These are hunting clicks, not codas.

## Result

A recording counts if its intervals agree well enough with each other. That leaves 39, of which 32 can be scored: 9 whales, 4 families, 23 whale-days, 16 dates. The name is that of the family member whose interval on *other* days is nearest.

| | Found | Sharp tag, planned forecast | No tag |
| --- | ---: | ---: | ---: |
| **Named right** (average of whale-days) | **48%** (33 to 64%) | 74% | 30% |
| Middle distance from the whale's own interval | 0.055 ms (0.025 to 0.125) | 0.04 ms | 0.06 to 0.17 ms |

Ranges are 90%, whole whales drawn again. **Test A: NO MARK SHOWN. Test B, how tight the tag is: OPEN,** and by the plan it is not read.

| Family and year | Dives named right |
| --- | ---: |
| R, 2015 | 5 of 5 |
| F and U, 2015 and 2016 | 5.5 of 10 (one tie) |
| A, 2016 | 4 of 7 |
| **J, 2015** | **0 of 7** |
| J, 2016 | 2 of 3 |

All rows that the plan promised:

| Variant | Dives | Named right | Shuffled | p | Rule: right, wrong, refused |
| --- | ---: | ---: | ---: | ---: | ---: |
| **As planned** | 32 | **48%** | 30% | **.084** | 1, 3, 28 |
| Looser gate (0.3) | 44 | 54% | 27% | .001 | 6, 2, 36 |
| Stricter gate (0.5) | 21 | 55% | 34% | .097 | 1, 0, 20 |
| No gate on agreement | 56 | 42% | 28% | .052 | 8, 5, 43 |
| References of the same year | 26 | 52% | 35% | .12 | 1, 2, 23 |
| Another way to measure (autocorrelation) | 24 | 17% | 32% | .90 | 0, 4, 20 |
| 2016 only | 7 | 40% | 33% | .42 | 0, 0, 7 |
| 2015 only | 19 | 57% | 36% | .11 | 1, 2, 16 |

One row reaches p = .001. With the planned row it points to a weak tag: about half right where chance is about a third. It was one of seven side lines, so we do not call it a yes.

## Why it falls short: checks chosen after the score

[Output](../../experiments/photo-names/after.txt)

- **Whales of one family are too alike.** Only 3 of 15 whales are 0.1 ms or more from every other member of their family. So the rule must refuse most of the time, however steady a whale is.
- **Our plan overstated the power.** It took the spread between whales from tagged whales of several families (0.27 ms). Inside these families it is about 0.11 ms. With that spread a sharp tag is found in 63% of tries, not 94%, and a score as low as ours comes up in 19% of them.
- **One whale's readings jump.** Seven recordings after dives of Jocasta (5987) give 3.01 to 3.54 ms. Her codas on two tags lie at 3.46 and 3.49 ms.
- **Reading errors alone may do this.** Two halves of one recording differ by 0.040 ms in the middle case and by more than 0.1 ms in a third of them. Two days of the same whale differ by 0.092 ms. We cannot say how much is the reading, how much the whale, and how often another whale was heard.
- **The verdict does not hang on one whale.** Without any one of them 43 to 52% are right. The median of each recording instead of the peak gives 63% right, p = .007. Ten dives with no other tail photographed within 15 minutes give 11%.
- With only the whales photographed that day as candidates, the rule is wrong 3 times, never right, and refuses 26 times.

**Codas against clicks (planned, describes only).** For 14 tags the wearer has a named dive on another day. The wearer's codas lie nearest to its own clicks on 9 of 14. In 13 of 14 the codas read *higher* than the clicks, by 0.01 to 0.24 ms. The published rule compares exactly these two, so an offset between them matters. The labels of the tags rest partly on the same interval, so this is no independent proof.

## What this does not say

- **It does not show that callers in the coda table of 2005 to 2010 are wrong.** Those intervals were measured with other tools and years earlier, when the young were smaller. We could not get the list of intervals behind those names, which is in the paper's supplement.
- It does not refute a loose tag. The planned test finds one in only 33 to 58% of tries.
- A photograph names the whale that dived beside the boat. It does not prove that the clicks are hers. The authors chose single whales, but others hunt nearby.
- Other families may differ more in size, and a mature male surely does.

## What to use

- Do not name single whales inside a family from the click intervals of this table.
- The 62 names are worth keeping. With the sound files, which the authors give on request, the intervals could be measured again with one tool, and the same names would then test the rule properly.

## Corrections to the plan

- It says that 11 tags have a wearer with a named dive on another day. It is 14 tags of 8 whales.
- "Within 0.1 ms" is unclear for values with two decimals that lie exactly 0.1 away. We count them as within. The program was exact only to rounding, and one recording depends on it. Without such values: 30 dives, 48% right, p = .05. The verdict is the same.

**Recount:** a [second program](../../experiments/photo-names/recount.py), written by the same agent from the words of the plan, gives the same 32 dives, 47.8% and 0.055 ms, p = .097. The rounding question came up there. No other person has checked this.

## Replay

```sh
python3 -I experiments/photo-names/names.py score IPI_dataset.xlsx PHOTOS.xlsx S19A.csv
python3 -I experiments/photo-names/recount.py IPI_dataset.xlsx PHOTOS.xlsx
python3 -I experiments/photo-names/after.py IPI_dataset.xlsx PHOTOS.xlsx S19A.csv 300
```

File versions are in the [plan](../../experiments/photo-names/plan.md#data). No source rows are copied except the peak interval, date and photographed whale of the 39 recordings.

## Credit

Recordings and intervals: **Yaly Mevorach, Shane Gero and colleagues**, Project CETI. Photographs and names: **Christine Konrad, Timothy Frasier, Hal Whitehead, Shane Gero** and the Dominica Sperm Whale Project. Tags: [S19A](../../SOURCES.md#s19a-retagged-deployment). Earlier work on the interval as a tag here: [T-71](../current/voice-marker.md).
