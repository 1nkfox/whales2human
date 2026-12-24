# T-2628 · "Longer is faster" in Risso's dolphins: calls or hunting?

**Most of the clicks behind this result are not calls, as far as the labels tell. Both of our planned tests ended undecided.** A 2025 study says that whales, like people, build longer sequences from shorter parts. Among toothed whales it found this most strongly in Risso's dolphins, in fast click series that it lists as burst pulses, which are calls. The study that made the recordings had sorted these series into calls and **buzzes, made while catching prey**. The later study did not use that sorting.

- **At most 19% of the gaps between clicks can come from the listed calls**, even if every listed call were in the table and were as fast as possible. We counted this after the score. It needs no matching of clocks.
- **One dolphin has 261 listed buzzes and no listed call.** It shows the pattern as strongly as the whole table: −0.50 against −0.42.
- **Buzzes that all run down one course give the pattern by themselves.** A buzz speeds up as it goes on, so a longer one has more of the fast part. Made-up dolphins of this kind passed the published recipe in 200 of 200 samples.

So these data do not show that Risso's dolphins shorten their **calls**. They do not show the opposite either.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2628](https://github.com/DenisSergeevitch/whales2human/pull/2628) · 24 December 2026 · [plan, public before the score](../../experiments/dolphin-buzz-law/plan.md) · [output](../../experiments/dolphin-buzz-law/output.txt)

## The finding we tested

In human speech longer words tend to have shorter sounds. This is Menzerath's law. [Youngblood (2025)](https://doi.org/10.1126/sciadv.ads6014) looked for it in 16 whale species, found it in 11 and released data and program, which made this check possible. The number is a slope: 0 means that length does not matter, and below 0 that longer sequences have shorter gaps.

For Risso's dolphins the study took a table of clicks by [Arranz et al. (2016)](https://doi.org/10.1242/jeb.144295), cut it wherever two clicks are 16 ms or more apart, and counted each piece as a burst pulse. Our program gives the published value to the last digit: **−0.420** (−0.448 to −0.392), from 117,641 gaps in 1,433 pieces.

**One dolphin is in there twice.** Tag 14 repeats tag 13 for 55,414 rows, a slip in the 2016 table [noticed here before](late-click.md). Without the copy the slope is −0.437, so this does not matter for the result. All numbers below leave the copy out, which gives 11 dolphins.

## Planned test 1: which sounds are in the pieces? Undecided

The click table has no clock. We laid the listed sounds over it by their times and durations, without telling the program which were buzzes.

| Share of the gaps | In listed buzzes | In listed calls | In neither |
| --- | ---: | ---: | ---: |
| **Planned matching** | **48%** | **2%** | 50% |
| The same with wrong times | 14% | | |
| Looser matching, after the score | 84% | 1% | 15% |
| The same with wrong times | 42% | 1% | 56% |

We had asked for 70% in buzzes, so the verdict is undecided. The planned matching wants the duration to agree within 0.2 s. We think it fails where clicks are missing from the table, but have not shown that. The looser matching finds many more, and is also fooled more often.

**The ceiling, after the score.** The 145 listed calls of these dolphins last 77 s together, and the pieces 313 s. We gave each dolphin's calls its fastest pieces. That makes 17,364 of 90,470 gaps, **19%**. With the average of 45 clicks from the 2016 study it would be 7%. This assumes that the 2016 list of sounds is complete.

## Planned test 2: is a longer piece faster at the same place? Undecided

If a dolphin saved time on long pieces, their **first ten** gaps should be shorter too. If all pieces follow one course, the first ten are the same and only the later part differs. Seven dolphins have enough pieces, 320 in all.

| Dolphin (tag) | Pieces | Slope, whole piece | Slope, first ten gaps |
| --- | ---: | ---: | ---: |
| 2 | 50 | −.23 | −.04 |
| 7 | 15 | −.51 | −.26 |
| 10 | 96 | −.20 | +.02 |
| 11 | 35 | −.26 | −.05 |
| 12 | 22 | −.16 | +.16 |
| 13 | 85 | −.37 | −.11 |
| 15 | 17 | −.42 | −.12 |
| **Mean (95%)** | | **−.31** (−.42 to −.19) | **−.06** (−.18 to +.07) |

Longer pieces are faster in all seven dolphins. At the same place this is not shown. The rule asked for a lower end above −.15 to say that one course is enough, and it is −.18. So a small part may be there from the start.

**After the score:** the two slopes differ by .25 (.21 to .29), and by a similar amount in five other versions. In made-up dolphins the difference is 0 when the whole piece is faster and .32 when all follow one course. So **most of the pattern comes from the later part of the piece.** This does not rule out a small extra link, since a course with such a link gives .31. One average course taken from the real pieces, with lengths dealt out at random, gives a slope of −.33, about three quarters of the −.44. The rest is not explained.

## Could the tests have worked?

Measured before the score, 200 made-up samples of seven dolphins:

| Made-up dolphins | Published recipe says "law" | Test 2 says "faster from the start" |
| --- | ---: | ---: |
| No link, one course | **100%** | 0.5% |
| Link that gives the published size, no course | 100% | 97.5% |
| The same link on top of a course | 100% | 86% |
| Half that link on top of a course | 100% | 40% |

Test 1 found the truth in all 120 made-up samples. The real table was harder than those.

## What stays of the study

- **The other 15 species are untouched.** Sperm whales are in it with codas, a different sound. We did not test the labels of any other species.
- Without Risso's dolphins the count would be 10 of 16 species, and 4 of 9 toothed whales.
- Risso's dolphins give 19% of all the parts and gaps in the study. They also show the strongest speeding up along a sequence among the toothed whales (−0.196). Its general result, that whales shorten later parts, may lean on them. We did not refit it, because part of the data is closed.
- The author himself warns that the law may have a bodily origin and that a language-like form does not mean a language-like function. Our result agrees with that.

We have not asked the authors of either study.

## What follows for sperm whales

Sperm whales also make buzzes while hunting. Fast clicks taken from a tag must first be sorted into codas and buzzes. And "longer is faster" cannot serve as a mark of talking, since a hunting dolphin with no listed call shows it. **It does not follow** that the pattern in codas is false. That was tested apart, by clan and by island: [longer codas](longer-faster.md) and [the Caribbean](longer-faster-caribbean.md).

## Limits

- The labels are those of the 2016 study, from sound and body movement. Nobody saw the prey. We have not heard the sound.
- The first planned rule was written after we had seen parts of two dolphins line up. The plan says so.
- Seven dolphins are few for a weak effect.
- Pieces that match no listed sound have no label at all.

**What would settle it:** the clicks of the 156 burst pulses with their times, from the authors of the 2016 study. Then the law can be tested in the calls alone.

## Checks

A second program by the same agent, with another reader and a standard library for the model, gives the same two published slopes and the same 14 slopes of the table ([program](../../experiments/dolphin-buzz-law/check.py), [output](../../experiments/dolphin-buzz-law/check.txt)). It did not repeat the matching of sounds. Later checks: [program](../../experiments/dolphin-buzz-law/after.py), [output](../../experiments/dolphin-buzz-law/after.txt).

Replay: `python3 -I experiments/dolphin-buzz-law/score.py score FILE.xlsx`, then `after.py` and `check.py`. The file is `Grampus_griseus_pulsed_sound_discrimination.xlsx`.

Data: Patricia Arranz, Stacy L. DeRuiter, Alison K. Stimpert, Silvana Neves, Ari S. Friedlaender, Jeremy A. Goldbogen, Fleur Visser, John Calambokidis, Brandon L. Southall and Peter L. Tyack, [Zenodo copy](https://zenodo.org/records/4992260), CC0, [S1767C](../../SOURCES.md#s1767c-click-times-outside-s429c). Release of the 2025 study: Mason Youngblood, [v2.0.0](https://doi.org/10.5281/zenodo.14164900), CC BY 4.0. Its program was read and not run. No rows are published here.
