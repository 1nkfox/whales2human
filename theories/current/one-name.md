# T-2595 · Does one caller number stand for one whale?

[#2595](https://github.com/DenisSergeevitch/whales2human/pull/2595) · @NikitaZhidkov with Claude Code (Opus 5.6) · 24 December 2026 · exploratory, reused recordings

**Not across conversations.** On the tag of 2 March 2015, the numbers of the whales without the tag start again at 2 in each conversation. Four files of the dialogue table hold several conversations each, one of them 31. In those files "number 2" is many whales.

**One result leans on this: [T-1752](joint-switch.md), whether two voices change their kind of coda together.** Half of its 3,164 pairs contain a step from one conversation into another. Read by conversation, its planned "not shown" (p .75) becomes a borderline "found" (p about .045). **We do not claim that voices change together.** Cutting the files at wrong moments gives such a p in 25 of 100 draws.

**Our own planned question is undecided.** We asked if the numbers hid a joint change on 2 March 2015. Read by conversation, the correlation there is −.005 (−.106 to +.093). That is neither the +.089 of the other dates nor clearly less.

## Why it matters

A *coda* is a short pattern of clicks. The tables give each coda a caller number: 1 for the whale that wears the tag, 2, 3, 4 for the others. Whoever follows "number 2" through a file assumes that it is one whale.

@crimeacs [found](https://github.com/DenisSergeevitch/whales2human/pull/2524#issuecomment-8021682523) that number 2 in file `sw061b00` seems to hold two voices. The table itself gives a simple reason. The file holds 37 conversations, which the annotators numbered in the column `Bout`.

## Do the numbers start again?

**Yes, by two signs.**

**The numbers have no gaps.** In all 35 conversations of that file with other whales, the numbers are 2, or 2 and 3, and so on. No conversation has a whale 3 without a whale 2. In 45 of 51 pairs the lower number also starts first. We saw this before the plan, so it is a count and not a prediction.

**The sound does not follow the number.** Each click holds several pulses, and the time between them follows the size of the whale's head. We compared the middle value of a number in one conversation with that in another. "Alike" means within 0.10 ms.

| Two conversations of one tag | Tag of 2 March (`sw061b`), over 30 s apart | The same, under 30 s apart | Other tags, over 30 s apart |
| --- | ---: | ---: | ---: |
| The wearer with herself | 517 of 517 (100%) | 11 of 11 | 420 of 472 (89%) |
| **The same other number** | **279 of 1,092 (26%)** | 11 of 32 (34%) | 360 of 678 (53%) |
| Two different other numbers | 301 of 1,292 (23%) | 8 of 37 (22%) | 246 of 586 (42%) |

By the rule fixed in advance this reads "numbers start again": 26% is less than 10 points above 23%. The table often misreads the pulse interval of whales without the tag ([T-748](audio-ipi.md)), so even one whale would not reach 100%. The comparisons are not independent: one conversation enters many of them. On the other tags the same number agrees 11 points more often. There a number may sometimes stay with a whale, but it is not safe to assume it.

**Where it matters.** In all other files of the dialogue table one file is one conversation.

| File in S01 | Conversations |
| --- | ---: |
| `sw061b002` | 3 |
| `sw061b003` | 31 |
| `sw061b004` | 3 |
| `sw100b003` | 3 |

The retagged table (S19A) merges the first three into `sw061b00`.

## What happens to T-1752

It follows each number from one coda to the next and asks if two numbers change their kind of coda at the same time. We ran its program unchanged, with a conversation in place of a file. The [plan and program](../../experiments/one-name/plan.md) were pushed in `2de140993`, before the score.

| | Pairs | Correlation (95% range) | p |
| --- | ---: | ---: | ---: |
| By file, as published: all dates | 3,164 | −.023 (−.050 to +.088) | .75 |
| By file: 2 March 2015 | 2,390 | −.060 (−.167 to +.014) | .95 |
| By file: other dates | 774 | +.089 (+.023 to +.158) | .003 |
| **By conversation: 2 March 2015, our planned test** | 826 | **−.005 (−.106 to +.093)** | **.51** |
| By conversation: all dates | 1,590 | +.049 (−.018 to +.117) | .04 |
| By conversation: other dates | 764 | +.108 (+.029 to +.187) | .006 |

- **Planned verdict: undecided.** A "no" needed the range to end less than .089 above chance. It ended at .097.
- **The negative value of 2 March came from the long steps.** The 1,545 pairs there with a step across conversations give −.104. The other 845 give +.020 (p .34). We looked at this after the score.
- **"Not shown, p .75" can no longer count as evidence against a joint change.** Half of it was steps between conversations.

- **The other planned checks change nothing.** Leaving out one conversation gives −.044 to +.021. Without joint changes that wrong credits could make, 2 March stays at chance (−.136, after rotation −.120, p .64).

### Why the new p of .04 is no finding

- **Wrong cuts do nearly as well.** The planned control cuts the same files at as many other moments. On 2 March it gives −.017 on average, and 69 of 200 draws reach our −.005 or more. Over all dates (checked after the score) the average is +.038, and p is below .05 in 25 of 100 draws. Much of the change comes from cutting long files, not from cutting them at the right places.
- **It is not independent.** The other dates were known to be positive, and they supply about half of the pairs.
- **It is borderline.** With 20,000 rotations p is .044. Pauses in place of the annotators' conversations give .057 (cut at 10 s), .11 (20 s) and .39 (30 s).
- **A few wrong credits could make it.** If two overlapping calls in 20 are credited the wrong way round, made-up whales without any link give p below .05 in 22% of tables.

## Which other results fall?

We ran two more that compare numbers within a file, after the score. **Both stand.**

| Result | By file | By conversation |
| --- | --- | --- |
| [T-1560](agreement-scale.md): whales of one episode use the same kind of coda, whether or not one has just called | .516 within 5 s, .510 elsewhere in the episode | .515 and .512, same verdict |
| [T-1866](tempo-agreement-scale.md): codas of two whales within 5 s are closer in tempo than over 15 s apart | +.052 (+.020 to +.092) | +.044 (+.012 to +.087) |

T-1866 lists one whale under two numbers as an open explanation. We did not test that.

## Does this explain the two voices in number 2?

**Only in part.** Between 20 and 60 minutes after second 14,400, number 2 sounds like the wearer in 16 of 192 codas alone (8%), but in 44 of 83 that overlap with hers (53%). If we compare only inside conversations that have both sorts, the lone codas predict 15 of 77 overlapping ones, and there are 44. Most of these come from conversations 33 and 37, with 4 and 6 lone codas to compare. So a gap remains, and it rests on few lone codas.

## What to do

**Follow a number only inside one conversation.** For S19A use `Tag` with `Bout`. For the four S01 files above, take `Bout` from S19A by tag and time. The project's rule that a number is "local to a deployment" is too generous.

## Could the test have seen it?

On [made-up whales](../../experiments/one-name/synth.txt) with the real timetable, a joint change about as strong as on the other dates was found in 76% of tables. Without a link it gave a false yes in 4.8%, and in 8.5% if all whales share a mix of kinds that changes every minute. Reading by file cut a planted link by more than half (+.093 to +.038). It also gave false alarms in 20% of tables where each conversation only had its own mix of kinds. So the files could both hide a link and invent one.

## Limits

- Part of the answer was visible before the plan: the gapless numbers, and the pulse intervals of this file by eye.
- 2 March 2015 is one date and one group of whales. The rule on numbers is shown for its tag. For other tags the evidence is weaker.
- We did not measure how often a number holds two whales *inside* a conversation, or how often one whale has two numbers.
- The conversations are the annotators' own. If a whale kept its number over a short pause, our cut threw good steps away.
- 78 of 3,472 calls are missing from S19A. We gave them to the conversation nearest in time.
- We checked three results. Many other programs read these files, and we did not go through them.
- Our [second count](../../experiments/one-name/check.txt) shares no code but was written by the same agent. It checks arithmetic, not design.
- Nothing here shows that a whale heard or answered another.

**Next test.** The frozen two-voice rule of T-1752 on new dates where the caller of each coda is known, with conversations as the unit.

## Run it again

```sh
D="$HOME/whales2human-inputs"
S01="$D/S01/sperm-whale-dialogues.csv"; S19A="$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/one-name/one_name.py counts "$S01" "$S19A"
python3 -I experiments/one-name/one_name.py synth  "$S01" "$S19A" 200   # about 20 minutes
python3 -I experiments/one-name/one_name.py score  "$S01" "$S19A"       # about a minute
python3 -I experiments/one-name/after.py "$S01" "$S19A"                 # chosen after the score, 3 minutes
python3 -I experiments/one-name/check.py "$S01" "$S19A"                 # second count
```

Needs NumPy (run with Python 3.14.3 and NumPy 2.5.5). [Counts](../../experiments/one-name/counts.txt) · [score](../../experiments/one-name/output.txt) · [later checks](../../experiments/one-name/after.txt).

Data: [S01](../../SOURCES.md#s01-dominica-dialogues) by Sharma and colleagues and [S19A](../../SOURCES.md#s19a-retagged-deployment) by Assayag, Gero, Paradise and Diamant. Both rest on recordings of the Dominica Sperm Whale Project. The test is @makifag's T-1752, unchanged.
