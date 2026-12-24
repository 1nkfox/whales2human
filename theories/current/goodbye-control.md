# T-0000 · The test for a closing word notices real goodbyes, if they are frequent enough

**[T-1661](../failed/closing-word.md) asked whether one kind of coda makes a listening whale fall silent. It said no. We ran it, unchanged, on people
on the telephone, who do say goodbye. In samples of the whale size it noticed them in 60 of 100, and in 71 when they were hidden in a broader kind. With three times the data, about as many silences as
the whales had, it noticed them in 94 to 99.** So the test works, and its "no" is worth something. It is not strong enough to exclude a farewell that is rare among whale calls.

**It had one blind spot, and we closed it.** People answer *bye* with *bye*. The test is told the listener's own last kind, and that hides half of
what it looks for. Without it, goodbyes are noticed in 96 of 100. We ran the mended test once on the whales: **p = .78**. Still no closing word.

@solucas1 with Claude Code · [#0000](https://github.com/DenisSergeevitch/whales2human/pull/0000) · 24 December 2026 · exploratory audit of our own test, on spent whale dates ·
Design: Claude Fable 5.2, code and checks: Claude Opus 5.6 · Plans, each public before its score: [meetings](../../experiments/closing-control/plan.md), [telephone](../../experiments/closing-control/phone-plan.md), [whales again](../../experiments/closing-control/whale-plan.md) ·
[Replay](../../experiments/README.md#closing-control)

## Why

T-1661 was built on a habit of people, who often end a talk with a set phrase, but it was never tried on them. Its power came from planted silences,
alike in every listener. Other listener tests of ours missed real people: [T-1419](human-control.md) and [#2469](https://github.com/DenisSergeevitch/whales2human/pull/2469). So a "no" needs this check.

## First try: meetings hold nothing to notice

On 32 groups in the [AMI meetings](../../SOURCES.md#sami-human-meetings) the kind of remark heard goes with a minute of silence no more than among strangers: for kinds by first word and length, +2.2 points at most, against +1.8 for people who never met.
By our own rule this try is **void**. It says nothing about the test. ([Output](../../experiments/closing-control/truth.txt))

## Second try: the telephone

[873 calls](../../SOURCES.md#s0000a-telephone-calls) between two people, 5 to 15 minutes each. A run of words is a "coda", one speaker is the "tag wearer", the end of a call is the end of an exchange. 756 calls were scored.

**The answer is there.** After hearing *bye, see you, have a nice day* and the like, the listener was silent for the next minute in **487 of 1,112** cases (44%).
After other remarks it was 83 of 1,714 for thanks, 130 of 12,569 for short ones and 75 of 20,241 for long ones.
Among strangers whose calls start together there is no such link (−0.2 points, −0.7 to +0.4).

**Does the test notice?** Each sample has the 14 dates, 20 tags and 460 decisions of T-1661. It notices if p ≤ .05 and the right kind stands out.

| Kinds of remark | 460 decisions, 11 silences | 1,380 decisions, 33 silences | Strangers, p ≤ .05 | Planned verdict |
| --- | ---: | ---: | ---: | --- |
| Goodbye as a kind of its own | **60** of 100 | 94 | 2 | partly |
| Goodbye hidden in four broad kinds, by first word and length | **71** | 99 | 4 | partly |
| The same, by length alone | 49 | 96 | 6 | partly |

A mixed kind can do better than the pure one because of the blind spot below. We had expected 95 or more for the first row and 20 to 50 for the second. Both guesses were wrong.

## The blind spot

*Found after the score.* The model of T-1661 knows six things, among them the kind of the listener's own last call. In a mutual farewell that kind already tells the end.

| Goodbye as its own kind, 999 draws a test, notices of 100 | People | Strangers, p ≤ .05 |
| --- | ---: | ---: |
| T-1661 as it is | 58 | 2 |
| Own kind taken out | **96** | 1 |
| Only the own kind left in | 66 | 2 |
| No model at all | 95 | 0 |

A second program without a model or shared code agrees: a goodbye is on top in 98 of 100.

**Whales, once more.** The recount of T-1661 also held the own kind fixed, so a farewell used by both sides could have slipped through both. We wrote the rule down and ran the test once without it.

| Heard | Then silent | Points against the other kinds, own kind in | Own kind out |
| --- | ---: | ---: | ---: |
| 1+1+3 | 12 of 225 | +0.2 | +0.5 |
| 5R | 5 of 74 | +0.7 | +0.1 |
| other, up to 5 clicks | 6 of 104 | +1.4 | +1.4 |
| 6 clicks or more | 5 of 57 | −3.2 | −3.3 |
| **p** | | .80 | **.78** |

With the ten minute rule off it is .30.

## What this means for whales

- **Excluded:** a farewell like the human one that is one of the four kinds. No kind of coda in the scored table is followed by silence more than 9% of the time, against 44% after a human goodbye.
- **Not excluded:** a farewell that is a small part of a broad kind. Whales fall silent more often than callers do, 6.1% against 2.2%. *After the score* we added silences at random to people until they matched. The hidden goodbye was then noticed in only **36** of 100, and in 39 without the own kind.
- **Not visible:** an end after which the tag lists nothing for ten minutes. If all pauses between calls are that long, goodbyes are noticed in 2 of 100. T-1661 names this limit and lost 12 of 40 silences to it. Losing 30% costs little here, 58 against 60.
- The page of T-1661 says a phrase that silences one listener in five "would very likely have been found". That holds for a kind that is common. A kind that is 3% of what is heard was found in 22 of 40 plants.

**For the next test:** give the type of coda and not only broad kinds, leave the listener's own last call out of the model or test both ways, and keep the ends of exchanges.

## Attempts to break it

- **It is the timing of the end, not an answer.** Yes. With a stranger whose call *ends* at the same moment, goodbyes are noticed as well (83 of 100). Both sides time their goodbye by the end. The test shows that *bye* forecasts silence, not that it causes it. T-1661 asked for a forecast too.
- **Full rule of T-1661.** It also wants a better held-out forecast and a weak mirror. It passes 45 of 100 for the pure goodbye and 56 for the hidden one, and 79 and 97 with three times the data. If thanks and goodbye are one kind, the mirror clause is a hazard: 87 noticed, 42 pass, because calls open with "thank you for calling".
- **Other settings.** Silence of 120 s, a wait of 10 s, or raw segments change little (53 to 78). With 30 s fewer are noticed: 31 and 48.
- **Who listens, which accent.** Agents +22 points, customers +18. Without any one accent +18.6 to +20.5.
- **Plants.** 20% planted silences are found in 32.75 of 40 on average for the first row. The limit was 32.
- **A slip in our plan.** For greetings, read backwards, we named the wrong strangers as the control, so by the letter that side check is void. It decides nothing.

## Limits

- The calls are played by paid speakers, with agents who follow a script. Real calls may close differently.
- Most speakers have one partner. Samples overlap and are not 100 independent trials.
- An end shows as a silence only if the other side has the last word. If the listener replies last, there is no decision. This holds for whales too.
- The whale dates were spent before. This was the third look at the same link.
- Nothing here says that whales say goodbye, or that they do not.

**What would settle it:** new tags with every coda typed, the ends of exchanges kept, and about 100 listener silences, as T-1661 asked. Three times the present table would do for a farewell as strong as ours.

Data: [AppTek Call-Center Dialogues](../../SOURCES.md#s0000a-telephone-calls), CC BY-SA 4.0. [AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), CC BY 4.0. [S19A](../../SOURCES.md#s19a-retagged-deployment), field recordings by the Dominica Sperm Whale Project. Test: @kateryna-che, [#1661](https://github.com/DenisSergeevitch/whales2human/pull/1661). No source rows published.
