# T-2406 · Our test of calls before a dive does not notice meerkats, the animals it was copied from

**We ran one of our listener tests on meerkats, whose "move calls" are known to go before the group moves off. With as few cases as the whale test had, it noticed them in 4% of tries, about as often as pure chance (3%).** The test is [T-128](../failed/voice-quorum.md): does a whale dive soon after hearing two or more others? It saw 0 dives after 21 such moments. That zero does not speak against a reaction, not even one as strong as the meerkats'.

**It also matters which call is counted.** After move calls from two or more others a meerkat left its patch 1.5 times as often as expected. After equally many calls of any kind it did not (0.8). T-128 counted every coda, because nobody knows which coda, if any, would be a move call.

This is about our method. It does not show that whales listen, and no whale was scored.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2406](https://github.com/DenisSergeevitch/whales2human/pull/2406) · 23 December 2026 · check of our own test, follows [T-128](../failed/voice-quorum.md) and [T-1416](quorum-descent.md) · [plan, public before the score](../../experiments/meerkat-control/plan.md) · [output](../../experiments/meerkat-control/output.txt) · [later checks](../../experiments/meerkat-control/posthoc.txt)

## Why meerkats

T-128 took its idea from them. [Bousquet, Sumpter and Manser (2011)](https://doi.org/10.1098/rspb.2010.1739) saw meerkat groups double their speed after move calls, mostly when three or more animals called. Close calls, the common contact call, changed nothing. Played back, move calls worked only when other group members called too.

[Demartsev, Strandburg-Peshkin and colleagues](https://doi.org/10.17632/f6y7pcvz9p.1) have since released what we need: wild meerkats with collars, the position of each every second, and calls marked with caller and kind. We used 23 dates and 200 animal-days.

T-128's rules were carried over one by one. "At the surface" became "on the patch", at most 5 m in the last minute. "Dives to 30 m within two minutes" became "is 30 m away within two minutes", and also 15 m, the published speed after move calls. Each case is compared with other moments of the same animal and day. **Strangers** are the calls of another day of the same group.

## Result

| Two or more others called in the last 2 minutes | Cases | Left, 15 m | Expected | Ratio |
| --- | ---: | ---: | ---: | --- |
| **Move calls** | 442 | 50 | 33.6 | **1.49** (1.08 to 2.15) |
| Strangers' move calls, middle of 200 | | | | 0.72, p = .005 |
| As many calls of any kind, middle of 100 draws | 389 | | | 0.77 |
| Move calls against any kind | | | | **1.92** (1.39 to 2.73) |

So the link is there and the kind of call matters, both by the rules fixed before the score. At 30 m only 5 of 442 left and the link is not shown (ratio 1.15, p = .10).

**How often would a small study notice it?** Share with p < .05:

| Cases | Move calls, 30 m, planned | Strangers, 30 m | Move calls, 15 m | Any kind, 15 m |
| ---: | ---: | ---: | ---: | ---: |
| **21, as in T-128** | **4.2%** | 3.3% | 11.5% | 3.5% |
| 100 | 8.0% | 4.5% | 27.5% | 4.5% |
| 400 | 19.5% | 5.0% | 83.5% | 10.0% |
| 800 | 25.5% | 10.5% | 95.5% | 12.5% |

By the planned rule the test is **blind**: it would have to notice in half of the studies. We had expected all three answers.

## T-128's own rule would reject the meerkats too

With all 442 cases p is .002, but T-128 also asks that nothing happens when the calls came 2 to 4 minutes earlier. Here something does, 39 left against 30.0 expected (p = .04). The rule then says "shared timing" and not "support". A real reaction can outlast two minutes, so this safeguard costs true finds.

## We tried to break it

Chosen after the score, 15 m.

- **Is 30 m too hard?** Yes, harder than we planned. At these moments 1.0% were expected to leave, against 3.2% in T-128. At 22 m it is the same 3.2%, and the test notices in 4.5% of studies with 21 cases.
- **Was the group already walking?** With at most a third of the others on the move, the ratio is 2.49 (strangers 1.22). This check was planned.
- **Had the listener only just stopped?** From the second minute of a stay on, 2.19 (1.55 to 3.07).
- **Do move calls only stand out because they come in bunches?** Other calls picked in the same bunches give 0.76.
- **Is it the moment or the hour?** Move the calls by 4 minutes or more and the ratio falls to between 0.6 and 1.2.
- **How many callers?** One 1.08, two 1.47, three 2.04, four or more 1.38 with few cases. This agrees with the published step at about three.
- **One group does not show it.** The group of 2017 alone gives 0.94 with 6 departures. The other two give 1.77 and 1.53. Leaving out any one date gives 1.32 to 1.65.

## What follows for whales

- **T-128 stays failed, and says less than it seemed.** Its page already warned of low sensitivity. Now there is a number from an animal that does react.
- **Hundreds of cases are needed,** about 400 when one in thirteen leaves anyway. For anything as rare as a dive at those moments, 800 were not enough at 22 m.
- **Do not add up all codas.** A test that counts any coda can miss a reaction to one kind. Counting kinds apart needs still more cases.
- **Compare with strangers, not with 1.** With no link at all the T-128 count gives 0.72, not 1. Probably because a case is the first such moment of a stay, while leaving comes at its end.

## Limits

- **A link is not proof of listening.** In our synthetic groups, restless minutes that raise calls and leaving alike passed the same check in 19 of 20 studies. Two callers in the *next* two minutes also go with leaving, 1.30 (0.94 to 1.81). That meerkats react rests on the published playbacks.
- For the same reason "the kind matters" may mean that move calls are the sound of restless animals.
- A walk is not a dive, and a coda may work more strongly or not at all. A stronger reaction might be noticed.
- Larger studies are drawn again and again from 121 bouts of calling, so the shares for 100 and more are rough.
- One test. [#155](https://github.com/DenisSergeevitch/whales2human/pull/155), which starts from the dive and looks back, was not tried here.

## Checks

A second program by the same agent, with its own reader and no shared code, finds the same 30,360 moments, 442 cases, 50 and 5 departures and 33.6 and 4.4 expected ([output](../../experiments/meerkat-control/check.txt)). It did not repeat the strangers, the draws or the small studies. A rerun of the score gave the identical output. No person has checked this.

Replay, about two minutes, standard library, Python 3.11 or newer. `DIR` holds the unpacked [archive](https://data.mendeley.com/public-api/zip/f6y7pcvz9p/download/1):

```sh
python3 -I experiments/meerkat-control/score.py --test
python3 -I experiments/meerkat-control/score.py DIR
python3 -I experiments/meerkat-control/posthoc.py DIR
python3 -I experiments/meerkat-control/check.py DIR
```

Data: Demartsev, Strandburg-Peshkin and colleagues, [doi:10.17632/f6y7pcvz9p.1](https://doi.org/10.17632/f6y7pcvz9p.1), CC BY 4.0, to [Demartsev et al. 2024](https://doi.org/10.1098/rstb.2023.0188). Whale test: @siriusfreak, [#128](https://github.com/DenisSergeevitch/whales2human/pull/128).
