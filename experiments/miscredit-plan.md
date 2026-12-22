# Plan · How many codas credited to the wrong whale would fake the silence?

Frozen before the real recordings are compared with the simulated ones. Scorer: [miscredit.py](miscredit.py). Parents: [T-465](../theories/current/own-cycle.md), [T-516](../theories/current/may-own-cycle.md), [T-929](../theories/current/catch-up.md), [T-1132](../theories/current/own-cycle-recount.md).

## Question

After another whale's coda ends, a whale with a tag starts fewer codas for two seconds than its own rhythm predicts. This is the best supported sign so far that whales react to each other's codas. One rival has stayed open on every page: some codas labelled "another whale" may be the wearer's own. A whale pauses after its own coda, so each such mistake fakes a silence. **Nobody has said how many mistakes it would take.**

This is a simulation on recordings that have been used many times. It is exploratory and moves no progress-bar check.

## Recordings and measures

The two sets of tags of T-929, loaded with its unchanged code: S19A (2014–2016; 1,002 silences, 959 starts) and S04 (2018; 244 and 234). They are read separately, never pooled.

Three hazard ratios for the wearer's next start, at equal time since its own last coda (T-465's model):

- **Silence:** within 2 s after the latest end of another coda.
- **Later:** 2 to 4 s after it. T-929 found an excess there and called it "withheld starts return".
- **Joining:** within 1 s after another coda begins ([#737](https://github.com/DenisSergeevitch/whales2human/pull/737)).

"How many" uses T-465's model with the silence alone, because its two values are published (0.776 and 0.676). The rest uses all three in one model.

## Worlds without a response

1. Every wearer coda stays where it is. The other voices of each bout move together by 3 to 10 s, either way. So rhythms and bouts stay real, but nobody responds to anybody.
2. A share *f* of the codas labelled "another whale" become the wearer's own: random codas of the wearer lose their label and replace as many others. *f* runs from 0 to 40% in 12 steps, never more than half of a tag's wearer codas. 400 worlds each.
3. As a variant, whole runs of three codas are mislabelled. 200 worlds each.
4. For comparison, 400 worlds have no mistakes but a real response of the published size: that share of the starts within 2 s never happens.

## Readings, fixed now

| Question | Rule |
| --- | --- |
| **How many mistakes?** | The share at which half of the worlds, and one in twenty, reach the published silence. No reading, two numbers. |
| **Can they fake it?** | Compare the pair (silence, later) with the worlds of every share by its distance from their centre. "Can fake it" if at some share at least 5% of the worlds lie as far out. "Cannot" if at none. |
| **Can they fake joining?** | "Cannot" if at every share at most 2.5% of the worlds reach the real joining. |
| **Can there be so many?** | A coda of the wearer never overlaps another one of its codas. So mistakes lower the share of "other" codas that overlap the wearer. If mistakes sit among the codas within 0.10 ms of the wearer's pulse interval, and real companions of that size overlap the wearer as often as other whales do, the two overlap rates cap the number of mistakes (97.5% limit, bouts redrawn). "Too few" if the cap is below the one-in-twenty share. The output also says how many times more often such companions would have to overlap. |

**Overall, for each set:** "mistakes alone cannot explain the silence" if they cannot fake it. "Mistakes can explain it" if they can and there can be enough of them. Otherwise "only if companions with the wearer's pulse interval overlap it more than others do", with the factor.

## What we already knew

- The two published silences, T-929's pooled bands, and T-1132's split of the 2018 silence into first and second second.
- On S19A 250 of 791 codas near the wearer's pulse interval overlap a wearer coda, and 418 of 1,507 others ([#465](https://github.com/DenisSergeevitch/whales2human/pull/465)). On S04 93 of 241 overlap one.
- Sixty worlds per share from development: half of them reach the silence at about 14% (S19A) and 33% (S04). They also show an excess at 2 to 4 s.
- Not computed before this plan: the real "silence" and "later" in this model for each set, their distance from the worlds, joining against the worlds, and the caps.

## Limits known in advance

- **A pause and a delay look alike.** If a whale really waits and then starts, the later excess appears too. So "can fake it" does not mean that mistakes are the reason.
- **Mistakes are random here.** Real ones may cluster in loud or crowded moments. The variant with runs covers only part of that.
- **The opposite mistake** (another whale's coda credited to the wearer) is not simulated.
- **The cap rests on an assumption** about companions of the wearer's size. That is why the factor is reported.

## Checks

`--gate` reproduces the two published hazard ratios and prints the worlds. A separate agent recounts from this plan without reading the scorer. The scored run happens once, after the push.
