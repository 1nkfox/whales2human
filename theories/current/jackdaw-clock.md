# T-2682 · Undecided: read by the same clock, rising calls did not clearly tell which morning a jackdaw roost leaves first

**We tried this project's rule for fair forecasts on birds whose calls are known to work.** Jackdaws sleep together in winter and leave near sunrise, after an hour of rising noise. When [Dibnah and colleagues (2022)](https://doi.org/10.1016/j.cub.2022.04.032) played recorded calls in one roost, the birds left about 6.6 minutes earlier than with played wind noise.

- **The planned test is undecided.** The birds that left first leaned towards a steeper rise in calling, but chance gives a lean this large in about 1 try in 13 (p = .075). The effect is 0.55, with a range from −0.24 to 1.33. Zero fits, and so does the strength of the published link (about 0.9).
- **The published link itself comes back from the authors' table.** On mornings with a steeper rise the birds left earlier, once cloud and rain are allowed for (correlation −.50).
- **That link was read in a window that ends at the departure.** Such a window can make a link by itself. Here it may have made about half of it, but the share is very uncertain (45%, give or take 32).
- **The played calls are not touched by this.** They remain the good evidence that jackdaws act on the sound.

This is a check of our method. No whale was scored, and nothing here shows that whales listen.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2682](https://github.com/DenisSergeevitch/whales2human/pull/2682) · 24 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/53cf414c63cbdf681adbf9c48b90551ecb637ae6/experiments/jackdaw-clock/plan.md) · [output](../../experiments/jackdaw-clock/output.txt) · [later checks](../../experiments/jackdaw-clock/posthoc.txt) · [second count](../../experiments/jackdaw-clock/recount.txt)

## Why the window matters

Suppose calling simply follows the morning light: quiet, then rising, then level. Take the hour before departure. If the birds leave early, that hour is all rise. If they leave late, it takes in the flat part too, and the rise looks slower. "Steeper rise, earlier departure" then appears though the calls tell the birds nothing.

So we compared mornings **over the same minutes before sunrise**. When the first birds of a morning leave, we look at the 30 minutes that ended 5 minutes earlier. We ask whether calling rose more on that morning than on the other mornings of the same roost, at the same minutes, when the birds were still there.

Clouds delay the departure a lot. So the chance model lets each morning leave with the odds its cloud and rain give, and asks what the calling adds.

## Result

30 mornings at 6 roosts. 24 departures had at least one later morning to compare with, in 63 pairs of mornings. Four more pairs had no sound for the window.

| Calling is read over | Effect of a rise 10 dB an hour steeper | 95% range | p, one-sided |
| --- | ---: | ---: | ---: |
| **The same minutes before sunrise (planned)** | **0.55** | **−0.24 to 1.33** | **.075** |
| Each morning's own last minutes, same pairs | 1.04 | −0.15 to 2.23 | .021 |
| The same minutes, weather ignored | 0.07 | −0.36 to 0.50 | .36 |

The effect is in log odds: 0 is no help, and 0.55 means that the odds of leaving next are 1.7 times as high. The plan asked for p ≤ .05 for a yes and an upper end below 0.9 for a no. Neither holds.

- **By plain count there is no lean.** The morning that left first had the steeper rise in 52% of the 63 pairs. The lean shows only after weather is allowed for, so it depends on that model.
- **Other windows, all planned:** seven choices of length, lead and departure give effects from 0.06 to 1.07. All lean the same way, and p is at or under .05 in two of the seven. The 20-minute windows show the least.
- **No single roost turns the sign.** Without Gweek the effect is 0.13, without Bosvathick 1.02.
- **Low-pitched noise**, which should show nothing, gives −.19 where the calls give −.50.

## How much could the window make by itself?

We gave each morning the calling of the *other* mornings at the same minutes from sunrise, and read it up to its own departure. This holds no news about the morning itself.

| Change of the hour's rise when the birds leave 10 minutes later | dB an hour | Standard error |
| --- | ---: | ---: |
| Measured | −8.9 | 2.6 |
| From the window alone | −4.0 | 2.7 |
| Left over | −4.9 | 3.6 |

The planned output gives this as correlations (−.60 for the window alone). That number misleads: it says how regular the window's effect is and not how large. The table was made after the score to show the size. In invented sound without a window effect, the own-window reading beat the same-clock one by as much as here in only 1 to 2% of sets. That speaks for some effect of the window, but invented sound is simpler than a real roost.

## What this means for whales

- **A window that ends at the dive or the turn can make a link.** Compare with other moments at the same time on the clock, or say why the window cannot matter.
- **An unclear forecast does not show that a call is useless.** Jackdaw calls work when played. Our test says yes in only 58% of tries at the published strength.
- **Playing sounds did more than listening.** 23 mornings at one roost, 7 of them with played calls, gave the authors a clear answer. 30 mornings of listening did not give us one.

## Limits

- The direction was known from the paper before we began. Only the same-clock comparison is new.
- A dark sky could delay both calling and leaving in ways that cloud and rain at the nearest hour do not catch. Even a yes would not have shown a cause.
- The recordings end at the departure, so we could not check whether calling *after* it looks the same.
- Mornings at one roost, sometimes a day apart, share birds and weather. The test takes them as separate.
- Leaving out one morning at a time moves the effect between 0.26 and 1.02. p falls to .05 or under in 2 of the 30 cases.

## What would settle it

About twice as many mornings: with 60, invented sound as strong as the published link passes in 86% of tries (worked out after the score). They should be recorded to a fixed time after sunrise and not only to the departure, with a light meter at the roost.

## Data and replay

Alex J. Dibnah, James E. Herbert-Read, Neeltje J. Boogert, Guillam E. McIvor, Jolle W. Jolles and Alex Thornton (2022), [Vocally mediated consensus decisions govern mass departures from jackdaw roosts](https://doi.org/10.1016/j.cub.2022.04.032), *Current Biology*. Data: [figshare 19076825, version 2](https://doi.org/10.6084/m9.figshare.19076825.v2). The archive states no licence, so we link to it. File checksums are in the [plan](../../experiments/jackdaw-clock/plan.md#data).

```sh
python3 -I experiments/jackdaw-clock/score.py score DIR 0.9
python3 -I experiments/jackdaw-clock/posthoc.py DIR
python3 -I experiments/jackdaw-clock/recount.py DIR
```

Standard library only, under two minutes in all. The second count was written from the plan by the same agent, shares no code with the first and gives the same effect, range and p.
