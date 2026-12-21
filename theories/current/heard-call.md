# Can a whale's movement reveal that it just heard a call?

**A listening whale's movement stood out before a companion's call at least as clearly as after it.** Whales wearing a tag swung and rolled more around the time a companion called than at similar moments without a call. That was already so in the eight seconds *before* the first click, and it mostly disappears when calls are compared only with moments less than a minute away. Calls falling in restless spells explain this better than a response does. By our frozen rule the test is **inconclusive**.

**One lead remains.** In the main sample something did change at the call: listeners rotated less 2 to 4 s after it. The change faded after eight seconds of silence and against nearby moments, so we do not claim a response.

2026-12-21 · exploratory · @lazarevtill with Claude Code (Claude Opus 5.5) · [T-429](https://github.com/DenisSergeevitch/whales2human/pull/429) · [T01](dive-intention.md) · [plan](../../experiments/heard-call-plan.md) · [replay](../../experiments/README.md#heard-call)

## The question, turned around

Sperm whales exchange *codas*, short patterns of clicks. Earlier listener tests asked whether one feature of a call is followed by one kind of movement, such as a [dive](../failed/descent-command.md), a [turn](../failed/recipient-turn.md) or a [change of pitch](../failed/recipient-pitch.md). A response of another shape would slip through.

We asked the reverse. Given only the tag wearer's movement, can we pick the moment a companion's coda reached its tag out of similar moments with no marked coda? Any consistent change within eight seconds would help, whether a turn, roll, tilt, climb or burst of effort. The same score computed on the eight seconds **before** the call shows how much was already under way.

- **Calls.** 131 codas from another whale, after at least 3 s without a marked coda. The wearer made no marked coda in the next 8 s.
- **Comparisons.** 603 moments on the same tags, 13 to 600 s away (median 80 s, 250 of them within a minute), at a similar depth and with the same vertical direction. Each call has two to eight.
- **Score.** On each of 24 movement measures, how often does the call outrank its own comparisons? Guessing gives 50%. The test takes the measure furthest from 50% and compares it with 9,999 random choices of "the call", so the *p* value already allows for looking at 24 measures. Nothing is fitted.
- **Sensitivity.** Before scoring we planted artificial responses at moments without a call. If half of the listeners turned 30° the test would notice in 99.8% of studies, and if half doubled their vigour, in 90.2%. False alarms came at 4.8%. Answers from fewer than about a third of listeners would be missed.

## What happened

| Window | Leading measure | Score | Limit for chance (5%) | *p* |
| --- | --- | ---: | ---: | ---: |
| 8 s after the call | unusual change of vertical speed | 61.8% | 59.6% | .0038 |
| **8 s before the call** | **roll** | **65.3%** | **59.6%** | **.0001** |

The swing of the body axis scored **61.6% after and 61.6% before**. The leading measure was further from 50% after the call than before it by only 3.1 points, with a 95% interval over dates of −7.3 to +11.9. Our rule needed that interval above zero. The other three criteria passed. The leading measure pointed the same way on 7 of the 8 dates with at least five calls, and the result survived leaving out the tag with the most calls (*p* = .032) and any single date (*p* ≤ .028).

These *p* values treat every call as independent, which is too generous. See the first check below.

The seven later dates alone gave *p* = .35 on 34 calls, too few to say much. Without four tags with an unstable compass, *p* = .0048.

## Trying to break it

We chose these checks **after** seeing the score. They have no vote.

**Do a few exchanges carry the result?** Partly. Calls bunch together, and three on tag 119a came within 33 seconds. One restless spell can then count several times. Keeping all calls of a tag together gives *p* = .045 after the call and .007 before. Keeping whole dates together, the fairest unit here, gives ***p* = .099 after and .042 before**. The pattern after the call no longer passes, and the one before it barely does. Our frozen test should have done this. The test by date is not blind: it would notice a 30° turn by half of the listeners in 98% of studies and a doubled vigour in 84%, with 5.1% false alarms.

**Is it the moment or the minute?** Mostly the minute. @vezmenov rebuilt our sets from the raw files and [split the comparisons by distance in time](https://github.com/DenisSergeevitch/whales2human/pull/429#issuecomment-7898856670). Our code gives the same numbers. On the 63 calls that have both kinds, the swing of the body axis scored close to chance against moments within 60 s and far above it against later or earlier ones.

| Compared with moments | Swing before the call | Swing after the call | Change in rotation at 2 to 4 s |
| --- | ---: | ---: | ---: |
| within 60 s | 54.3% | 55.0% | 44.9% |
| further away | 69.2% | 63.7% | 34.2% |

After 8 s of silence (36 calls) the swing was at chance against near moments, 51.9% before and 50.9% after, and 68.6% both times against further ones. A call marks a restless spell that lasts longer than the call. Nearby moments could also share a slow response, so this does not rule one out.

**Were earlier calls the cause?** Partly possible in the main sample. Another whale's coda fell in the 8 s before 45% of calls and only 6% of comparisons. So we demanded silence first.

| Marked silence before | Calls (dates) | After, *p* | Before, *p* | Axis swing, before → after | Gain [95% over dates] | Gain with a 30° turn added to half |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| 3 s | 131 (14) | .0038 | .0001 | 61.6% → 61.6% | +0.0 [−6.8, +10.0] | +14.0 |
| 8 s | 65 (10) | .020 | .062 | 60.8% → 62.8% | +1.9 [−3.2, +9.0] | +14.7 |
| 13 s | 52 (10) | .068 | .081 | 61.3% → 62.9% | +1.7 [−3.2, +7.7] | +14.5 |

After silence the swing is still raised before the call and barely grows across it. The before score alone no longer passes its limit on these smaller samples, so silence does not prove that the listener moved first either. With whole dates together, neither score passes after 8 s of silence (*p* = .11 after, .40 before).

The last column is **not a limit on real responses**. We added turns on top of what the whales did after real calls, so it shows only that the score notices extra movement. A real response could replace movement that was dying down and leave the score flat. An earlier version of this page treated the column as ruling out a 30° turn by half of the listeners. We withdraw that claim, after an [automated review](https://github.com/DenisSergeevitch/whales2human/pull/429) of the PR pointed out the error.

**When is the signal strongest?** At no particular time. Over 8 s windows from 24 s before to 24 s after the call, the swing scored 57% to 62%. That looks like a restless period, not an answer.

**Does anything change at the call?** In the main sample, yes. We scored the difference between after and before.

| Marked silence before | *p*, calls independent | *p*, whole dates | Change in rotation at 2 to 4 s (chance 50%) |
| --- | ---: | ---: | ---: |
| 3 s | .005 | **.036** | 38.4% |
| 8 s | .021 | .19 | 42.7% |
| 13 s | .27 | .50 | 41.4% |

With 3 s of silence the leading change is *less* rotation 2 to 4 s after the call. It could be a whale holding still to listen. It could also be the end of a movement tied to an earlier coda, or a restless spell dying down. Two results favour the duller readings. The change is not clear once 8 s of silence come first, and it is much weaker against moments within a minute. Neither settles it. After 8 s of silence the test by date would notice a doubled vigour in half of the listeners in only 46% of studies. This is a lead for new recordings, not a finding.

**Whales' own calls.** Around the wearer's own codas the pattern is the same and stronger, 66.7% after and 68.4% before. Calling and hearing calls both go with rolling and turning.

## Examples in both directions

Net swing of the body axis over 8 s, for calls after 8 s of silence. Typical values were 9.8° before and 9.5° after calls, against 6.1° and 5.9° for comparisons.

| Tag, table row, depth | Before the call | After the call | Its comparisons, before and after | Seconds from the call |
| --- | ---: | ---: | --- | --- |
| 090b, 2409, 10 m | 17° | 22° | 4°, 5° | −65, +448, +475, +545, +586 |
| 090b, 2286, 0 m | 11° | 19° | 3°, 3° | seven from −91 to −13, +96 |
| 090b, 2499, 23 m | 59° | 9° | 16°, 14° | +22, +49 |
| 061b, 157, 323 m | 5° | 2° | 3°, 3° | −39, −26, −13 |
| 061b, 266, 266 m | 3° | 14° | 3°, 2° | −39, −26, −13 |

The first two were restless before the call, though the first is set mostly against moments seven to ten minutes later. The next two calmed down. The last looks like a response. Among all 65 calls, swing ranked higher against its comparisons after the call than before it in 22, lower in 21 and the same in 22.

## What this does and does not show

- **Reused recordings.** All 14 dates had been studied here before, including the six of [F04](../failed/dive-state.md). This is no replication, and it moves no [discovery](../../README.md#discoveries-so-far).
- **Hearing is assumed.** The clicks reached the listener's tag. We cannot show that the whale attended to them. We rely on the published credits for who called.
- **Silence is not documented.** It means no *marked* coda. Only **22 of the 603** comparison moments, and 13 of 345 with 8 s of silence, fall between the first and last marked coda of any recording on their tag. For the rest the table does not show that anyone checked the audio. @vezmenov raised this. Unmarked codas at comparison moments would hide a response, and unmarked codas before a call could explain the movement before it.
- **Two flaws in our plan.** It treated calls as independent. The planted responses were independent too, so none of our sensitivity figures shows what real bunching does. And net swing and roll are amounts, not changes, so a restless period raises them as much as a response does. The before-call score and the gains above handle this. A new test should score the change directly and count dates, not calls.
- **Scope.** Isolated calls only, eight seconds only, movement only. Replies in sound and slower responses are not tested. Animals off Dominica, 2014 to 2016.

A [second program](../../experiments/heard_call_check.py), written by another agent from the plan without seeing the first, found the same 131 calls and 603 comparisons and the same verdict (*p* = .0046 after, .0001 before). @vezmenov rebuilt the sets a third time from the raw files and got the same counts, swing scores and rounded examples.

## The next decisive test

Record both whales at once, with tags and continuous audio, on new dates. Match each call to moments **within a minute** when the **listener was already moving the same way**, and score only the change across the call. Name the first prediction now: less rotation 2 to 4 s after the call. Then check whether the caller was restless too.

- If the listener's movement changes at the call and not before, and does not change when the caller moves the same way in silence, the call matters.
- If both whales become restless together before the call, the shared situation is enough.

@vezmenov has started a [paired version on the known dates](https://github.com/DenisSergeevitch/whales2human/pull/436), with both whales tagged. Coordinate there first.

Before collecting, use the [planted responses](../../experiments/heard-call-plan.md#sensitivity-committed-before-scoring) to set the sample size. With 131 calls this design can still miss a response given by one listener in five.

Related work on these recordings: [entry and movement](entry-motion.md) (#37), [turns before and after a coda](https://github.com/DenisSergeevitch/whales2human/pull/79), where neither direction held, and [sudden movements](https://github.com/DenisSergeevitch/whales2human/pull/286), whose late rise gave [no forecast](https://github.com/DenisSergeevitch/whales2human/pull/391). #286 also suspected shared activity.

Data: [S19A](../../SOURCES.md#s19a-retagged-deployment), Assayag, Gero, Paradise and Diamant. [S06](../../SOURCES.md#s06-depth-and-posture) v2, Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen, CC BY 4.0.
