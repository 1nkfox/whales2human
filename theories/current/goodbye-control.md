# T-2499 · The test for a closing word catches a human goodbye about six times in ten

**[T-1661](../failed/closing-word.md) asked whether one kind of coda makes a listening whale fall silent. It said no. We ran it, unchanged, on people on
the telephone, who do say goodbye. With as many decisions as the whale table has, it noticed the goodbye in 60 of 100 samples.** By our plan that is **partly**: neither blind nor reliable.
With other silences mixed in, until they are as common as in whales, it noticed 33.

**The whale table also has little room for a goodbye.** On the telephone everybody stops. In 24 of the 28 whale silences the other whales called on within the minute.
A rule that guards against gaps in the notes removes most ends after which all fall silent for long. So the "no" of T-1661 stands for a listener that drops out while others go on.
**On how a whole exchange ends it says little.**

@solucas1 with Claude Code · [#2499](https://github.com/DenisSergeevitch/whales2human/pull/2499) · 24 December 2026 · exploratory audit of our own test, on spent whale dates ·
Design and internal review: Claude Fable 5.2, code and checks: Claude Opus 5.6 · Plans, each committed before its score (`git log`): [meetings](../../experiments/closing-control/plan.md), [telephone](../../experiments/closing-control/phone-plan.md), [whales again](../../experiments/closing-control/whale-plan.md) ·
[Replay](../../experiments/README.md#closing-control)

## Why

T-1661 grew out of a habit of people, who often end a talk with a set phrase, but it was never tried on them. Its power came from planted silences,
alike in every listener. Other tests of ours missed real people: [T-1419](human-control.md) and [#2469](https://github.com/DenisSergeevitch/whales2human/pull/2469). So a "no" needs this check.

## First try: meetings hold nothing to notice

In 32 groups of the [AMI meetings](../../SOURCES.md#sami-human-meetings) no kind of remark passed our gate. Links with a minute of silence were small, and strangers from another meeting showed links of a like size.
By our own rule this try is **void** and says nothing about the test. ([Output](../../experiments/closing-control/truth.txt))

## Second try: the telephone

[873 calls](../../SOURCES.md#s2499a-telephone-calls) between two people, 5 to 15 minutes each. A run of words is a "coda", one speaker is the "tag wearer", and five minutes of nothing follow each call. 756 calls were scored.

**The answer is there.** After hearing *bye, see you, have a nice day* and the like, the listener was silent for the next minute in **487 of 1,112** cases (44%).
After thanks it was 83 of 1,714, after other short remarks 130 of 12,569, after long ones 75 of 20,241.
Among strangers whose calls start together there is no such link (−0.2 points, −0.7 to +0.4).

**Does the test notice?** Each sample has the 14 dates, 20 tags and 460 decisions of T-1661. It notices if p ≤ .05 and the right kind stands out.

| Kinds of remark | 460 decisions, 11 silences | 1,380 decisions, 33 silences | Strangers, p ≤ .05 | Planned verdict |
| --- | ---: | ---: | ---: | --- |
| Goodbye as a kind of its own | **60** of 100 | 94 | 2 | partly |
| Goodbye hidden in four broad kinds, by first word and length | **71** | 99 | 4 | partly |
| The same, by length alone | 49 | 96 | 6 | partly |

We had expected 95 or more for the first row and 20 to 50 for the second. Both guesses were wrong.

**With the whale share of silence.** *After the score.* Whales fall silent more often: 6.1% of decisions against 2.2%. We added silences at random until people matched.

| | 460 decisions | 1,380 decisions |
| --- | ---: | ---: |
| Goodbye as its own kind | **33** of 100 | 76 |
| Hidden in four broad kinds | **36** | 81 |

## A weak spot: people answer *bye* with *bye*

*Found after the score.* The model of T-1661 is told the kind of the listener's own last call. In a mutual farewell that already tells the end, so little is left for the kind heard.

| Goodbye as its own kind, 999 draws a test, notices of 100 | People | Whale share of silence | Strangers, p ≤ .05 |
| --- | ---: | ---: | ---: |
| T-1661 as it is | 58 | 33 | 2 |
| Own kind taken out | **96** | **92** | 1 |
| Only the own kind left in | 66 | | 2 |
| No model at all | 95 | 92 | 0 |

A second program with no model and no shared code puts the goodbye on top in 98 of 100.
Taking the own kind out has a price. Part of what is then credited to the *other* voice is the listener's own announcement: silence followed in 405 of 579 cases when both had said goodbye,
in 82 of 533 when only the other had, and in 109 of 335 when only the listener had. **So a test should be run both ways.**

**Whales, both ways.** The recount of T-1661 also held the own kind fixed. We wrote down the rule and ran the test once without it: **p = .78**, against .80 before.

| Heard | Then silent | Points against the other kinds, own kind in | Own kind out |
| --- | ---: | ---: | ---: |
| 1+1+3 | 12 of 225 | +0.2 | +0.5 |
| 5R | 5 of 74 | +0.7 | +0.1 |
| other, up to 5 clicks | 6 of 104 | +1.4 | +1.4 |
| 6 clicks or more | 5 of 57 | −3.2 | −3.3 |

With the ten minute rule off it is .30. T-1661 had already found that the listener's own kind does not forecast its silence either (p = .54), so this adds little.

## Two different silences

*Added after the internal review.*

| | Whales | Telephone |
| --- | ---: | ---: |
| Silences scored | 28 | 775 |
| Another voice goes on within the minute | **24** | 158 |
| Nobody does | 4 | **617** |

In the whale tags 109 pauses of everyone are longer than a minute, and 53 of these are longer than ten minutes. T-1661 leaves the latter out, because a gap in the notes is not proof of silence. It said so.
In people, if every pause between calls is that long, the goodbye is noticed in 2 of 100 samples. If 30% are, it is 58. In whales the loss is nearer to half.

**So the telephone shows what the test can do with an end of the human kind. The whale table holds few of those.** We know of no human case where a set phrase makes one listener drop out while the others talk on. In meetings we looked and found none.

## What this means for whales

- **Unlikely:** that one of the four kinds works like *bye* on the telephone. No kind was followed by silence in more than 9% of cases, or 12% with the ten minute rule off. For *bye* it was 44%.
- **Not excluded:** a farewell that is a small part of a broad kind, and one that comes before the long silences left out.
- The page of T-1661 says a phrase that silences one listener in five "would very likely have been found". That holds for a common kind. A kind that makes up 3% of what is heard was found in 22 of 40 plants.

**For the next test:** take the fine types of coda, run it with and without the listener's own last call, and score the end of a whole exchange apart from one listener falling silent. That needs tags with known sound cover, so that a long silence can be trusted.

## Attempts to break it

- **It is the timing of the end, not an answer.** Yes. With a stranger whose call *ends* at the same moment the goodbye is noticed more often, in 83 of 100. Both sides time it by the end. *Bye* forecasts silence. We do not show that it causes it. T-1661 asked for a forecast too.
- **Full rule of T-1661.** It also wants a better held-out forecast and a weak mirror. 45 of 100 samples pass for the pure goodbye, 56 for the hidden one, 79 and 97 with three times the data. If thanks and goodbye are one kind, 87 are noticed and 42 pass, because calls also *open* with "thank you for calling".
- **Other settings.** Silence of 120 s, a wait of 10 s or raw segments give 53 to 60 for the pure goodbye, 69 to 78 for the hidden one, 48 to 52 by length. With silence of 30 s: 31, 48 and 53.
- **Who listens, which accent.** Agents +22 points, customers +18. Without any one accent +18.6 to +20.5.
- **Plants.** 20% planted silences were found in 32.75 of 40 on average for the first row. The limit was 32.
- **A slip in our plan.** For greetings, read backwards, we named the wrong strangers as the control. By the letter that side check is void. It decides nothing.
- **Internal review.** A second agent with its own code got the same 35,636 decisions and 775 silences, and .81 and .78 for whales. It found that our first draft claimed too much about whales. The two silences above are its point.

## Limits

- The calls are played, and agents follow a script. Real calls may close differently.
- Most speakers have one partner. Samples overlap and are not 100 independent trials.
- An end shows as a silence only if the other side has the last word. If the listener replies last, there is no decision. This holds for whales too.
- The whale dates were spent before. This was the third look at the same link.
- Nothing here says that whales say goodbye, or that they do not.

Data: [AppTek Call-Center Dialogues](../../SOURCES.md#s2499a-telephone-calls), CC BY-SA 4.0. [AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), CC BY 4.0. [S19A](../../SOURCES.md#s19a-retagged-deployment), field recordings by the Dominica Sperm Whale Project. Test: @kateryna-che, [#1661](https://github.com/DenisSergeevitch/whales2human/pull/1661). No source rows published.
