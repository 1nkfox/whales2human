# Plan · Do near codas sit on the wearer's own beat?

@ID@ · Frozen before the near codas are looked at · Scorer: [hidden_beat.py](hidden_beat.py), on top of [miscredit.py](miscredit.py) · Parent: [T-1232](../theories/current/wrong-labels.md)

## Question

After another whale's coda, whales with a tag start fewer codas for two seconds. In the 2014–2016 recordings this silence follows only **near** codas: those labelled "another whale" whose pulse interval matches the wearer's own. [T-1232](../theories/current/wrong-labels.md) left two explanations. Either some near codas are really the wearer's, so the silence is its own pause. Or the wearer holds back after whales of its own size.

**The wearer's rhythm can tell them apart, without audio.** A tagged whale repeats its codas at a steady pace. If one of them carries the wrong label, it still sits on the wearer's beat: one usual interval after the wearer's last coda and one before its next. A coda of another whale has no reason to fall there.

Exploratory: the recordings have been used many times. No progress-bar check moves.

## Measure

- **Usual interval.** The median of the wearer's three intervals before and three after, from start to start, within the bout. At least three must exist. The interval in question is left out.
- **Clear coda.** Labelled another whale, begins after the end of one wearer coda and ends before the start of the next, where the usual interval is known.
- **On the beat.** Both the time since the wearer's last start and the time to its next start are between 3/4 and 4/3 of the usual interval.
- **Result.** The share of clear near codas on the beat.

We chose the window on hidden and far codas alone:

| | S19A, 2014–2016 | S04, 2018 |
| --- | ---: | ---: |
| The wearer's own codas, each hidden in turn, on the beat | 672 of 1,128 (60%) | 92 of 214 (43%) |
| Clear far codas on the beat | 15 of 525 (2.9%) | 3 of 41 (7.3%) |
| Clear near codas, not looked at | 207 | 38 |

**S19A decides.** S04 is reported by the same rules but is too small.

## From the share on the beat to a share of wrong labels

T-1232's simulated recordings, unchanged. The wearer's codas stay, the other voices of a bout move by 3 to 10 s, and other codas are made to begin just before 15, 30 or 45% of the wearer's. Then 0 to 30% of the labels "another whale" go to codas that are really the wearer's. 400 recordings per combination. We count the near codas on the beat in each.

The 95% limits are the shares of wrong labels whose simulated recordings reach the real count, from below and from above, in at least 2.5% of cases, the wider ones over the three amounts of joining. The count stops growing at about 10% wrong labels, so the upper limit is searched from the top.

## Reading, fixed now

T-1232 found how many wrong labels the silence needs. So:

- **Too few wrong labels to explain the silence:** at the upper limit, at most 5% of the simulated recordings reach the published silence, for every amount of joining.
- **Enough wrong labels to explain the silence:** at the lower limit, at least 5% reach it, for every amount of joining.
- **Undecided:** otherwise.

**The strongest rival.** A whale that skips its turn after another whale's coda leaves a double gap too, with that coda inside. So we count the same in T-1232's recordings with holding back (80 to 50% of the starts made, the others lost or returning). We report the largest p with which such recordings reach the real count. If it is above 0.05, "enough" is not a proof of wrong labels, and we say so.

@GATE@

## What we already knew

- T-1232: hazard ratios 0.58 after near and 0.93 after far codas on S19A, 0.79 and 0.64 on S04.
- T-1232: on one tag of S19A (sw061b) 6 of 11 near codas come from the wearer's direction. Two of them, lines 105 and 106, stand where the wearer's next codas would be. That gave the idea for this test. They are among the 207.
- Not known: the timing of any other near coda.

## Limits known in advance

- **A companion that takes over the wearer's beat** would look like the wearer. Far codas do not do it (2.9%).
- **It covers codas between two wearer codas with a known beat.** Those are 207 of 843 near codas on S19A. Near codas that overlap the wearer cannot be its own. For the rest the simulated recordings assume the same share of wrong labels.
- **Wrong labels are random in the simulated recordings.**

## Checks

A separate agent recounts from this plan without reading the scorer. The scored run happens once, on GitHub's machine, from the pushed commit.
