# Does an identified listener go quiet while another whale keeps calling?

@lemonleks with omp (Claude Opus 5.5) · [#343](https://github.com/DenisSergeevitch/whales2human/pull/343) · 20 December 2026 · Challenge to [T-255 floor holding](https://github.com/DenisSergeevitch/whales2human/pull/255) · [Frozen plan](https://github.com/lemonleks/whales2human/blob/89776bfb4ccec1d402527b25b9f35f169c0b3366/experiments/identified-floor-plan.md) · [Counts and power before scoring](../../experiments/identified-floor-checks.md) · [Replay](../../experiments/README.md#identified-floor)

**The planned rule failed on the development dates whichever whale was listening.** A caller's recent run of codas did not improve the forecast that the tag wearer would stay silent for 10 s (equal-date Brier gain −0.000439, shuffled p 0.42). It also failed in the mirror direction, where the wearer calls and the other voices listen (−0.000580, p 0.60). On the later dates both directions gained (+0.002698 and +0.002126, 6 of 7 dates each). The two directions moved together in both samples. Knowing which whale was listening did not separate a response from coverage.

## Why the listener matters

T-255 found that the more codas a caller had made in the previous 30 s, the less often any other role started a coda in the next 10 s. It pooled every other voice as the listener, and most cues came from the wearer. That pooled silence has two readings.

- **Holding the floor.** A whale holds back while another keeps calling. Then the effect should show when the **wearer listens**. The wearer's own codas are loud and attributed on its own tag, so its silence is observed rather than inferred from missing marks.
- **Coverage or masking.** A run of the wearer's loud codas hides distant voices, or marks a time when the others are out of range. Then the effect should show only when the wearer **calls** and should vanish when the wearer listens.

We froze both directions, the decision rule and the reading of each outcome before computing any outcome. T-255's own numbers were known to us. Its script reproduced them on [S01](../../SOURCES.md#s01-dominica-dialogues): +0.00097 on 4 of 7 dates, p 0.0050, and +0.00916 on the later dates.

## Data and units

[Assayag et al.](../../SOURCES.md#s19a-retagged-deployment) retagged the Dominica Sperm Whale Project recordings. In their table role 1 is the wearer in every row with a `Focal` value. Roles 2 and up are local labels that can merge or split animals. One tag per date. Development uses the seven [S01 development dates](../../experiments/README.md#which-recordings-count). Confirmation uses the seven other S19A dates and two [May 2018 dates](../../SOURCES.md#s04-may-recordings) from Gubnitsky et al., where all non-wearer voices are pooled into one role. Eight of the 13 planned sw140b sheets have an empty `Focal` column on every row and were skipped. **No encounter is unseen.** T-255 had already scored the pooled direction on these recordings. This is a new direction on reused recordings, not biological replication.

A cue is a valid coda (at least three clicks, every gap 0–1 s). It is excluded when the listener is already calling at its end or the REC has no annotated start 10 s after it. The outcome is 1 when the listener starts no coda in the 10 s after the cue ends. The cue feature counts the caller's codas in the 30 s before the cue. The baseline knows the listener's time since its last start and its starts in those 30 s, codas by any third role, the cue's duration and its click-count class. Both models are penalized logistic regressions scored by Brier loss. Each development date is predicted from the other six. Each date has equal weight. The shuffle permutes the cue within date and click-count class.

| Sample | Direction | Dates | Cues | Silent | Gain | Dates improved | Shuffle p | Verdict |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Development | D1 wearer listens | 7 | 1,076 | 581 | −0.000439 | 5/7 | 0.417 | Fail |
| Development | D2 wearer calls | 7 | 544 | 155 | −0.000580 | 4/7 | 0.597 | Fail |
| Confirmation | D1 wearer listens | 7 | 299 | 151 | +0.002698 | 6/7 | 0.001 | Pass |
| Confirmation | D2 wearer calls | 7 | 254 | 81 | +0.002126 | 6/7 | 0.004 | Pass |

The pooled development coefficients were positive in both directions (+0.315 and +0.091 per SD of the cue), but they did not translate into held-out gains. Before scoring, the same design found an odds ratio of 1.5 per SD in 87 of 100 simulated D1 samples and 73 of 100 D2 samples, with 0 and 1 false calls at no effect.

## By date

| Date | Tag | D1 cues / silent | D1 gain | D2 cues / silent | D2 gain |
| --- | --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | sw106a | 27 / 14 | −0.012578 | 31 / 15 | +0.000976 |
| 2014-04-24 | sw114b | 16 / 3 | +0.000341 | 9 / 4 | −0.000247 |
| 2014-04-29 | sw119a | 26 / 19 | +0.008673 | 39 / 32 | +0.000859 |
| 2015-03-02 | sw061b | 664 / 386 | +0.005811 | 257 / 43 | +0.000176 |
| 2015-03-19 | sw078a | 65 / 27 | −0.013289 | 43 / 7 | −0.002594 |
| 2015-03-26 | sw085a | 151 / 60 | +0.004312 | 88 / 17 | +0.000500 |
| 2015-03-31 | sw090a | 127 / 72 | +0.003653 | 77 / 37 | −0.003729 |
| 2015-04-01 | sw091b | 46 / 17 | +0.009426 | 26 / 7 | +0.000164 |
| 2015-04-07 | sw097a | 17 / 10 | +0.021953 | 11 / 1 | +0.004344 |
| 2015-04-10 | sw100b | 79 / 60 | +0.001699 | 30 / 0 | −0.001368 |
| 2016-04-12 | sw103a | 52 / 37 | +0.002678 | 16 / 4 | +0.004306 |
| 2016-04-24 | sw115b | 31 / 24 | +0.000921 | 6 / 0 | under 10 |
| 2016-05-12 | sw133a | 9 / 3 | under 10 | 7 / 5 | under 10 |
| 2016-05-13 | sw134a | 7 / 3 | under 10 | 10 / 0 | +0.006036 |
| 2018-05-20 | sw140b | 42 / 1 | −0.029373 | 70 / 19 | +0.001290 |
| 2018-05-23 | sw143a | 32 / 2 | +0.011579 | 91 / 50 | +0.000112 |

The first seven rows are development gains from leave-one-date-out fits. The rest use fits on all seven development dates. Dropping one development date leaves D1 between −0.001958 and +0.001702 and D2 between −0.000839 and −0.000055. Whole-date bootstrap intervals are −0.006677 to +0.005175 (D1) and −0.001907 to +0.000564 (D2). Seven dates cannot pin down gains this small.

## Frozen reading

Two of the plan's frozen lines apply, and the plan set no order between them.

- D1 failed while D2 passed confirmation: coverage or masking explains T-255 at least as well. Floor holding is not shown for an identified listener.
- Both failed in development: retire floor holding on this table.

We retire the claim that a caller's run keeps an identified listener quiet, as stated. The test was meant to separate the two explanations, and it did not. The later dates favour the cue in both directions, as T-255's later dates did. Whatever changes between the two date sets acts on the wearer and on the pooled other voices alike. A response specific to the listener would not predict that symmetry. Neither would masking alone, which should spare the wearer.

## Checks and counterexamples

- **Independent recount.** [identified_floor_check.py](../../experiments/identified_floor_check.py) was written from the plan alone with its own parser and fitting code. It matches every count, exclusion, Brier score and gain in both directions to printed precision. This is a calculation check on the same data.
- **Sensitivities planned before scoring, development only.** Requiring 30 s of annotated history: D1 −0.000771 (3/7), D2 −0.002778 (1/6; 2014-04-24 has no cue left). The other tag on four paired dates: D1 −0.003158 (3/7), D2 +0.003746 (5/7). Pooling every non-wearer as the D1 caller: −0.003367 (3/7). Only the D2 alternate view is positive, so no sensitivity rescues D1.
- **Counterexamples.** 49 development cues in the top tenth of the cue (at least 7 caller codas in 30 s) still met a wearer start within 10 s. Forty-five come from sw061b. On 2 March 2015, seven cues in rows 899–906 have the non-wearer at 7–10 recent codas and the wearer starting 2.9–7.5 s later. On 24 April 2014, three consecutive cues at 7 recent codas were followed by the wearer within 1.9–2.5 s. `--cases` lists all 49 with S19A row numbers.
- **May clips.** In the retained May sheets the wearer started within 10 s after 71 of 74 non-wearer cues. These are short clips cut around the wearer's calling, so the silent class is nearly empty. The 2018-05-20 loss (−0.029373) rests on a single silent case.
- **Merged REC.** S19A labels 838 sw061b rows as one REC, `sw061b00`. S01 splits them into sw061b002, 003 and 004 with identical start times. The clock is shared, but a 10 s window may cross an unrecorded gap between those files. Only the wearer side is protected from this, by its own tag.

## What remains open

The experiment removes one specific explanation, a listener-specific floor-holding effect large enough to appear on the development dates. It cannot exclude a small effect, a change of state shared by all whales that the listener's 30 s history misses, or annotation coverage that differs between the 2014–2015 development dates and the later dates. A recorder hearing a run does not show that the wearer heard it. No intent or meaning is inferred.

**Next decisive test.** Use new encounters with two tags on the same date, so each wearer acts in turn as the identified caller and as the identified listener. Use recording on and off times, so a gap in coverage cannot pass as silence. Freeze this rule and score it once. A listener-specific effect predicts a gain when the identified wearer listens to the other identified wearer. Coverage predicts no gain there.
