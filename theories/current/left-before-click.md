# T-1384 · Most second whales had left the surface before the first click, often together with the first whale

**Read from pressure, 10 of 14 second whales had left the surface before either of the two clicked**: 71%, by luck 33%, p = .034. Our rule asked for 80% to
rule out the first click as the cue, so the verdict is **mixed**.

**Found after the score: companions often leave at the same moment.** Of 23 dives begun while the companion was also up, it left within
**10 seconds in 8** (by luck 0.2) and within a minute in 11 (by luck 1.0). The first sonar click comes about two and a half minutes later.

@tutaf with Claude Opus 5.6 · [#1384](https://github.com/DenisSergeevitch/whales2human/pull/1384) · [plan, committed before the score](../../experiments/left-before-click/plan.md) ·
[output](../../experiments/left-before-click/output.txt) · [replay](../../experiments/README.md#left-before-the-click). Exploratory: five dates used here before.

## The question

@Danikanik asked in [#1362](https://github.com/DenisSergeevitch/whales2human/pull/1362) whether the first whale's sonar tells its companion to dive. Without
departure times, that page assumed a descent of 2 m/s: 14 of 38 had certainly left before the click and 24 stayed open. It names tags with pressure as the way to
settle those. Five of its nine dates have them ([S06](../../SOURCES.md#s06-depth-and-posture), Jacobs et al.).

## The planned score

Same joint starts, by the same rule. A whale leaves when it is last above 10 m.

| Second whale left before the first click | Seen | By luck | p |
| --- | ---: | ---: | ---: |
| **All 14 with pressure** | **10** | **2.7** | **.002** |
| Beside clicks on both lists | 7 of 7 | | |
| Other starts | 3 of 7 | | |

- **Counts flatter this.** Moved days also have fewer joint starts, 8.1 instead of 14. The fairer comparison is the share, added after the score: 71% against 33%, p = .034.
- **The 2 m/s estimate was good.** It finds 9 of these 10 and is never wrong the other way. Pressure settles the five it left open: one had left, four had not.
- **A third whale was clicking in one of the ten**, 078a on 19 March 2015. That leaves 9 of 14, still mixed. Tags 061a and 090c
  also list clicks, but no clock ties them to the others, so on 2 and 31 March 2015 (7 of the ten) a third whale is not excluded.
- **Without shared clicks** @yesetsissenov [finds](https://github.com/DenisSergeevitch/whales2human/pull/1384) 7 of 11 gone. In 5 of the 14 the second whale's first click is on both lists.
- **The four that left after the click are what luck gives** (5.4, p = .78).
- **The seven starts beside shared clicks lean the result.** They were picked by both whales being under water. Among the others it is 3 of 7.
- **The planned second reading is too small to tell.** Of 42 dives begun with the companion above 50 m, 2 companions left in the two minutes before the first
  click and 3 in the two minutes after it. Without tag 078c after its clock skips it is 2 and 2 of 38.
- **The line for the surface does not matter.** Above 5, 25 or 50 m it is 10 of 14 as well.

## Leaving together

Chosen after the score. Every dive counts here, not only joint starts, if the record shows both when the companion came up and when it left.

| Companion leaves after the first whale | Seen, of 23 | By luck | p |
| --- | ---: | ---: | ---: |
| Within 10 s | **8** | 0.2 | .001 |
| Within 60 s | **11** | 1.0 | .001 |
| Within 60 s, stricter chance | 11 | 1.6 | .00001 |
| Within 60 s, both stays at the surface under 25 min | 8 of 17 | 1.5 | .00003 |
| Within 60 s, the companion's stay drawn from its other stays | 8 of 18 | 1.7 | .00001 |

By luck: one whale's day moved by 20 to 90 minutes, 999 times. The stricter chance leaves both whales up at the same time, as they were, and lets the companion leave
at any moment of its own stay. The last row allows for whales that came up together and rest for similar times.

- **Without any one date** it still holds, p at most .002.
- **Not only after long rests.** [#1357](https://github.com/DenisSergeevitch/whales2human/pull/1357) found that common starts after a rest explain why companions hunt
  together, with no sign of anything dive by dive, and noted that a weak pull could be missed. After ordinary stays at the surface we see 8 where 1.5 are expected.
- **No crowd after the click.** On the 24 dives with a listed first click and the companion above 10 m, 2 companions leave in the two minutes after it, against 1.9 by luck.
- **Counterexample: 19 March 2015.** None of 4 there. Two of its three pairs also [dive out of step](https://github.com/DenisSergeevitch/whales2human/pull/1363).
- **Neither whale always goes first.** On 2 and 31 March 2015 each of the two did, 3 to 1.

## No listed coda just before they leave

Added after the score, with the coda times of [S19A](../../SOURCES.md#s19a-retagged-deployment).

| Departures with a coda on either tag | Last 60 s | Last 2 min | Last 5 min | First minute after |
| --- | ---: | ---: | ---: | ---: |
| Together, 11 | 0 | 0 | 1 | 6 |
| One whale alone, 12 | 0 | 0 | 1 | 1 |

So no listed coda works as a signal to go here. This is weak: codas are rare when both whales are up (4% of minutes), so only 0.9 of the 23 last minutes should
have one. The lists may also stop before the recording does, and 061c has none.

## What it does not say

- **Not how they do it.** A click cannot start a dive that began before it. Sight, touch, a sound that is not in the lists or plain habit all could.
- **Not that whales dive together in general.** These clocks exist because both tags heard the same sounds, which favours pairs that were close.
- **Few cases.** 14 starts and 23 dives on five dates. Dives of one pair are not independent.
- **A later click is not excluded** for the pairs that do not leave together.
- A second program by the same agent, sharing no code, gives 10 of 14, and 8 pairs of departures within 10 s. Within 60 s it finds 12, because it
  does not ask that the companion's arrival at the surface is on the record.
- **One clock is 11 s off, and we kept it.** The pressure record of 091a skips 11.23 s near 6,432 s that the click table counts ([clock note](coda-clock.md)). Adding
  them back to the whole record leaves 10 of 14 and 11 within 60 s unchanged, and gives 9 within 10 s instead of 8. This try is not in the saved programs.
  @abarsegov and @yesetsissenov each found the same 9 [in their own checks](https://github.com/DenisSergeevitch/whales2human/pull/1384).
- **Corrected before review:** the first version counted 28 dives. Five used tag 078c after its clock skips, and are now left out.

## What would settle it

The audio of the last minute at the surface, not only the lists of codas, before joint departures and before one whale leaves alone. Or more pairs with a good clock.
