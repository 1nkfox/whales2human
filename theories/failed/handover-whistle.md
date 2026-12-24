# T-2653 · Some forms of a dolphin's name whistle hand over the turn

**We found no sign of it.** A 2024 preprint on five bottlenose dolphins says that certain forms of a name whistle are used for turn-taking, like the word "over" on the radio. We compared forms of the *same name in the same recording*. After the forms that should hand over, another name came within 6 s no more often than after the others: **+0.2 points (−3.2 to +3.7)** on 72 days.

**The forms are not meaningless, though.** They differ in how often the *same* name is whistled again: +5.8 points (+1.1 to +10.4), a look chosen after the score. This moves the paper's number, because where one's own name is not repeated, the next whistle is more often another name. It looks the same backwards in time. So a form seems to belong to rows of repeats or to single whistles, and we see no signal to somebody else.

This does not show that the dolphins ignore each other. A handover of about 5 points could still be hidden.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2653](https://github.com/DenisSergeevitch/whales2human/pull/2653) · 24 December 2026 · [plan, public before the score](../../experiments/handover-whistle/plan.md) · [output](../../experiments/handover-whistle/output.txt) · [checks after the score](../../experiments/handover-whistle/after.txt) · [program](../../experiments/handover-whistle/handover.py)

## The claim

Bottlenose dolphins have signature whistles, a tune of their own that works like a name. [Mustun and others (2024)](https://doi.org/10.1101/2024.10.15.618471) recorded the dolphins of the Dolphin Reef in Eilat with one hydrophone. A program sorted the whistles by name and each name into several forms, small variations of the tune. For each form they counted how often the next whistle within 5.94 s carries another name. Some forms of Yosefa, Nikita and Nana lie above one half (figure 6b). The authors suggest that such forms may mark the change from one name to another.

We chose it because it is close to this project's goal: a particular sound that tells what another animal does next.

**The ordinary explanation.** If a name is rarely called, the next whistle is nearly always another name, whatever its form. The paper's chance model deals the forms anew over a whole recording. That breaks up the rows in which one name is repeated, so it cannot rule this out.

## Result

[OpenWhistle](https://huggingface.co/datasets/dolphinteam/OpenWhistle-Classification-Finetuning), the later release by the same team: 8,354 whistles, 261 recordings, 72 days, 90 forms. A form is scored on all other days and tried on the day itself. "Effect" is the difference between forms with a score above zero and the other forms of the same name in the same recording.

| Planned test | Whistles | Effect, points | p | p without the day / the name that carries most |
| --- | ---: | ---: | ---: | ---: |
| A. The next whistle has another name (the paper's measure) | 5,049 | +3.8 (−0.6 to +8.3) | .0006 | .001 / **.090** (Luna) |
| **B. Another name starts within 5.94 s after the whistle** | 7,684 | **+0.2 (−3.2 to +3.7)** | .53 | .63 / .87 |
| M. B minus the same count before the whistle | 7,684 | −0.1 (−3.5 to +3.4) | .76 | .84 / .92 |

**These intervals are not the planned ones.** The planned way, leaving out one day at a time, gives +0.7 to +6.9 for A and −1.9 to +2.3 for B. A check after the score showed that it is too narrow: with nothing to find it misses zero in 27% of made-up sets instead of 5%. The table uses the spread of the effect in 1,000 such sets, about 1.8 times as wide. The verdict is the same with either. The p-values come from the finer scores and not from the two groups of forms, so A can have a small p and an interval that touches zero.

By the frozen rule the verdict is **"not beyond the name"**. **For A this label is too blunt.** A is far from chance and misses the rule only because it leans on Luna's whistles. For B, the part about another dolphin's name, the label fits.

**The published picture.** Forms with 10 or more whistles whose next whistle has another name in more than half of the cases:

| Name | All its whistles | Forms above one half | The same with forms borrowed from other moments |
| --- | ---: | ---: | ---: |
| Neo | 0.19 | 0 of 15 | 0.0 |
| Luna | 0.16 | 1 of 14 | 0.0 |
| Yosefa | 0.65 | 8 of 8 | 7.2 |
| Nikita | 0.40 | 5 of 15 | 2.1 |
| Nana | 0.40 | 3 of 9 | 1.3 |

We rebuild the picture, not each bar, since the forms were sorted again for the release. "Borrowed" means that each name keeps its times and takes its row of forms from another moment, so a form can mean nothing. Even then the published pattern appears in 75% of 1,000 sets. The real data miss our strict version of it by one form of Luna at 0.56, where we allowed 0.55. The paper's figure also has one of hers just above one half. The real forms do differ more within a name than borrowed ones, 0.51 against 0.34 between highest and lowest, which only 0.1% of the sets reach. That is the difference seen in A.

## What the forms do tell

All chosen after the score.

| Look | Effect, points | p |
| --- | ---: | ---: |
| The same name comes again within 5.94 s | **+5.8 (+1.1 to +10.4)** | < .0001 |
| the same without Luna, who carries most | | .0003 |
| Mirror of A: the whistle *before* has another name | +4.5 (+0.2 to +8.8) | .0003 |
| A minus its mirror | +0.3 (−5.2 to +5.8) | .38 |

A sign for "over" should work forward. This works both ways alike. The clearest single case is Luna's commonest form, 1,464 whistles: her name follows it 9 points more often than her other forms, and another name follows about equally often. Pieces of one long whistle were listed as separate whistles, and that alone could make such rows.

## Would we have seen a handover?

Made-up animals with every real time and name, and forms that mean nothing until we build something in:

| Built in | The rule says "hands over" |
| --- | ---: |
| nothing | 0.0% (any yes at all: 3.9%) |
| handing over, +9 points in A | 74% |
| handing over, +14 points | 97% |
| a form that ends one's own row | up to 1.8% |
| a form used in busy moments | up to 2.8% |

Differences between forms in the paper's figure reach 20 points and more. After the score we asked how small a true effect our B could hide. With 4.5 points built in, B comes out as low as ours in 14% of sets, with 7.7 points in 1.3%. The upper limit of +3.7 is on the scale of our test, which reports less than the true size.

## Attempts to break it

- **Leaving out touching sounds matters.** B leaves out 642 whistles with another name closer than 0.25 s, since one sound cut in two would look like an answer. With them B is +2.0 points (−1.6 to +5.6), p = .003, but p = .40 without Luna, and after minus before gives p = .26. A very fast or overlapping reply would sit exactly there, and we cannot tell it from a sorting fault.
- **Other windows.** 2, 3, 10 and 15 s: effects from −1.3 to +2.2 points, p from .13 to .39.
- **Only the three dolphins the paper names.** B −8.4 points, p = .84.
- **Luna alone** has B at +3.9 points, p = .018, one of eight names tried. A lead at most.
- **No single form** passes a limit for 79 forms in B.
- **Second program.** Plain Python with its own loops, and borrowed forms as the chance level instead of flipped days. It gives the same counts and effects, with p = .001 for A, .47 for B and .73 for M ([output](../../experiments/handover-whistle/check.txt)). It was written by the same agent.

## Limits

- **A name is not a caller.** The authors know the caller of 402 whistles, and Neo made his own name in only 53.5% of his. "Another name" can be the same dolphin, and "the same name" can be two.
- One hydrophone and one group of five. Days are independent, dolphins are not.
- We did not listen to the sound or check the sorting. The table named in the preprint could not be reached, so the original 86 forms were not tested.
- Not touched: hubs, bridges, communities, whistles of dead mothers, and that forms exist at all. Whether the dolphins answer each other is open too. Their names come together far more often than if nobody heard anybody, which may be an exchange or only company.
- The authors were not asked.

## What follows for sperm whales

The trap is the same. If one type of coda is often followed by another whale, the type may be rare, or end the caller's own series, or belong to crowded minutes. A fair test compares types inside one caller and one recording, asks whether another whale *starts*, and not only who is next, and looks backwards as well. The result itself does not carry over. Sperm whale codas are mostly shared by a group and not personal names, and nothing here says whether a whale hands over its turn.

**What would settle it for dolphins:** the same whistles with a known caller, from tags or several hydrophones.

Data and credit: Faadil Mustun, Chiara Semenzin, Roberto Dessi, Pablo Robin Guerrero, Pierre Orhan, Alexis Emanuelli, Emanuele Rossi, Yair Lakretz, Gonzalo de Polavieja and German Sumbre, [OpenWhistle](https://arxiv.org/abs/2609.34839) (2026), CC BY 4.0. We used times, names and forms, and publish only counts.
