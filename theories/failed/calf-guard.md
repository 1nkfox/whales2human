# T-2511 · When its companion dives, does a sperm whale stay up if a calf is beside them?

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2511](https://github.com/DenisSergeevitch/whales2human/pull/2511) · 24 December 2026 · [Plan, public before the score](../../experiments/calf-guard/plan.md) · [Replay](#replay)

**We see no sign of it. Our planned test said yes, and we withdraw that yes: it came from how we read the photo codes.** The planned rule found that adults left together 18 points less often when a calf was beside them (−29 to −7). But it counted only photographs marked `F` as dives. Next to a calf, many dives of adults are filed under other codes. With those counted, pairs of adults left within a minute of each other in **65% of 235 cases with a calf and 69% of 353 without**. The difference is −5 points (−13 to +3).

**The corrected reading was chosen after the score.** It is a strong hint and no confirmed result.

## Why ask

Sperm whales hunt far below the surface, where young calves cannot follow. The usual account is babysitting: adults of a family dive in turns, so that one is always up with the calf. It goes back to [Whitehead 1996](https://doi.org/10.1007/s002650050238). Off the Galápagos, groups with calves spread their dives more evenly over the hour. If that holds for two whales side by side, one whale's dive depends on what the other has just done. That is what this project looks for, here without any sound.

## What we compared

Researchers off Dominica photographed named whales for eleven years. A sperm whale lifts its tail when it leaves for depth, so such a photograph is the time of a dive. We took two or three adults side by side at the surface, waited for the first to dive, and asked if all the others were gone within 60 seconds. Then we compared moments with and without a calf beside them, at equal number of adults, year and family.

| All adults gone within 60 s | Calf beside them | No calf | Difference (95% range) |
| --- | ---: | ---: | ---: |
| **Planned rule, code `F` only: verdict YES, withdrawn** | | | **−18 (−29 to −7)**, p .001 |
| Two adults | 29 of 57 (51%) | 239 of 347 (69%) | |
| Three adults | 2 of 20 (10%) | 25 of 59 (42%) | |
| **All codes of a deep dive, after the score** | | | **−5 (−13 to +3)**, p .21 |
| Two adults | 153 of 235 (65%) | 244 of 353 (69%) | |
| Three adults | 17 of 60 (28%) | 27 of 64 (42%) | |
| The same first diver, calf here against calf elsewhere that day | 295 cases | 106 cases | 0 (−11 to +11) |

## What went wrong with the planned rule

The table explains the code `F` (flukes) and leaves the others unexplained. Next to calves the photographers also used `NNF` and `ESCF`, 2,357 and 474 rows of adults. We noticed this only when we tried to break our yes. It hit one side only: the planned rule saw 77 moments with a calf, and there are 295.

**How we know that these codes are dives.** A whale that has left for depth cannot be photographed again a few minutes later. This check does not use calves or companions.

| Code | Photographed again 2 to 20 minutes later |
| --- | ---: |
| `F` | 1.7% of 2,334 |
| `NNF` | 1.1% of 815 |
| `ESCF` | 3.5% of 173 |
| `SF` (not counted as a dive) | 34.9% of 166 |
| `LD`, `RD`, back fins | 52% and 51% |

`FF`, `ESF`, `SLOWF`, `NN1F`, `NN2F` and `FFF` are counted too. They are few. With `F`, `NNF` and `ESCF` alone the difference is −9 (−18 to −1), so the size still depends somewhat on the rarer codes. With `SF` added it is −3 (−11 to +5).

## How sure is the corrected answer

- **On made-up dives** with these cases the rule finds "one group in four holds back" in 97% of tries and "one in seven" in 66%. So a habit in a quarter of the moments would have shown. **A rare one, up to about one in five, is still possible.**
- **Missed photographs cannot explain the missing effect.** Photographers [went for the fin of the calf first](https://doi.org/10.1093/beheco/arp068). If they missed second dives because of it, that would look like staying and not like leaving.
- It holds without each family in turn (−6 to −3), before 2012 (−7) and after (0), and without the calves that dived too (−7, −15 to +2).
- A second program, written separately by the same agent, gives the same counts and differences for both rules.

## What does not fit

**In larger clusters with a calf a second adult follows less often** (−23 points, −36 to −10, all codes). Babysitting does not predict this, as others would still be there. Such clusters may be resting or playing, or the camera may miss more. We did not plan this reading and do not explain it.

**One planned check was no good.** We meant to leave out clusters where nursing or the calf was photographed. But `NNF` is itself the dive of the second adult, so that check throws out the very cases in which both left. Its −15 proves nothing.

## What this does not say

- **It does not refute babysitting.** Whitehead looked at whole groups over an hour. A family may spread its dives between clusters some hundred metres apart. We looked at whales within about 40 m.
- An adult alone beside a calf dived 664 times on 230 days, and in 94 of them the calf was photographed diving too. So a calf often loses its nearest adult. We do not know who else was near.
- Calves of all ages are one class here. The mother is not marked, and older calves need less company.
- If observers wrote down only the adults that dived, a whale that stayed would be missing from the count, and we would not see it.

## For others who use these photographs

Whoever counts dives from this table should count `NNF` and `ESCF` too. [T-2023](../current/dive-order.md) read codes that begin with F, so its joint dives leave out most of those next to a calf. We did not check whether that changes its result.

## Next test

Whitehead's own measure, the longest gap between dives in an hour, for these named families with all codes, planned first. Better still are tags on two adults and the calf at once.

## Sources

Photographs: **Christine M. Konrad, Timothy R. Frasier, Hal Whitehead, Shane Gero** and the Dominica Sperm Whale Project, [Kin selection and allocare in sperm whales](https://doi.org/10.5061/dryad.34j84c0), [Zenodo copy](https://zenodo.org/records/4937636), CC0. Families: **Christine M. Konrad, Shane Gero, Timothy Frasier, Hal Whitehead**, [Kinship influences sperm whale social organization](https://doi.org/10.5061/dryad.63464hf), [Zenodo copy](https://zenodo.org/records/4932377), CC0. Checksums are in the plan.

## Replay

    python3 -I experiments/calf-guard/calf_guard.py PHOTOS.xlsx GENETICS.xlsx --design --score
    python3 -I experiments/calf-guard/calf_guard.py PHOTOS.xlsx GENETICS.xlsx --simulate
    python3 -I experiments/calf-guard/codes.py PHOTOS.xlsx GENETICS.xlsx --simulate

Output: [planned rule](../../experiments/calf-guard/output.txt), [all codes, after the score](../../experiments/calf-guard/codes-output.txt).
