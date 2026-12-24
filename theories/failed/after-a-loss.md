# T-2740 · When a killer whale is lost, do the survivors keep more company with other families?

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2740](https://github.com/DenisSergeevitch/whales2human/pull/2740) · 24 December 2026 · [Plan, public before the score](../../experiments/after-a-loss/plan.md) · [Replay](#replay)

**No large rise.** We followed 13 killer whale families off the Crozet Islands through 24 losses of one to four members. In the two years after a loss, the same surviving whales met about as many other families as in the two years before. We first take away what families without a loss did in the same years. The change is **−0.10 other families (90% range −0.54 to +0.34)**, where 2.5 is usual.

**A small rise stays open**, up to about a seventh. So this does not show that survivors do nothing. It shows that "they turn to more families" is not a large, general answer to a loss here.

There is no sound in this table, and these are not sperm whales. Nothing about calls follows.

## Why ask

If a companion matters, losing it should change what the others do next. That tells more than being seen together.

[Busson and colleagues 2019](https://doi.org/10.1073/pnas.1817174116) wrote that Crozet killer whales "responded to the loss of relatives in their social groups by associating with a greater number of other social groups". They compared whole periods: before, during and after years in which illegal fishers killed many whales. Everything else that changed between the periods changed with them. We looked at each loss on its own.

## What we compared

Observers on fishing ships and on the shore photographed these whales from 2003 to 2022 ([Delaire and colleagues](https://doi.org/10.6084/m9.figshare.29149493.v1)). The families are those of the [2021 catalogue](https://doi.org/10.6084/m9.figshare.13677145). A loss is a whale never seen again although its family was, on so many days that a living whale would hardly have been missed.

For each encounter with a survivor we counted the other families in the photographs.

| Family | Losses in the test | Change beyond families without a loss |
| --- | ---: | ---: |
| CR002 | 2, then 1 | +0.20 |
| CR012 | 1, then 4 | +0.65 |
| CR013/CR111 | 1 | +0.08 |
| CR016 | 2, then 1 | +0.51 |
| CR018 | 2, then 1, then 1 | −0.15 |
| CR022 | 1, then 1 | −0.25 |
| CR024 | 4 | −2.15 |
| CR027/CR139 | 1, then 3 | +0.32 |
| CR121 | 1, then 1 | −0.09 |
| CR138 | 2, then 1, then 1 | −0.01 |
| CR180 | 1 | +0.39 |
| CR195 | 1 | −0.31 |
| CR204 | 1, then 1 | +0.54 |
| **Mean, one family one vote** | 36 | −0.02 |
| **After the planned correction** | | **−0.10 (−0.54 to +0.34)** |
| Same measure two years earlier, when nobody of the episode was lost | | −0.02 (−0.26 to +0.23) |

**Verdict by the plan: NO LARGE RISE.** The range reaches below 0 and stays under +0.63, a quarter of the usual number. [All 31 episodes](../../experiments/after-a-loss/score.txt), with the seven left out for too few days.

The correction takes off 0.08 and widens the range. We set it before the score, because invented whales without any link gave +0.08 on these days. **The verdict does not need it:** the plain range ends at +0.33.

## Could the test have seen a rise?

A large one, yes. A small one, no. From [invented worlds](../../experiments/after-a-loss/synthetic.txt), run before the score:

| True rise | Test says MORE | Test says NO LARGE RISE |
| --- | ---: | ---: |
| none | 2% | 84% |
| about 0.3 families | 33% | 38% |
| about 0.5, a fifth | 72% | 11% |
| about 0.7 | 95% | 1% |

## Planned checks

Plain ranges, without the correction, unless marked. None of them changes the verdict.

| Check | Change (90% range) | Families |
| --- | ---: | ---: |
| Each family left out in turn (corrected) | −0.16 to +0.08, highest upper end +0.44 | 12 |
| Any other family, yes or no | −0.01 (−0.09 to +0.06) | 13 |
| Number of whales of other families | +0.12 (−0.88 to +1.12) | 13 |
| Only at ships | +0.09 (−0.30 to +0.48) | 13 |
| Only from the shore | too few families | |
| One year on each side | −0.24 (−0.86 to +0.37) | 9 |
| Any member, not the same survivors | +0.08 (−0.23 to +0.38) | 14 |
| Episodes with one loss | +0.17 (−0.06 to +0.39) | 12 |
| Episodes with two losses or more | −0.08 (−0.79 to +0.62) | 7 |
| Share of the survivors photographed in the same encounter | +0.01 (−0.02 to +0.05) | 13 |

The last row says that the survivors stayed as close to each other as before.

## Trying to break it

Chosen **after the score** ([program](../../experiments/after-a-loss/after.py), [output](../../experiments/after-a-loss/after.txt)).

- **Is one family hiding a rise?** CR024 fell by 2.15. It was dying out: four losses, one survivor in the test. Without it the change is +0.08 (−0.29 to +0.44). Still no large rise.
- **Do most families rise a little?** 7 of 13 families and 16 of 24 episodes went up, medians +0.08 and +0.12. This is why we leave a small rise open.
- **Do heavy losses matter more?** Half the family or more lost: −0.23 (−1.27 to +0.80), five families. Undecided.
- **One steady partner in place of many?** The share of days with the most frequent other family did not move: +0.02 (−0.07 to +0.12).
- **Other comparison families:** with all families, whether or not they had a loss, −0.12 (−0.48 to +0.25).
- **Without any comparison families** the survivors met +0.31 more families (−0.21 to +0.84), and families without a loss +0.15 (−0.05 to +0.34). Neither is clear. A plain before and after would have mixed the two.
- **A second program**, [recount.py](../../experiments/after-a-loss/recount.py), shares no code with the first and gives the same 13 numbers. The same agent wrote both.

## What this does not touch

- **Whales left with nobody may still join another family.** The catalogue reports two, CR116 and CR154, whose families died out. We left them out beforehand, because they helped to suggest the claim.
- **The years of mass killing before 2003.** Those losses were heavier. Our test does not repeat that study and does not show it wrong.

## Limits

- **Being at the same fishing line is not friendship.** Food draws families to ships, and most of these days are from ships. A change of heart that shows only away from ships would be missed.
- One place, 13 families. Families share years and comparison families.
- The mirror two years earlier would have caught a rise that was already under way only about half the time. It did not matter here, as there was no rise.
- One lost whale is about a third of a family in this measure. Whether a lost whale is replaced one for one cannot be told.
- Family lists were drawn up by the authors from 2005 to 2020, so partly after the losses. A survivor that moved for good would be listed with its new family. The catalogue names three movers, and we rely on that.
- We did not ask whether survivors leave or die sooner. A loss counts here only if the family is seen later, so the answer would be biased.

## Next step

Shore days, or drone films, of families with a dated loss. For sperm whales: the Dominica archive after 2016, held by the Dominica Sperm Whale Project. By the rough count of [T-2632](newborn-company.md) the open part has only three families with an adult loss and enough days after it. For killer whales of the northeast Pacific, the yearly census and the sightings are held by the Center for Whale Research and Fisheries and Oceans Canada.

## Replay

Standard library only, and `pdftotext`. [Checksums](../../experiments/after-a-loss/inputs.sha256). Files: [photographs](https://doi.org/10.6084/m9.figshare.29149493.v1), [catalogue](https://doi.org/10.6084/m9.figshare.13677145). Neither states a licence, so we link only.

```sh
cd experiments/after-a-loss
pdftotext -layout CATALOGUE.pdf report.txt
python3 -I loss.py PHOTOS.xlsx report.txt score      # -0.10 (-0.54 to +0.34), NO LARGE RISE
python3 -I recount.py PHOTOS.xlsx report.txt         # second program, main row
python3 -I after.py PHOTOS.xlsx report.txt           # checks after the score
```
