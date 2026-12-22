# T-1388 · What sets the last gap of a call?

**The whale that is calling, and only for a short time.** Many calls open with even clicks and end on one long gap. The length of that last gap has little to do with the speed of the opening. This held on fresh calls in the Mediterranean and the Pacific. Careless marking does not explain it. Off Dominica two calls by the same whale within 10 s end alike, a next call by another whale does not, and the likeness is nearly gone after half a minute to a minute and a half.

This describes how calls are built. It does not show that the ending carries a message, and tests of the ending as a cue for a reply have found no gain ([#1290](https://github.com/DenisSergeevitch/whales2human/pull/1290), [T-689](../failed/last-voice.md)).

2026-12-22 · exploratory · @boris-timofeenko · [#1388](https://github.com/DenisSergeevitch/whales2human/pull/1388) · follows [#1374](https://github.com/DenisSergeevitch/whales2human/pull/1374) · [Plan](../../experiments/last-gap/plan.md) frozen in [c1aaa82](https://github.com/boris-timofeenko/whales2human/commit/c1aaa82c434c45fa013d27822ecb81e9c94956c5) before any figure here · [Output](../../experiments/last-gap/results/)

## Five questions and their answers

**Opening** is the speed of all gaps but the last. **Ending** is the length of the last gap after removing what the opening predicts.

| Question | Result | Answer |
| --- | --- | --- |
| L1. Does the loose ending repeat on fresh 4-click calls? | Mediterranean, 60 dates, 2,294 calls: opening gaps alike at .60, last gap with them .28, p < .0001. Pacific, 17 dates, 307 calls: .56 and .27, p = .004 | **Yes, in both seas** |
| L2. Is it careless marking? | A last gap marked on two tags differs by 5 to 10 ms. That is 2 to 12% of the variance of Ending inside a date | **No.** The limit was 25% |
| L3. Does it belong to the group met that day? | Dates hold 37% of the variance in the Mediterranean and 5% in the Pacific | **Differs between seas** |
| L4. Does it carry over to the next call? | Pacific: excess correlation +.20, p = .002, 28 dates. Mediterranean: +.07, p = .15, 57 dates | **Pacific only.** The plan asked for both |
| L5. Is it the caller? Dominica, all call types | Next call within 10 s by the same caller +.31, by another caller −.09. Difference +.41 (+.12 to +.69), p = .008, 14 dates | **Yes** |

A second program with ranks and medians gives the same answers to L1, L3 and L4. A third reading gives +.32 and −.02 for L5. Leaving out the commonest call type in each sea changes no answer.

## A habit or a passing state?

We asked this after L5. If each whale had its own ending, two of its calls would be alike however far apart they are.

| Time between two calls in one recording | Same caller | Another caller | Dates above 0 | p against shuffled labels |
| --- | ---: | ---: | --- | ---: |
| Up to 10 s | +.32 | −.02 | 10 of 14 | .005 |
| 10 to 30 s | +.16 | −.06 | 9 of 14 | .005 |
| 30 to 100 s | +.03 | −.06 | 8 of 13 | .015 |
| 100 to 1,000 s | −.09 | −.04 | 4 of 6 | .12 |

So it is a passing state and not a signature. A whale keeps its ending for some seconds and then lets it go.

The opening behaves differently. Calls of *different* whales in one recording share opening speed to some degree at every distance (+.10 to +.30), as if the setting had a tempo. They do not share endings.

## Where the variation goes

| Share of the variance of Ending | Mediterranean | Pacific |
| --- | ---: | ---: |
| Between dates: the group, its whales or the place | 37% | 5% |
| Between calls of one date | 63% | 95% |

Inside a date the last gap varies by 11% in the Mediterranean and 7% in the Pacific beyond what the opening predicts. Marking accounts for at most an eighth of that. Most of the rest changes from call to call for reasons we have not found.

## What to do with it

- Forecast a slow last gap from the same caller's last ending if that is less than about 30 s old. Do not borrow it from another whale or from the opening.
- A test of the ending as a signal should first remove the caller's previous ending. Otherwise a run of calls by one whale looks like many independent cues.
- Two whales with the same opening speed are weak evidence of copying, because whales in one recording share it anyway.

**Next decisive test.** On identified callers and new dates: does the ending change when something changes for the caller, such as the start of a dive, a new voice or an answer? A passing state that follows the situation would be worth more than one that wanders.

## Limits

- L5 uses the local caller labels of the source table. Wrong labels would weaken it. A labeller who relied on rhythm could strengthen it. 51 codas credited to two wearers are left out.
- L5 and the table by time cover all call types, mostly `1+1+3`, which has two short gaps at the end and not one long one. L1 to L4 cover calls with one slow last gap. That both concern the same thing is an assumption.
- The marking error comes from Dominica and is applied to the other seas.
- Dates come from a few social units, and some whales recur. All catalogues have served other questions here.
