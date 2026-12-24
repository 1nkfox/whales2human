# T-2745 · Does a bonobo's call foretell what the others do next?

**Undecided.** After a yelp, other bonobos began something new a little more often than after a peep, at equal circumstances: **+10 points, with a 95% range from −1 to +21**. The range includes no gap at all. It also includes a gap as large as the one we had set out to find (19 points).

**One hint, not a finding.** All kinds of call taken together do say something about what the others do after the call (p = .011). But calls of different kinds within the same ten minutes show no such difference. So the calls may go with a lively quarter of an hour, and not with what follows each single call.

This is about bonobos. It says nothing yet about sperm whales, but it shows what a whale table would need.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2745](https://github.com/DenisSergeevitch/whales2human/pull/2745) · 24 December 2026 · [plan, public before the score](../../experiments/ape-call-forecast/plan.md) · [score](../../experiments/ape-call-forecast/score.txt) · [later checks](../../experiments/ape-call-forecast/check.txt)

## The claim we tested

[Berthet, Surbeck and Townsend (2025)](https://doi.org/10.1126/science.adv1170) noted more than 300 circumstances for each of several hundred calls of wild bonobos. They read the yelp as "Let's do that" and the peep as "I would like to…", because yelps go with changes in what the others do and peeps less so. Their meaning of a call is drawn from everything around it: what the caller did, events, and what happened after.

A call that merely goes with a lively moment would look the same. So we scored only what **others** did **after** the call, and held equal what they, the caller and the forest were doing **at** the call.

Their main claim, that bonobos combine calls into larger meanings, is not tested here. [Wartel and others (2026)](https://doi.org/10.7717/peerj.21651) dispute it.

## Result

[Their open table](https://doi.org/10.6084/m9.figshare.26217803.v1) has 735 calls. In 700 of them at least one other was seen doing something at the call: 61 days, 30 callers. Each call was followed for up to two minutes, or until the caller called again.

| Yelp minus peep: others begin something new | Gap in points | 95% range | p |
| --- | ---: | ---: | ---: |
| Raw: 44 of 104 yelps, 67 of 165 peeps | +2 | −8 to +11 | .71 |
| Follows of equal length | +7 | −2 to +16 | .11 |
| … and equal circumstances | +8 | −2 to +18 | .12 |
| **… and the same caller (planned main number)** | **+10** | **−1 to +21** | **.070** |
| … and the same next act of the caller | +9 | −2 to +20 | .10 |
| Mirror: what the others did just **before** the call | +1 | −10 to +12 | .82 |

- **The raw gap is close to nothing.** It grows once the length of the follow is held equal: yelps were watched for a median of 16 seconds, peeps for 25.
- **The caller's own next act explains little of it.** The caller changed what it did about as often after both calls (+5 points, −5 to +14).
- **Others setting off** gives the same picture: +9 points, −2 to +19.
- **Others calling back** does too: +4 points, −13 to +21.

On made-up apes whose calls foretell nothing, the rule said yes in 1 to 2% of 1,000 tries. It found a true gap of 19 points in 90% and of 15 points in 71%. A gap of 10 points it finds in only 36%.

## The hint from all kinds of call

| All kinds of call together | p |
| --- | ---: |
| Others begin something new after the call | .011 |
| Others begin to move after the call | .024 |
| Others begin something new before the call | .56 |

The largest gap is that of the **peep-yelp**, a third call: +20 points over the peep (+7 to +33, p = .003). It is one of six kinds compared with the peep, and it was not our question. These rows were planned as side results.

Checks chosen **after** the score, with how often each would have seen gaps of the measured size:

| Check | Result | Would have seen it in |
| --- | --- | ---: |
| Leave out any one day, or any one caller | p at most .031 | |
| Shuffle the kinds of call within each day | p = .022 | 86% |
| **Shuffle the kinds within each ten-minute stretch** | **p = .35** | **81%** |
| First half, second half of the season | p = .57 in both | 32%, 34% |
| Before the call | p = .56 | 49% |
| Better forecast on days not used for fitting | +.006 bits a call; chance stays below +.005 in 95% of tries | |

- **The third row speaks against a signal from call to call.** 517 of the 700 calls stand in stretches with more than one kind of call. If the kind of each call mattered as measured, shuffling there should have shown it four times in five. Measured gaps tend to be too large, so the true chance of seeing it is lower.
- **"Not before the call" is weak.** The mirror would have missed the same gaps half the time.
- **The forecast gain is tiny.** It lies just above chance. In the planned table the gain looks larger (+.026 bits), but there the comparison was poor: a forecast from the length of the follow alone (0.778 bits) beat the one from the whole situation (0.845). We do not rely on that row.
- The shuffle within a day is a little too lenient: it gave p below .05 in 9% of tries with no link.

## In the paper's own comparison

The paper compares each call with all other calls, without holding circumstances equal. We rebuilt that step for what the others did. At yelps they began to build a nest more often (5 of 105 calls, against 13 of all 735). But they began *anything*, calling included, less often than usual: 74 of 105, against 578 of 735. The peep is lower still, 110 of 171. So peeps do go with fewer changes than yelps, as the paper says, by a gap too small to be sure of here.

The supplement with the paper's list of circumstances for each call was not open to us, so we could not check our lists against theirs.

## What we checked in the data

- The program gives the paper's test value, F(19,95) = 2.13. The five main axes come out 5% smaller than printed, all by the same factor. We do not know why.
- A second program, written from the plan and reading the spreadsheet instead of the text file, gives the same counts and the same +9.9 points. With another way to find the error, p is .053: still undecided.
- **A slip in the plan:** it speaks of "eleven" rarer social acts of the caller. The list in the plan and the program both have ten.

## Limits

- One person heard the call and noted what the others did. That may have coloured the notes.
- The table does not say how many others were in sight, nor who they were. No single listener can be followed.
- The end of a follow is often the caller's next call, so its length is itself part of what happened. We held it equal. Only 185 calls were watched for the full two minutes, too few to repeat the test on them alone (all kinds p = .90).
- One season at one site. Nothing here shows a cause.

## What a sperm whale table would need

The bonobo table allows this question because each call has seven things: who called, the kind of call, day and minute, what the **others** were doing at the call, what they **started, kept doing or stopped** afterwards, what the caller did next, and how long they were watched. For whales, what the others were doing before and after is usually missing. Two more columns would mend the faults met here: **how many others were in view, and which one did what**.

How many calls? With 104 yelps and 165 peeps on 61 days, a gap of 15 points is found seven times in ten. For a gap of 10 points, a little over twice as much is needed: some 230 and 370 calls on about 140 days (our estimate from the error, not a trial). Calls of different kinds should come close together in time. Only then can a call be told from the mood of the hour.

## Other ape tables we looked at

| Species, study | What is open | Why it does not answer this |
| --- | --- | --- |
| Chimpanzee, [Girard-Buttoz and others 2025](https://zenodo.org/records/13889876) (CC BY 4.0) | 4,322 calls with date, caller, call, event | Events at the call only, nothing on what others did next |
| Chimpanzee, [Bortolato and others 2023](https://doi.org/10.6084/m9.figshare.22214188) | 9,391 calls with caller, group, season | Only whether the event was single or combined |
| Chimpanzee "rest hoo", [three tables](https://figshare.com/projects/An_intentional_cohesion_call_in_male_chimpanzees_of_Budongo_Forest/97508) | Resting bouts of males | Not opened. One kind of call, so kinds cannot be compared |
| Gorilla, [2026 study of departures](https://doi.org/10.60544/wt3k-2279) | 715 travels in the paper; table on SwissUbase | Not opened. Scores the speed and length of travel |

## Next test

The same question on new bonobo days, with the peep-yelp against the peep as the one main comparison, and calls compared within the same ten minutes. The present table cannot confirm it, since the idea came from it.
