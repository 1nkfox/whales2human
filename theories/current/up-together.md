# T-2405 · Four companions came up together even when they had gone down minutes apart (30 times, 19 by chance)

**The planned test says yes, and one stricter check does not confirm it. Read it as a strong lead from one group of whales.**

Four sperm whales that hunted close together often came back to the surface within two minutes of each other. That could simply be left over from the start: they leave together, dive for about as long, and return together. **That is not the whole story.** In 30 of the 51 cases the two dives had begun more than five minutes apart, and there chance gives 19 (p = .010).

So something seems to bring these whales into step **during** the dive, hundreds of metres down, where they can hardly see each other. There is no sound in these records. **This does not show that they listen to each other.**

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2405](https://github.com/DenisSergeevitch/whales2human/pull/2405) · 23 December 2026 · follows [T-1565](../failed/together-again.md), [T-1669](gulf-clocks.md) and [T-1434](../failed/end-together.md) · [plan, public before the score](../../experiments/up-together/plan.md) · [output](../../experiments/up-together/output.txt)

## Why this question

T-1565 and T-1669 found that these whales come up together more than by chance, and could not say why. At the surface whales can see and touch. Below, sound is what is left. So the place where they get into step matters.

| Explanation | Dives begun within 5 min | Dives begun further apart |
| --- | --- | --- |
| Carried over: leave together, dive for the usual time | as chance | as chance |
| Joint dive: agreed at the surface, same length | more than chance | **as chance** |
| Meeting: the return is timed by the companion | more than chance | **more than chance** |

## Result

Depth once a second on four whales in the Gulf of California, 27 to 30 March 2007 ([Irvine et al.](https://doi.org/10.5441/001/1.rj857167), CC0). For chance every whale keeps the times at which it went down, and its dive lengths change places among neighbouring dives.

| Came up within 2 min of a companion | Cases | By chance | p |
| --- | ---: | ---: | ---: |
| **Dives begun more than 5 min apart (decides)** | **30** | **19.4** (12 to 28) | **.010** |
| Dives begun within 5 min | 21 | 13.1 | .017 |
| All | 51 | 32.5 | .0006 |

By the rule fixed before the score this reads **"they meet"**. The total of about 50 was known from T-1669. How it divides was not.

**Made-up whales** show what the rule can do. Whales that ignore each other below pass in 1 to 4% of tries, also if they wait for each other at the surface or find the same food. Whales that dive as a pair and do nothing else pass in 4 to 6%. Whales that meet as often as these pass in 62%.

**The lead of T-1434 is on the line.** Dives begun within five minutes ended 7.7 min apart, 9.2 by chance (102 pairs). The planned p is .0498, just inside its limit of .05. Five other runs of the same shuffling give .038 to .058. That is no clear repeat.

## Attempts to break it

The rows above the middle line were planned, those below it were chosen after the score ([after.txt](../../experiments/up-together/after.txt)).

| Dives begun apart | Cases | By chance | p |
| --- | ---: | ---: | ---: |
| More than 3 min apart / more than 10 min | 37 / 22 | 23.4 / 15.0 | .004 / .040 |
| Up within 1 / 3 / 5 min | 14 / 38 / 57 | 9.2 / 28.1 / 46.1 | .07 / .02 / .02 |
| From hour 6 / 9 / 12 after the last tagging | 25 / 23 / 19 | 17.2 / 16.0 / 13.9 | .04 / .04 / .09 |
| **Without the pair 4405841 and 4405963** | 20 | 15.3 | **.10** |
| *Chosen after the score* | | | |
| Chance from whole records slid by up to 40 min | 30 | 20.0 | .010 |
| **Chance in which no dive may outlast the next start** | 30 | **23.5** | **.07** |
| Occasions instead of cases | 25 | 17.5 | .02 |
| Without 4405963 | 10 | 8.0 | .27 |
| Hours 3 to 9 / 9 to 27 / 27 to 53 | 7 / 15 / 8 | 3.5 / 8.0 / 7.7 | .05 / .01 / .51 |

**The weakest spot is the second kind of chance.** Our planned shuffling lets 14% of the dives last past the moment when the whale really went down again. Without such dives chance rises to 23.5 and the result misses .05. This stricter version also uses the whale's *next* start, and a whale that comes up early to meet goes down early too, so it hides part of a real meeting: on made-up whales that meet, it finds [55% where the planned one finds 67%](../../experiments/up-together/after-chance.txt). Both raise false alarms in 1% of tries. Sliding whole records makes no impossible dives and gives .010, but it does not keep the common starts. We cannot call the objection answered.

**It is mostly one whale and one day.** Ten of the 30 cases are the pair 4405841 and 4405963, another ten 4400837 and 4405963. After hour 27 nothing is left.

**Who changes its dive?** Not shown. The first whale down stayed 3.2 min longer than in its dives around, by chance 2.2. The later one 2.2 min shorter, by chance 3.6.

**Clocks.** T-1669 could not rule out errors of a minute or two. With made-up errors of up to one minute the count falls to 28 in the middle case, with two minutes to 24 ([output](../../experiments/up-together/after-clocks.txt)). An error blurs joint cases and does not make them.

**A control.** Four whales tagged a week later, mostly kilometres apart, show nothing: 13 cases begun apart, 18.2 by chance.

A [second program](../../experiments/up-together/recount.py) by the same agent, written from the plan with nothing shared, gives 21 and 30 cases, 13.1 and 19.2 by chance.

## Limits

- **One group on one occasion**, used here before for other questions. The p-values speak about these two days.
- **Something outside can bring two whales up at once:** a boat, or prey that leaves. The test cannot tell this from a meeting.
- No sound. At one or two kilometres the whales could probably hear each other's clicks, but nothing here measures it.
- Whales that ended a dive early for each other should show a shorter or longer dive. We see no sign, and 30 cases are too few to expect one.

## What would settle it

Another close group with depth on every whale for a day or more. Freeze this rule with the stricter chance, no dive past the next start. With sound on the tags the next question is whether the companion's clicks stop first ([T-1229](companion-stop.md)).

The pressure tags off Dominica cannot do it: T-1434 had 73 dives in all, so only a few cases begun apart can be expected.

## Replay

Needs Python 3.11 or later and numpy. `dives.csv` is included, so the archive is needed only for the first line.

```sh
python3 -I experiments/up-together/dives.py accessory.csv.zip > dives.csv   # SHA-256 9a72544b…
python3 -I experiments/up-together/up_together.py score
python3 -I experiments/up-together/recount.py
python3 -I experiments/up-together/after.py
python3 -I experiments/up-together/after_chance.py
python3 -I experiments/up-together/after_clocks.py
```

Data: Ladd M. Irvine, Bruce R. Mate, Daniel M. Palacios and Tomas M. Follett (2019), Movebank Data Repository, CC0 ([S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags)). Paper: [Irvine et al. 2017](https://doi.org/10.1002/ece3.3322).
