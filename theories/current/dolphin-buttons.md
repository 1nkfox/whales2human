# T-2537 · Two dolphins press together more often when there is a whistle, also within the same day and task

**A published link between a call and a joint act holds up when like is compared with like.** [King et al. (2021)](https://doi.org/10.1098/rsos.202073) taught two pairs of bottlenose dolphins to press two buttons within 1 s of each other. Trials with a whistle succeeded more often. We compared trials of the same pair, day, training phase and release delay: **75% succeeded with a whistle and 54% without.** The three tests planned before the score all said yes, but we withdraw our reading of the second: it cannot tell a helpful whistle from a good mood.

**What the whistle does stays open.** Nobody chose at random when the dolphins whistled. A good mood, a moment of attention, or simply both dolphins being near the buttons for longer, could bring both the whistle and the success. These are two pairs in one lagoon, not a rule for dolphins, and nothing here is about sperm whales.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2537](https://github.com/DenisSergeevitch/whales2human/pull/2537) · 24 December 2026 · second look at a published result on its authors' table · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/2e5084a557425188cf7a1b29639ac81f8936f03c/experiments/dolphin-buttons/plan.md) · [output](../../experiments/dolphin-buttons/score.txt)

## Why it matters here

This project asks whether a sound of one whale bears on what another does next. In sperm whales [no such forecast has held yet](../../README.md). The button task is one of few cases in toothed whales where a joint act is measured to a hundredth of a second and the calls are counted. So it is worth knowing whether it stands.

## The task

Each dolphin swims about 11 m to its own button. One is often released up to 20 s after the other and must be waited for. If the presses are within 1 s, both get fish. The table has 1,021 trials: 478 of two females on 20 days, 543 of two males on 23 days.

## Result

Success and whistling both changed over the months of training, so a link could appear by itself. We compare whistled and silent trials only inside a block: the same pair, day, session, phase and delay group. An odds ratio of 1 means no link.

| Planned question | Rival it tests | Odds ratio | 95% interval | Reading |
| --- | --- | ---: | --- | --- |
| **1. Does the link hold inside a block?** | training mix | **3.14** | 1.87 to 5.29 | yes |
| **2. Is this trial's whistle a better sign than the whistles of the trials just before and after?** | good and bad stretches | **1.92** times | 1.09 to 3.38 | yes, reading withdrawn |
| **3. Does it separate a success from a near miss, where both dolphins pressed up to 3 s apart?** | one dolphin never came | **2.02** | 1.23 to 3.34 | yes |

By the rule fixed before the score the verdict is **yes**. The rule says yes in 72% of made-up sets with a link of the published size and in at most 0.3% of sets with no link. It also says yes in many sets where a hidden mood drives both whistle and success (see question 2).

**Part of the published link is training mix.** It is 41% of the males' extra whistled successes and 19% of the females'. The rest is not.

| Same block | With a whistle | Without |
| --- | ---: | ---: |
| Females | 79% | 60% |
| Males | 71% | 47% |
| Both | **75%** | **54%** |

**The days agree.** 25 days lean towards the link and 6 against. No single day decides questions 1 and 3.

## How firm is each answer

**Question 1 is firm.** It holds for each pair alone (3.60 and 2.82), for blocks of the exact delay and the same dolphin sent second (3.16), and for runs of five trials in a row (2.19). A second method that deals the whistles again inside blocks gives p below .0001 for the females and .0005 for the males.

**Question 2 does not do its job.** The idea was that a mood lasts longer than one trial, so it would make the neighbours' whistles count about as much. After the score we made up moods strong enough to give the link of question 1. Question 2 then says yes too often, though the whistles do nothing:

| Share of the mood kept from one trial to the next | Question 2 says yes | Lead of this trial as large as the real one |
| --- | ---: | ---: |
| 0.95 | 12% | 10% |
| 0.8 | 35% | 21% |
| 0.5 | 75% | 59% |

The plan had tried weaker moods and found 4% and 16% for the first two rows. So a mood, above all a short one, stays possible. The answer also hangs on one day: without 6 February 2018 of the females it is undecided. What we see is this:

| Odds ratio for the whistle on | the trial before | this trial | the trial after |
| --- | ---: | ---: | ---: |
| Females | 0.90 | **3.28** | 1.35 |
| Males | 1.83 | **2.06** | 1.40 |

**Question 3 holds for the males alone (1.98), not for the females alone** (2.12, interval 0.68 to 6.56). They have few near misses, and our plan expected this. In runs of five trials it is 1.52 for both pairs together and undecided.

## What still could explain it

**More time to whistle.** The table has no trial lengths. If one dolphin presses too soon, the trial may have had less time in which to whistle. With a steady whistling rate a near miss would need about 25% less whistling time than a success in the males, and 44% less in the females. That is not absurd. Against it, whistles were counted until the sound that ends the trial, and in a near miss that comes later after the first press.

**The whistle may mark that both are ready, not when to press.** This is from checks chosen after the score. Whistled trials have shorter gaps between presses, as published. Among successes alone we see no such difference:

| Log of the gap, whistled minus silent | All trials with two presses | Successes only |
| --- | ---: | ---: |
| Females | −0.37 (t = −2.4) | +0.06 (t = 0.5) |
| Males | −0.44 (t = −3.7) | −0.15 (t = −1.2) |

So the whistle goes with fewer failures. We see no sign that it makes a good press finer. The successes are already close, 0.35 s in the middle, so a small gain could be missed.

**The last whistle.** The paper also reports that success was likelier when the first press came after the last whistle (chi-square 149 for the males). In a failure the gap is longer, so a whistle falls into it more easily by luck. Made-up whistles that ignore the presses give a chi-square of up to 86 on the real gaps. Luck can thus make part of this link, but in our settings not all. The table has no whistle times, so this second result **was not tested**.

**The coders were not said to be blind.** The success and failure sounds are on the recordings on which the whistles were counted.

## What the authors claimed

Their main numbers come out the same from their table: both deviances (11.89 and 19.789), the 405 male trials used for whistle timing, and the t values to about 0.1. They wrote that the result does not extend beyond the two pairs. Our check supports the link and leaves the word "coordinate" as an interpretation.

## Limits

- Only 580 of the 1,021 trials count in question 1. In the others the block had no silent trial, no whistled one, or only one outcome. The males whistled on all 137 trials of phases 2 to 4.
- The link is uneven over phases (females 8.27 in phase 3 and 0.90 in phase 5). Most phases have too few days for an interval.
- This is the authors' own data again, not new dolphins. The same males were later tested in noise ([Sørensen et al. 2023](https://doi.org/10.1016/j.cub.2022.12.063)), but the released file does not say on which trial a whistle fell.

## What would settle it

The start, whistle and press times of every trial. The question is then what a whistle at a given moment does to the partner's next seconds, compared with moments just as far into other trials. A list of whistles for each of the 200 later trials would give an independent check. Best of all would be a trial in which the partner cannot hear the whistle.

## Data and replay

King, Guarino, Donegan, McMullen and Jaakkola (2021), Figshare [10.6084/m9.figshare.14176920.v1](https://doi.org/10.6084/m9.figshare.14176920.v1), CC BY 4.0. Not copied here. The program checks the file's SHA-256.

```sh
curl -fsSL https://ndownloader.figshare.com/files/26724123 -o table.csv
python3 -I experiments/dolphin-buttons/score.py --score table.csv
python3 -I experiments/dolphin-buttons/after.py table.csv
```

The first takes seconds, the second under a minute. `score.py --worlds table.csv` runs the made-up dolphins in a minute.
