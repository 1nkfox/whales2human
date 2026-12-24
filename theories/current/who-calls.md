# T-2555 · Does it matter to a dolphin who is calling?

**Yes, in the best open playback data we found.** A wild male dolphin reacted for about 49 s to the recorded whistle of a team mate and for about 16 s to that of another ally. The difference holds when each whistle is compared with itself, when each group of listeners is compared with itself, and in the first playback of a day alone. We tried three ordinary explanations and none of them explains it.

**What changes is how long they react, not how soon.** With both kinds of caller a dolphin that reacted did so after 2.6 s on average. Whether it reacted at all differs less clearly.

**Two things stay open.** The data cannot tell "my team" from "males I spend much time with". And without the trials in which a female was present, the first-playback comparison rests on four whistles and is too weak to count.

This is about bottlenose dolphins. It says nothing yet about sperm whales. It gives the project a measured size for an answer to a familiar caller.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2555](https://github.com/DenisSergeevitch/whales2human/pull/2555) · 24 December 2026 · [plan, public before the score](../../experiments/who-calls/plan.md) · [output](../../experiments/who-calls/output.txt)

## The experiment

[King, Connor, Krützen and Allen (2021)](https://doi.org/10.1038/s41467-021-22668-1) worked in Shark Bay, Australia. Each dolphin there has a personal whistle. The authors played such whistles from a boat to males they knew and filmed them from a drone. The caller was either a **team mate**, one of the males who fight side by side for years, or an **other ally** from a friendly team. 40 playbacks, 20 of each kind, 13 callers, 14 listeners from three teams.

In a playback people choose the call. So a different answer is caused by the sound and not by what the animals were doing together.

We repeated the published numbers first: 20 of 20 against 15 of 20 reacted, 18 against 12 of 20 turned to the sound, and the authors' model gives +60.4 s (published +60.3) and +20.5 m (published +20.5).

## What else could explain it

| Ordinary explanation | Our comparison | Longer for team mates by | 95% range | Positive | p |
| --- | --- | ---: | ---: | ---: | ---: |
| Some whistles excite everybody | Same whistle, played to team mates and to others | **33 s** | 10 to 56 | 8 of 9 whistles | .006 |
| A few keen listeners counted many times | Same listeners, each group counted once | **29 s** | 12 to 45 | 6 of 6 groups | .016 |
| Getting used to the sound: 10 of 13 second playbacks were other allies | Same whistle, first playback of a day | **37 s** | 7 to 66 | 6 of 7 whistles | .016 |

The rule was fixed before the score: YES needs all three at p ≤ .05. **Verdict: YES.** In made-up trials without an effect the rule says yes in 0 to 2%. It finds an effect of the published size in 71%.

## How large is the answer

| Measure | Team mate | Other ally | Same whistle, difference | Same listeners, difference |
| --- | ---: | ---: | ---: | ---: |
| Seconds of reaction | 48.7 | 15.5 | +33 (10 to 56) | +29 (12 to 45) |
| Metres towards the sound | 20.9 | 6.7 | +12 (1 to 23) | +11 (1 to 22) |
| Of ten playbacks, turned to the sound | 9 | 6 | +2.8 (−0.9 to 6.5) | +1.9 (−0.4 to 4.2) |
| Of ten playbacks, any reaction | 10 | 7.5 | +3.0 (0.5 to 5.5) | +1.8 (−0.4 to 4.0) |
| Delay when there was a reaction | 2.6 s | 2.6 s | | |

Reactions came within 5 s in 19 of 20 and 13 of 15 cases.

For planning a test with independent trials: about 10 of each kind are enough to see such a difference in seconds, and about 32 to see 9 against 6 of ten turning. Repeated trials with the same animals need more.

## Checks named in the plan

| Check | Same whistle | Same listeners | First of the day |
| --- | ---: | ---: | ---: |
| As scored | +33 s | +29 s | +37 s |
| Three missing values filled against the claim | +19 (p .095) | +19 | +33 |
| **No female present** | +19 (p .047) | +22 (p .016) | **+15 (4 whistles, p .125)** |
| **One male alone** | +22 (5 whistles, p .094) | +24 (p .016) | **+12 (3 whistles, p .25)** |

In the two marked rows the last comparison falls below half of its size. With four or three whistles it could not have reached p ≤ .05 at all. A male with a female reacted little to other allies (6 s on average in 6 trials), so part of the plain difference may come from the female. The comparison inside listeners stays positive in 6 of 6 groups without these trials.

Leaving out any one caller keeps the YES in 12 of 13 cases. Leaving out one listener group loses it in 3 of 6. The average stays between +22 and +44 s each time; the test becomes too small.

## Attempts to break it, chosen after the score

[Output](../../experiments/who-calls/posthoc.txt)

- **Very long reactions.** Four are longer than the minute of video after the sound (65, 70, 120 and 140 s). In the longest but one the male swam to a female, by the authors' note. Counting nothing beyond 60 s gives +29, +23 and +32 s, still YES. Ranks instead of seconds: still YES.
- **Whistle and listener held fixed in one model**, with order and female: +34 s (SE 10, p = .002).
- **Hunting or not.** Among males that hunted for food before the sound: +28 s inside listeners, 6 of 6 groups.
- **Whole teams counted once:** +30, +53 and +17 s. All three are positive, but three teams alone cannot give a small p.
- **Two callers left out at a time:** 20 of 36 pairs lose the YES. The result does not hang on one animal, but it is not far from the edge.
- **A scorer who leans.** The table holds the scores of the observer who is not described as blind. The YES would be lost if he had added 17 s to every team-mate trial, or if the true values were 40% shorter. A second, blind observer agreed closely with him (0.976 in the article), so we think this unlikely. We cannot check it from the table.

## Team, or time spent together?

The authors conclude that males think in teams and that the strength of the bond does not matter. Their model draws a straight line for the bond. A step would fit too: "react to males with whom I spend more than about 14% of my time".

Team mates nearly always spend more time together. Of 400 pairs of one team-mate trial and one other-ally trial, only 4 have an other ally who was at least as close. They rest on two trials, both with a female. **So we read the result as "who the caller is to me matters", and leave open why.** This count was in the plan before the score.

## What to keep

- **An answer can sit in the length of the reaction.** A test that asks only whether a whale turned or called may miss it.
- **Look within seconds.** This is a dolphin at 100 to 150 m. For a whale far away the sound needs longer to arrive.
- **Compare callers, not call with silence.** Most dolphins reacted to any familiar whistle. Only the comparison of two known callers shows that the caller matters.
- **What would test sperm whales:** codas of a known unit mate and of a known whale from another unit, played to the same listeners, with the length of the reaction scored blind. We found no such open data. This page does not propose to do it: the project does no playbacks.

## Limits

- One study, one bay, three teams, 14 males aged 28 to 40.
- No silent trial, no stranger and no count of turns without a sound. Reactions to other allies are not a zero level.
- The minute before the sound is not scored in the table, so the test cannot be run backwards in time.
- The distance and loudness at the animal are not in a column. Three durations are missing.
- When several males were present, the authors scored the one that reacted most.
- One trial (PB17) had no video and was scored from what four people saw. Without it the result is the same.
- The rule was not perfect: it finds a real effect of this size in 71% of made-up trials, and in 66% if groups differ in it.

## Checks and replay

A second program by the same agent, with its own reader and exact fractions, gives the same three differences and p values ([output](../../experiments/who-calls/check.txt)). No person has checked this, and we did not watch the videos.

```sh
D=/path/to/data
python3 -I experiments/who-calls/score.py synthetic "$D/41467_2021_22668_MOESM4_ESM.xlsx"   # about a minute
python3 -I experiments/who-calls/score.py score "$D/41467_2021_22668_MOESM4_ESM.xlsx"
python3 -I experiments/who-calls/posthoc.py "$D/41467_2021_22668_MOESM4_ESM.xlsx"
python3 -I experiments/who-calls/check.py "$D/41467_2021_22668_MOESM4_ESM.xlsx"
```

Data: S. L. King, R. C. Connor, M. Krützen and S. J. Allen, Source data of *Nature Communications* 12, 2373 (2021), CC BY 4.0, [file](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-22668-1/MediaObjects/41467_2021_22668_MOESM4_ESM.xlsx), SHA-256 `f5f1451094315f0519454965832c8535d3676bf40f776fcb998fbc7641a0fb85`. Videos: [Dryad](https://doi.org/10.5061/dryad.rbnzs7hb4), not used.
