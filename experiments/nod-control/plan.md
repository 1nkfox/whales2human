# Plan: would our movement tests notice a listener that nods?

Written on 2026-12-23, before any gesture was compared with any speech. Claude (Opus 5.6) through Claude Code, for @NikitaZhidkov.

## Question

162 failed pages here ask whether one whale's sound changes another whale's *movement* ([failure map](../../theories/failure-map.md)). A failure means something only if the test would succeed on animals that do listen. [T-1419](../../theories/current/human-control.md) showed this for two tests of *calls*, and says that the movement tests need their own control: "The same corpus has head nods, a visible reaction of a listener, and nobody has used them here."

**Two explanations of a failed movement test:** the listener does not react, or the test cannot see it. People in a meeting do react. If the test misses them at the size of the whale data, its failure on whales says nothing.

**The test:** [T-286](../sudden-move-plan.md), a sudden movement in the 2 s after another whale's coda. It found 0.348 after against 0.361 before, in 391 codas on four dates. Its rule and numbers are taken as they are.

**Closest results:** T-1419, same corpus, only words. Open drafts on another corpus (#2346, pen strokes in the Map Task) ask about drawing on instruction. Nods are the listener's own, unasked.

## Data

[AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), manual annotations 1.6.2, CC BY 4.0, SHA-256 `b56e5bab…`. 46 meetings of 15 groups have head gestures. Before this plan I counted files and elements and read ten lines of one file.

- **Call:** a run of one person's words with pauses under 0.5 s (T-1419). Punctuation is no word.
- **Sudden movement:** the start of a head gesture of the listener, of any type except `no_comm_head` and `off_camera`.
- **Listener:** each person in turn. Cue: a call of anybody else. Moments are dropped if the listener is off camera, or not annotated, anywhere from 12.1 s before the call to 2 s after it.

## The test, as in T-286

- **Before:** the 2 s from 2.1 s to 0.1 s before the first word. **After:** the 2 s from the end of the last word. Outcome: at least one sudden movement.
- Calls are taken in order, each at least 4.1 s after the end of the last one taken.
- **D** = after minus before, mean over calls. Interval from redrawing recordings (here: listener and stretch of 5 minutes), 500 draws. Chance: all calls of a listener moved together by 60 to 600 s, 199 times.
- **Forecast:** ridge logistic with the listener's movements in the last 10 s and 2 s and the number of other calls ended in the last 30 s, with and without "a call has just ended". Fitted on three groups, scored on the fourth. Depth and pitch have no counterpart.
- **T-286 says yes** if the mean gain is above 0 and positive in at least 3 of 4 groups, D is above 0 with its interval, chance p ≤ .05, the gain without the largest group is positive in at least 2 of 3, and D for the person's *own* calls is smaller.

**One sample:** four groups drawn without repeats for the four dates, with 234, 82, 42 and 33 calls as in T-286. In each group listeners are drawn until the number is reached, taking consecutive calls from a random start. 200 samples.

**Strangers:** the same listeners with the calls of a meeting of another group. Nobody reacts to anybody.

**Noise like the whales'.** People here sit still between nods. A whale's tag jerks for many reasons, in 0.361 of the 2 s windows. So the main version adds random movements to each listener until the share before a call is 0.361. The version without noise is reported beside it.

## Rule

With whale-like noise, over 200 samples:

- **The test notices listeners** if it says yes in at least 80% of samples, and in at most 10% with strangers.
- **It is blind** if it says yes in fewer than 50%.
- **Unreliable** in between, or if strangers pass more often.

I expect "unreliable": nods often fall while the other still speaks, which this test does not look at.

**Also reported:** the size of D in people. If the range of T-286 for whales lies below it, whales do not react to codas in this way as strongly as people nod. The share of nods that start during a call, after it, or in neither.

## What it cannot show

People see each other. A nod is a polite sign, and no whale need have one. So a test that sees people can still miss whales, and "blind" says only that the failure of T-286 is no evidence.
