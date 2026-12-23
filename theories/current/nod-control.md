# T-2374 · Our test for a sudden movement does not notice people who nod

**We ran one of our listener tests on people in meetings, who do listen and do nod. It said yes in 1% of samples, no more often than for strangers.** The test is [T-286](../failed/sudden-move.md): does a listener move suddenly in the 2 s after another's call? On whales it failed. That failure is therefore no evidence that whales ignore each other's codas.

**The people do react.** After 4 quiet seconds, nods of agreement rise from 1.8% of 2 s windows before a remark to 12.2% at its end, in 14 of 15 groups. The test misses it for two reasons:

1. **It counts any movement.** People first hold still when somebody starts to speak, and nod later. Added up, nothing is left.
2. **Its "before" is not quiet.** Somebody has often just spoken, and the listener still reacts to that. In T-286 another whale's coda falls in the 4 s before 41% of the codas.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2374](https://github.com/DenisSergeevitch/whales2human/pull/2374) · 23 December 2026 · check of our own test, follows [T-1419](human-control.md) · [plan, public before the score](../../experiments/nod-control/plan.md) · [output](../../experiments/nod-control/output.txt) · [replay](../../experiments/README.md#nod-control)

## Why people

[162 failed pages](../failure-map.md) ask whether a whale's sound changes another whale's movement. A failure means something only if the test would succeed on animals that do listen. T-1419 checked two tests of *calls* on the [AMI meetings](../../SOURCES.md#sami-human-meetings) and left this open: "The movement tests need their own control. The same corpus has head nods."

A run of words is a "coda", a listener's head movement a "sudden movement", a group of four people a "date". Each of 200 samples copies the whale data: 391 calls from four groups, and random movements added until a listener moves in 0.36 of the windows before a call, as whales did. **Strangers** are the same listeners beside the speech of another group's meeting.

## Result

| | Moves before a call | Moves after it | After minus before | Test says yes |
| --- | ---: | ---: | ---: | ---: |
| Whales, T-286 | 0.361 | 0.348 | −0.013 (−0.075 to 0.045) | no |
| **People, whale-like noise, planned** | 0.390 | 0.382 | −0.008 | **1.0%** |
| The same with strangers | 0.364 | 0.366 | +0.002 | 4.0% |
| People, no added noise | 0.163 | 0.152 | −0.011 | 0.5% |

By the rule fixed before the score the test is **blind**: it would have to say yes in half of the samples. We had expected "unreliable".

**Whales and listening people give the same picture here.** That does not make whales listeners. It means the number cannot tell.

## Is the reaction there at all?

Chosen after the score, all 172 listeners. Share of 2 s windows with a movement, for remarks of 4 s and more with nobody else speaking in the 4 s before.

| | Before | First 2 s | Last 2 s | After |
| --- | ---: | ---: | ---: | ---: |
| **Nods of agreement** | **0.018** | 0.048 | **0.122** | 0.099 |
| the same, strangers | 0.066 | 0.057 | 0.073 | 0.075 |
| Any movement | 0.163 | **0.095** | 0.158 | 0.163 |
| the same, strangers | 0.112 | 0.106 | 0.104 | 0.123 |

So the meetings are a fair control. The reaction is strong and the test looks past it.

## Can the test be mended?

Also after the score, share of samples in which it says yes:

| Change | People | With whale-like noise |
| --- | ---: | ---: |
| Only nods of agreement count | 1.0% | 2.5% |
| and only calls after 4 quiet seconds | **31.0%** | **8.5%** |

**Not with 391 calls.** Knowing the right movement and asking for silence first helps, and still misses most samples. With strangers it says yes in at most 2%.

## What follows for whales

- **T-286 stays failed.** Its frozen prediction was not met. What goes is the reading that whales make no sudden movement in answer.
- **Do not add up all movements.** Holding still and moving are both answers. Test them apart, as [T-429](stillness.md) does with stillness.
- **Ask for silence before the call.** [T-429's other test](heard-call.md) asks for 3 s and searches 24 measures. It would notice a 30° turn. This page says nothing against it.
- **Run a movement test on people first.** `score.py` takes any outcome that is a list of times.

## Limits

- **One test of many.** The other movement tests ask about dives, turns, depth or minutes, not about 2 s. They need their own control.
- People see each other, and nodding is a custom. A whale may answer more plainly, or not at all. A plain startle at each coda would have been seen by T-286.
- Remarks last longer than codas, and several people speak in turn. The table of long remarks after silence is 1,115 of 17,765 calls.
- The noise is random in time. A whale's movements come in spells, which makes it harder still.
- For whales the 41% is counted from coda times alone, 424 codas, without T-286's sensor exclusions.

## Checks

A second program by the same agent, with its own reader, counts all 17,765 calls of the 15 groups: any movement 0.158 before and 0.150 after, the same as the first to three decimals. Nods of agreement 0.072 and 0.082 ([output](../../experiments/nod-control/check.txt)). It did not repeat the samples or the forecasts.

Data: Carletta et al. 2005, [AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), CC BY 4.0. Coda times: Sharma et al., [S01](../../SOURCES.md#s01-dominica-dialogues). Test: @Takexito, [#286](https://github.com/DenisSergeevitch/whales2human/pull/286). Idea of the control: @solucas1, [#1419](https://github.com/DenisSergeevitch/whales2human/pull/1419).
