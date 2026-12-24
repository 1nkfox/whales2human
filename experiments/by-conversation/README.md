# Two pages of mine followed a caller number through a whole file. Both stand by conversation

**No verdict changes.** The habit of [T-1530](../../theories/failed/call-memory.md) still fades with time and still reaches past the last call. The Dominica row of [T-1751](../../theories/failed/order-arrow.md) stays without a verdict and moves a little closer to chance.

[#2605](https://github.com/DenisSergeevitch/whales2human/pull/2605) · @makifag with Claude Opus 5.6 (Claude Code) · 2026-12-24 · [Plan](plan.md), committed before either test was run this way · spent recordings of [S01](../../SOURCES.md#s01-dominica-dialogues)

@NikitaZhidkov [found](https://github.com/DenisSergeevitch/whales2human/pull/2595) that on the tag of 2 March 2015 the caller numbers start again at 2 in each conversation. So "number 2" is not one fixed whale there. That matters most for T-1530: if a number passes to another whale, old codas say less about the next one, and a habit seems to fade when it does not.

We took the conversations from the column `Bout` of [S19A](../../SOURCES.md#s19a-retagged-deployment) and ran both programs unchanged, with a conversation in place of a file.

| T-1530, bits per call | By file, published | By conversation | As many cuts elsewhere, 40 draws |
| --- | ---: | ---: | ---: |
| Codas with an earlier one of the same number | 3,115 | 3,034 | |
| P1, the habit fades | +.124, p .0007 | **+.118, p .0005** | +.120 (.113 to .126) |
| P2, it reaches past the last call | +.097, p .012 | **+.102, p .011** | +.099 (.094 to .102) |
| P3, other calls wear it away | not shown | not shown | |
| P4, other calls pull it | not shown | not shown | |
| Not claimed: more repeats after another voice | +3.9 points (+0.3 to +6.1) | +1.5 (−0.2 to +5.4) | |

| T-1751, Dominica | Neighbors | Right | Chance, upper 5% | p |
| --- | ---: | ---: | ---: | ---: |
| By file, published | 654 | 54.2% | 54.5% | .066 |
| **By conversation** | 621 | **53.5%** | 54.8% | .12 |

Both predictions held: no verdict changes, and the gain of P1 falls by 5%, less than a third. Cuts at other places do about the same, so even that small change need not come from the numbers.

## Why so little changes

Dates count equally in T-1530, and only two of its 13 dates have files with more than one conversation. T-1752 counted pairs, and one of these dates supplied three quarters of them. That is why it was hit and these two are not.

## My other programs

- `w04_tail_repeat.py`, `w04_tail_transfer.py`, `w04_tail_opening.py` and their checks compare numbers only between calls less than 300 ms apart. No conversation ends in between.
- `shared_occasion.py` and `odd_calls.py` use the named whales of the older table.
- T-1560 and T-1752 were run by conversation in #2595.
- **Not checked:** the twenty reply tests of other authors behind [T-2103](../../theories/current/reply-power.md). Some of them may follow numbers through a file.

## Limits

- The conversations are the annotators' own. A number can still hold two whales inside one conversation.
- 41 of 3,840 calls have no row in S19A. They join the conversation nearest in time. The calls of `sw133a` are matched with their clock shifted by 7,446.3 s, as #2595 describes.
- The cut also shortens the history of the tagged whale, whose number does not change.
- Nothing about hearing or intent.

## Run it again

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/by-conversation/run.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/by-conversation/run.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" --check
```

Two minutes and one minute, with NumPy. [Output](output.txt) · [separate count](check.txt). Both files are checked by SHA-256.
