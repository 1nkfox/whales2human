# T-1512 · When does silence in a tag table mean silence?

**Between 2 and 200 m, nearly always, for a whale close by. Even a call that overlaps the wearer's own is listed: 30 of 30.** So the scarcity of overlapping calls is not made by the wearer's clicks hiding them. At the surface and in deep dives the table says almost nothing, and that is about four fifths of the time.

2026-12-22 · exploratory · @boris-timofeenko · [#1512](https://github.com/DenisSergeevitch/whales2human/pull/1512) · [Plan](../../experiments/covered/plan.md) frozen in [b2a023b](https://github.com/boris-timofeenko/whales2human/commit/b2a023b2337806594be422e4b01b9e9d9e50272c) before any listed or missing call was compared with the wearer's calls · [Output and commands](../../experiments/covered/README.md)

## Do the wearer's own calls hide the calls of others?

Whales seldom start a call while another one calls or just after ([T-465](own-cycle.md)). Several pages leave one plain explanation open: the wearer's clicks are the loudest on its tag, so a call beneath them may never enter the table ([T-105](entry-phase.md), [T-208](own-tag-reply.md)). A second tag on the same date can tell. It lists the calls of its own wearer whatever the first tag hears.

| Calls of the second wearer, first tag at 2 to 200 m | Listed on the first tag too | With the same number of clicks |
| --- | ---: | ---: |
| **Overlapping a call of the first wearer** | **30 of 30** | 28 of 30 |
| Up to 2 s after one | 17 of 17 | 17 of 17 |
| All others | 143 of 143 | 138 of 143 |

The planned test asked for the same number of clicks. The difference is −4 points (−13 to +5), one-sided p = .35, on three dates. By the plan, a loss of 20 points is excluded, so **overlaps are listed well**. With 30 of 30, the share listed is at least 88% (95% interval, if calls were independent).

A second program with its own clock finds 26 of 26 overlapping calls and 155 of 155 others on the same three dates. A fourth pair in it, 078a and 078b, has no reliable clock and is not used.

**A trap for the next reader.** Among calls of *other* whales listed on the second tag, 23 of 100 overlapping ones seem to be missing. In 22 of these the start and end agree within 0.15 s with the first wearer's own call. They are most likely that same call, noted with another number of clicks. Without such cases it is 49 of 50.

## Where the table is silent

This part was looked at after the planned test.

| First tag | Second whale | Listed on the first tag |
| --- | --- | ---: |
| 200 to 400 m | within 50 m of its depth | 19 of 22 |
| 200 to 400 m | more than 200 m apart in depth | 0 of 5 |
| deeper than 400 m | more than 200 m apart in depth | **0 of 54** |

[T-877](depth-credit.md) found before us that a call is listed on two tags only when both whales are at nearly one depth. New here is the number of calls that were there to be listed. We cannot say whether the call was too faint, covered by the whale's own sonar, or whether analysts skipped the hunts. The 59 calls come from three dates and from few bouts, 40 of them on one tag.

| Depth of the tag, while worn | Hours | Share of time | Listed calls | Per hour |
| --- | ---: | ---: | ---: | ---: |
| shallower than 1 m | 33.6 | 20% | 75 | 2 |
| 1 to 2 m | 1.0 | 1% | 118 | 124 |
| **2 to 200 m** | **29.9** | **18%** | **3,042** | **102** |
| 200 to 400 m | 15.6 | 9% | 248 | 16 |
| deeper than 400 m | 86.6 | 52% | 4 | 0.05 |

All 22 tags of 2014 to 2016. *Worn* is the time between the first and the last moment deeper than 20 m. Whales do call mostly in the upper 200 m, as others have reported. **How much of the emptiness elsewhere is silence cannot be read from these tables.** The surface was tested with two tags in [#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487).

## What to do with it

- Turn-taking and overlap can be studied at 2 to 200 m without fear that overlapped calls of a nearby whale are lost.
- "No call was heard" should not be used when the listener is shallower than 1 m or deeper than 200 m.
- A comparison of calls with random moments of a whole recording compares, for the most part, 18% of the time with the other 82%. Draw the random moments from the same depths.

## Limits

- Three dates, and one of them, 091, gives 18 of the 30 overlapping calls. [T-208](own-tag-reply.md) found that its two tags cannot be told apart from one source. Without 091 it is 12 of 12, which allows a loss of up to a quarter.
- The two whales were close. Faint calls of distant whales under the wearer's clicks were not tested.
- One team listed both tags. If one table was filled in with the help of the other, the agreement is too good. That the same tables miss most calls at the surface speaks against it.
- Tables were compared, not sound.

**Next.** Listen to the first tag at the times of the 54 calls that it does not list below 400 m. If they can be heard, the tables can be completed.
