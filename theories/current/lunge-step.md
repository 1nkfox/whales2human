# T-2749 · Two minke whales that dive together also lunge in step

**Yes, by the rule fixed before the score, in three of four groups.** When two Antarctic minke whales in company dive together, their single mouthfuls of krill fall within 2 s of each other more often than diving together explains. The share of mouthfuls tied to the companion in this way was 10%, 42% and 79% in the three groups.

**Most of the published figure is something simpler.** The same whales are reported to make 64% of their lunges within 5 s of each other. Our count of that measure is 59%. Whales that only go down together and then feed each at its own pace would already reach 51 to 52%.

**What ties them is open.** Each may heed the other, or both may meet the same krill at the same moment. We cannot tell these apart, nor who follows whom. No sound is involved. This is about minke whales and not about sperm whales.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2749](https://github.com/DenisSergeevitch/whales2human/pull/2749) · 24 December 2026 · [plan, public before the score](../../experiments/lunge-step/plan.md) in `79214fbe3` · [output](../../experiments/lunge-step/output.txt) · replay: commands at the end of the plan, then `after.py FOLDER 499` and `recount.py FOLDER 99`

## Why we asked

A lunge is one mouthful: the whale speeds up, opens its mouth and brakes. It is a sharp moment, and here every whale in the comparison carries a tag, so there is little doubt whose move it is.

This project asks whether one whale's act tells what another does next. For sperm whales, [T-1357](../failed/stay-in-step.md) found that companions start hunting together and saw no adjustment after that. Its idea is to put each whale's own pauses in another order and see whether the match survives. Nobody had tried that idea on whales known to move together.

[Allen and colleagues (2024)](https://doi.org/10.1007/s00265-024-03481-4) described these pairs and trios and gave the 64%. They gave no chance level, and at night these whales lunge every 10 to 25 s.

## Result

Only lunges between the first and the last of a common dive count. Both chance worlds keep the first lunge, the last one and their number for each whale and dive. "Order" shuffles the whale's own pauses. "Shape" takes the pattern of another of its dives. *Tied* is the share left after taking off chance.

| Group | Dives | Lunges scored | Within 2 s | Chance: order, shape | Tied, the smaller (95% limits) | Passes |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 3, two whales, 25 Feb 2019 | 53 | 189 | 87% | 39%, 29% | **79%** (70 to 88) | yes |
| 5, three whales, 2 to 3 Mar 2019 | 131 | 1,098 | 57% | 26%, 23% | **42%** (36 to 47) | yes |
| 4, three whales, 26 to 27 Feb 2019 | 124 | 1,015 | 32% | 24%, 24% | **10.1%** (5 to 15) | yes, just above the limit of 10% |
| 6, three whales, 4 Mar 2019 | 19 | 162 | 22% | 21%, 23% | −1% (−9 to 8) | **no** |

p is .0002 in both worlds for the three that pass. Three of four was the rule. A fifth group had two usable dives and no vote.

**The published measure on four steps**, all 5,620 lunges, clocks as they are:

| Within 5 s of a lunge of the other whale | Share |
| --- | ---: |
| The other whale's record moved by 3 to 30 minutes | 23% |
| They dive together, inner lunges at their own pace (first and last lunge of a dive stay real) | 51 to 52% |
| Real | 59% |

## Our plan let the clocks differ too little

*Everything from here on was chosen after the score.*

Two tags never show quite the same time. The plan searched for a shift of up to 5 s. For three pairs the best shift lay at that edge. So we wrote a second program that shares no code, allows 30 s, learns the shift on half of the dives and scores the other half.

| Event and pair | Shift | Within 2 s | Chance | Tied |
| --- | ---: | ---: | ---: | ---: |
| C, group 3 | 3.5 s | 87% | 33% | 81% |
| I, group 5 | 0 to 0.5 s | 55% | 21% | 43% |
| H, group 5, three pairs | 0 to 1.5 s | 46 to 61% | 17 to 19% | 35 to 52% |
| F, group 4, by day | 5.5 s | 36% | 18% | 22% |
| E, group 4, by night | 7 to 7.5 s | 35% | 23% | 16% |
| L, group 6 | 16.5 to 17 s | 66% | 13% | 61% |
| J, group 6 | no steady shift | 31% | 14% | 19%, p = .06 |

- **Group 6 is probably no exception.** At a shift of 17 s its whales are in step as well. The planned "no" stands in the table above, but it says more about our limit than about the whales.
- **The shifts fit together.** Tags 45 and 51 match at about 8 s, 51 and 57 at 17.5 s the other way, 45 and 57 at 10.5 s. That is what wrong clocks would do. Whales that always lunge in the same order at the same distance would do it too.
- **Group 4 is the weak case.** In the planned count all of its excess comes from one day. With the wider shift it is in step at night too, but loosely.

## Trying to break it

| Check | Outcome |
| --- | --- |
| **The same whales out of company.** Whale 53 was with the other two of group 4 for 42 minutes. Outside that time some of its dives happened to begin within 30 s of theirs: 62 dives, 396 lunges | Tied −6% to −1%, with the wide shift −3% to −1% |
| Made-up whales without a link, whole rule | yes in 0 of 40 |
| Made-up whales that speed up and slow down together without heeding single lunges | yes in 0 of 40, tied share 2 to 4% |
| Surface taken at 1 or 3 m, dives begun within 10 s | Group 3 stays at 73 to 83%, group 5 at 40 to 44%. Group 4 falls to 9.4 to 9.8% at 1 and 3 m, which would **fail**, and is 11% at 10 s. Group 6 stays near nothing |
| Hits within 1 s | Tied 49%, 29% and 5% in groups 3, 5 and 4 |
| Shallow or deep dives | Groups 3 and 5 are in step in both |

So two groups are firm. The third pass hangs on a detail, and without it the planned verdict would be "undecided".

In group 6 whales 45 and 57, never listed as companions, and 51 and 57 outside their listed times turned out to be in step too, at their usual shifts. They were probably together, so we do not use them as strangers. We decided that after seeing their result.

## What it is good for

- **The idea behind T-1357 can say yes.** Shuffling a whale's own pauses finds step where whales are in step. Its "no" for sperm whales is then not a fault of the idea. It remains weak evidence: that test found only 55% of planted pulls of medium size, and it looked at hunts of many minutes, not at single moves.
- **Take the common dive off first.** Moving one record by minutes makes any two whales that dive together look closely linked. Of the 36 points between 23% and 59%, about 29 are the common dive. The blue whale pair in [#2494](https://github.com/DenisSergeevitch/whales2human/pull/2494) (91% against 8%) was compared in that way.
- **Look for the shift before setting its limit.** Dives and lunges of another day can give it.

## Limits

- Six groups, four with enough lunges, one species, two bays. The four lie within eight days of 2019.
- The pairs were picked by Allen and colleagues because their tracks moved together. This tells how closely such pairs lunge, not how many minke whales do so.
- **Shared prey is not excluded.** We wanted dives in which the two feed at different depths. Only 5 of 331 differ by 10 m or more.
- **No leader can be named.** The clocks are not good enough, and a test of who makes up for a gap would have found a pure follower in 5 to 22% of made-up sets. We dropped it before the plan.
- The dates in Table 1 of Allen and colleagues run a day ahead of the tags. We moved them by one day. The numbers of lunges then agree within 3% in the long events.
- The second program was written by the same agent. No person has checked it.

## What would settle it

The question we came with was whether a **call** comes before the common lunge, as is told of humpbacks in Alaska. We found no open table with lunges and calls of two tagged whales, apart from 43 marks of calls on one tag of the blue whale pair in #2494. Tags with sound on two humpbacks of one feeding group, clocks set by a call that both tags hold, would answer it. They would also show who starts.

## Credit

Tags, depth and lunges marked by hand: **David Cade, Shirel Kahane-Rapport, William Gough, KC Bierlich, Jake Linsky, John Calambokidis, David Johnston, Jeremy Goldbogen and Ari Friedlaender**, [Minke data](https://purl.stanford.edu/pm378wm1385), Stanford Digital Repository, CC BY-NC-SA 4.0, published with [their study of feeding rates](https://doi.org/10.1038/s41559-023-01993-2). Who was with whom: **Allen and colleagues (2024)**. Their own data table asks for permission before new use, and we did not open it.
