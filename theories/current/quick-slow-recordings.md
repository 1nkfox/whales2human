# T-2733 · Quick and slow kinds of call tend to different recordings

**Sperm whales have quick kinds of call and slow ones. Off Greece the quick and the slow form of the most common call mostly keep to different recordings: 25 of 36 recordings hold only one of them, 11 hold both, on days when the family used both.** That was a planned test. Afterwards we saw a wider rule: in both parts of the Mediterranean two kinds of call share a recording the less, the more they differ in pace. **A second planned test then asked for the same off Dominica, among other whales, and it held** (rank correlation +.49, p .009).

**The Caribbean result is not firm.** It leans on one family of long calls. Without the pairs inside that family it is +.26, p .12.

2026-12-24 · exploratory, on spent recordings · @makifag with Claude Opus 5.6 · [#2733](https://github.com/DenisSergeevitch/whales2human/pull/2733) · [Plan](../../experiments/two-forms-apart/plan.md) and [second plan](../../experiments/two-forms-apart/plan-2.md), each before its score · [Replay](../../experiments/README.md#quick-and-slow-recordings) · [S782M](../../SOURCES.md#s782m-mediterranean-dialects), [S28V](../../SOURCES.md#s28v-caribbean-repertoires), [S01](../../SOURCES.md#s01-dominica-dialogues)

## First test: two forms of one call off Greece

The common call there is three clicks, a pause and a fourth. In its *close* form the first three clicks take under 100 ms, in its *slow* form over 200 ms ([#2681](https://github.com/DenisSergeevitch/whales2human/pull/2681)). We took the 14 days on which a family used both, 36 recordings with 382 such calls, 9 families.

K compares unlike pairs of calls inside a recording with those between recordings of the same day. 0 means that recordings do not matter, 1 that each holds one form only.

| | K (95% band) | p |
| --- | ---: | ---: |
| **Close and slow form** | **+.74 (+.42 to +.90)** | **.0002** |

**Kept apart, by the rule of the plan. We had expected +.1 to +.5, so our prediction failed.** Without any one day K is +.71 to +.80, without any one family +.67 to +.80. On one day of the family Zante a recording holds 22 slow calls and no close one, another holds 8 close ones and no slow one. In the 9 recordings with both forms and five calls or more, neighbors in the list are alike more often than after a shuffle (+.18, p .0002), so the forms come in runs there too.

## Not special to these two forms

*Seen after the first score, among several looks.*

| | Pairs of types | Middle K | Link of K with the difference in pace |
| --- | ---: | ---: | ---: |
| Eastern Mediterranean | 19 | +.21 | **+.77, p .003** |
| Western Mediterranean | 22 | +.56 | **+.75, p .001** |

The types are those of the authors. Pace is the mean gap between clicks. For p the paces are dealt anew among the types.

Other calls go along. On the four days off Greece with longer calls in both sorts of recordings, these open more slowly where the slow form is used, 237 to 390 ms against 83 to 241 ms, on all four.

## Second test: the Caribbean

Types come from the [S01](../../SOURCES.md#s01-dominica-dialogues) table and recordings from [S28V](../../SOURCES.md#s28v-caribbean-repertoires), joined call by call. 7,679 calls, 398 recordings, 31 pairs of types.

| | Link | p |
| --- | ---: | ---: |
| **Planned: K with the difference in pace** | **+.49** | **.009** |
| **Planned: the same, difference in number of clicks held fixed** | **+.53** | **.004** |
| Afterwards: without pairs inside the family 6i to 10i | +.26 | .12 |
| Afterwards: without this family at all, 14 pairs | +.31 | .17 |

**Holds by the rule.** The middle K is +.42, so most kinds keep apart to some degree. Without any one type the link is +.35 to +.61. But the long types 6i to 10i are alike in pace and also alike in kind, and they mix freely. Without those pairs the link is half as large and may be chance. So pace and likeness of kind are not parted here.

## Is it only that other whales were recorded?

Partly this can be asked where callers are numbered. In the dialogue table of S01, 8 days have at least two files and two callers in one of them, 87 callers with five calls or more. **Two callers of one file choose kinds of more similar pace than two callers of different files of that day** (p .006, on 6 of 8 days). So the callers of one file are alike in pace. This was unplanned, and it does not settle the question: they may be answering each other, or be one family while another family fills the next file. A call given to the wrong caller would make them look alike too.

## What this says and what not

- **Use.** One call says something about which kinds follow in the same recording. A test that deals calls over a day will find "links" that are only this. Whole recordings should be kept together, as [T-805](file-split.md) asks.
- **On the two forms off Greece:** they are kept apart as two situations would be. But so are kinds of call elsewhere, so this does not show that they mark two situations.
- **Known before.** T-805 found that the mix of types differs between recordings of a day. [T-1882](file-tempo.md) in the Mediterranean and, less surely, [T-1922](caribbean-orders.md) in the Caribbean asked whether the *same* kinds of call are quicker in some recordings than in others. New here is that the *choice* of kinds goes with pace.

## Limits

- Nobody wrote down what the whales were doing, or why a new file began. Resting, diving, distance or company could all set the pace.
- Off Greece all files of a day have the same coordinates in the table and no caller.
- The recordings have been used by many pages. New ones are needed for a firm answer.
- Types are sorted by their gaps. A type that is hard to tell from another would mix with it. Pairs with different numbers of clicks cannot be mistaken for each other in this way, and in the second test the number of clicks held fixed changes nothing.
- Nothing here shows that a whale hears or uses the pace.

**Next test.** On tags with depth: are the quick kinds commoner at one stage, such as the start of a dive, and the slow ones at another? **Prediction:** the mean pace of the kinds used differs between calls made within five minutes before a dive and calls made later at the surface, in the same direction in at least three quarters of tagged whales. It fails if the direction is split evenly.

A second program without shared code gives the same K, link and numbers of pairs in both tests ([first](../../experiments/two-forms-apart/results/check.txt), [second](../../experiments/two-forms-apart/results/caribbean-check.txt)). The same agent wrote both.
