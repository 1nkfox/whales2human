# T-PRNUM · Our broadest test of alike moves does not notice people

**[T-1079](../failed/same-call.md) asks whether listeners move alike after alike codas. On whales it said no. We ran it on
people in meetings, who listen and nod, with the same shape of sample. It said yes in 1 of 100 samples, as rarely as for people who never met.**
So its "no" is weak evidence about whales.

**The people do answer.** With all 43,377 remarks of the 46 meetings, the same score finds that listeners nod alike after the same kind of remark:
18.5 standard deviations above chance, and −0.3 for strangers. It holds when the listener says nothing (12.3), and there is nothing
of the kind before those remarks (0.2). The score works. **It needs about eight times as many calls as we have from whales.**

@solucas1 with Claude Code · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · 23 December 2026 · exploratory check of our own test ·
Design: Claude Fable 5.2, code and checks: Claude Opus 5.6 · [plan, committed before the score](../../experiments/alike-control/plan.md) ·
[output](../../experiments/alike-control/output.txt), [variants](../../experiments/alike-control/more.txt), [data needed](../../experiments/alike-control/need.txt) · [replay](../../experiments/README.md#alike-control)

## Why

T-1079 asks about all rhythms at once: if codas tell listeners anything they act on, alike codas should be followed by
alike moves. Its power was measured with planted pushes, the same for every listener. Real answers are looser.
[#2374](https://github.com/DenisSergeevitch/whales2human/pull/2374) by @NikitaZhidkov showed that another movement test, T-286, misses people who nod, and
left the others open.

A run of words is a "coda", its sender one of the other three people, the listener's nods, notes and moves the "movement".
We tried two meanings of "alike": the **kind** of remark (a question, a suggestion, a backchannel and so on) and its **form** (length in seconds and words).
Rhythm is a form. Each sample copies T-1079: 14 dates, 11 listeners, 76 exchanges, up to 2,071 calls (1,718 on average).
**Strangers** are the same listeners beside the speech of another group.

## Result

| Test says yes | People | Strangers | Planted nods | Strangers, gate |
| --- | ---: | ---: | ---: | ---: |
| Alike in kind | **1 of 100** | 1 of 100 | 40 of 40 | 0 of 40 |
| Alike in form | **1 of 100** | 2 of 100 | 38 of 40 | 1 of 40 |

By the rule set before the score the test is **blind** in both: it would have to say yes in at least half. Its first step alone gives p > .05, the whale
verdict, in 88 and 91 of 100. We had expected "unreliable" for kind and "blind" for form.

Planted nods are found, because each was 1.5 s long and followed 30% of the calls of a kind in every listener. **A planted answer
of that sort is far more regular than what people do.** T-1079's own power, 68 to 98%, rests on such plants.

## What people do

*Chosen after the score.* Share of time the listener spends in a nod of agreement, mean over listeners.

| Remark | 3 s before | During | First 2 s after |
| --- | ---: | ---: | ---: |
| Informs | .032 | .033 | **.046** |
| Suggests | .038 | .034 | .042 |
| Assesses | .032 | .044 | .040 |
| Asks | .030 | .026 | .029 |
| Backchannel | .042 | **.060** | .049 |

The differences are one or two hundredths. Strangers stay between .025 and .033 throughout.

Standard deviations above chance for nods of agreement, all listeners:

| | People, after | People, before | Strangers, after |
| --- | ---: | ---: | ---: |
| Same kind | **18.5** | 2.7 | −0.3 |
| Same kind, listener silent, 18,731 remarks | **12.3** | 0.2 | −1.5 |
| Same length | 2.5 | −0.7 | −0.0 |

**Form carries much less than kind.** For length the strongest measure is other head movements (8.3).

## How much data would it need?

*Also after the score.* Random shares of the exchanges of all 60 listeners, 40 draws each, alike in kind.
Steps 1 and 2 of T-1079. Its third step leaves out the largest date, and here there is none.

| Calls | People, 5 s after the call | People, 5 s from its first word | Strangers, both |
| ---: | ---: | ---: | ---: |
| 2,071 | 4 of 40 | 4 of 40 | 2, 0 |
| 4,000 | 4 | 22 | 1, 0 |
| 8,000 | 9 | 29 | 0, 1 |
| 16,000 | **31** | 40 | 0, 0 |
| 24,000 | 40 | 40 | 0, 0 |

A window that opens with the call and not after it needs less. In whales a coda lasts one or two seconds, so little can be gained there.

## What follows for whales

- **T-1079 stays failed.** Its frozen prediction was not met. It excludes answers as regular as its plants: a push of 0.1 m/s or 6° after every coda of a kind.
- **It does not exclude answers as loose as people's.** Do not cite it as evidence that the kind of coda means nothing to a listener.
- **More dates matter more than a new score.** There are 2,071 usable codas on the public tags.
- **Plant answers that come after some calls, in some listeners.** Plants common to all make a test look stronger than it is.

## Attempts to break it

- **Other readings of the same test**, named in the plan, yes of 100 samples:

| | People, kind | Strangers, kind | People, form | Strangers, form |
| --- | ---: | ---: | ---: | ---: |
| All head gestures as one measure | 2 | 1 | 1 | 0 |
| Listener silent until 5 s after the call, 745 calls | 2 | 3 | 1 | 1 |
| Window from the first word | 9 | 0 | **11** | 0 |
| Form at scale 0.1, 0.5 | | | 2, 2 | |


- **A second program** by the same agent, with its own reader, windows and fit, gives the same sums for one sample to 0.001.
- **A mistake of ours.** Rare movements that occur in no or one listener of a sample got a score made of rounding noise. We found it when a variant said
  yes in 100 of 100. The gate and score were run again twice. People: 3, then 1, then 1 of 100, by kind and by form. No verdict changed.

## Limits

- **People are not whales.** They see each other and nod by custom. A whale may answer more plainly, or not at all. This page shows neither.
- The movements are labels set by annotators, who named a nod "agreement" with the talk in their ears. That helps the test, and it failed all the same.
- The kinds of remark were also named by people who knew the replies.
- Samples overlap: 11 of 15 groups each. They show a spread and are not 100 independent trials. The same meetings served #2374.
- The 60 listeners of the larger shares are more than the whales' 11, so "eight times" is for new listeners and not for more hours of the same ones.
- Other movement tests, of dives and turns, are not checked here.

Data: Carletta et al. 2005, [AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), CC BY 4.0. Test and sample shape: @gulldan,
[#1079](https://github.com/DenisSergeevitch/whales2human/pull/1079).
