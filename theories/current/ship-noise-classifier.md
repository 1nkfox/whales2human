# T-2495 · Can a coda tell that a ship is near?

**A little, and not shown to be because of the ship.** A 2026 study reports that a computer can tell from a coda alone whether a ship is near, right in about 88% of cases, where guessing gives 50%. On the released table we reach 72%, and at most 78% with any recipe we tried.

- **More than half of that is not about ships.** We moved the ship marks to other parts of each recording, where they mean nothing. They are still learned: 63% right against 71.5% for the true marks.
- **The rest is real, by the rule we fixed before the score.** Codas marked as noise do differ from others, more than moved marks can explain (p = .003), also in stretches the computer never saw (p = .011).
- **But it may be the dive.** Codas marked as noise were made deeper and at higher speed. When marks are moved only between bouts of like depth and speed, they reach 68.7%, and the true marks no longer stand out (p = .15). This last check was chosen after the score.

A *coda* is a short pattern of clicks that sperm whales make in company. This page does not show that ships leave whales undisturbed.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2495](https://github.com/DenisSergeevitch/whales2human/pull/2495) · 24 December 2026 · check of a published number on its own data · [plan, public before the score](../../experiments/ship-noise-classifier/plan.md) · [output](../../experiments/ship-noise-classifier/output.txt) · [later checks](../../experiments/ship-noise-classifier/posthoc.txt)

## The claim

[Diamant, Gruber, Gero and Beguš 2026](https://doi.org/10.1016/j.ecoinf.2026.103881) marked 1,398 codas from 21 tag records off Dominica as made with ship noise (476) or without (922). A classifier learned the click count, the duration and the first four gaps, and was tested on codas picked at random. They write that ship noise "can be inferred with high accuracy from vocalizations alone", and that random picking "ensures unbiased results". They also say that the study is observational and that other factors may go with the noise.

**Why random picking is a problem.** The mark covers five minutes on each side of a coda, so neighbours share it in 97% of cases. Neighbouring codas are also alike. A test coda therefore has near-copies with the same mark in the training part. The 1,398 codas hold only 67 unbroken runs of one mark.

## Result

Share right, mean of noise codas and quiet codas. *Moved marks* gives the middle of 999 draws and the range of 95% of them.

| | True marks | Moved marks | p |
| --- | ---: | ---: | ---: |
| **Test codas picked at random, as published** | **71.5%** | 63.0% (58.6 to 69.3) | .003 |
| **Whole stretches kept out of training** | **60.2%** | 51.8% (46.5 to 58.0) | .011 |

The planned rule asked for p ≤ .05 in both, so the verdict is **YES, the score shows more than the stretch**. Of the 21.5 points above guessing, moved marks reach 13.

Planned further rows, same two scores:

| Row | Random: true / moved, p | Stretches out: true / moved, p | By the rule |
| --- | --- | --- | --- |
| Usual support vector machine, 99 draws | 70.7 / 61.1, .02 | 61.1 / 51.9, .02 | yes |
| Ten features, as in the public program | 75.3 / 70.7, .031 | 55.2 / 52.7, .22 | undecided |
| Pulse intervals only | 58.0 / 57.6, .43 | 48.9 / 52.1, .91 | no |
| **Marks from sound or ship positions, the paper's best case** | 68.9 / **69.3**, .57 | 59.4 / 58.6, .42 | **no** |
| Codas of the form 1+1+3 only (813) | 65.4 / 61.1, .13 | 55.5 / 51.6, .09 | no |
| ATWOOD alone (407) | 67.8 / 60.1, .10 | 60.2 / 47.9, .10 | undecided |
| FORK alone (310) | 58.0 / 58.2, .53 | 48.4 / 47.8, .42 | no |

**Mirror in time.** If each bout takes the mark of the bout before it, the scores are 62.2% and 51.5%. With the mark of the bout after it, 62.2% and 51.7%. Both are no better than moved marks. Only a coda's own mark stands out.

**The published 88% was not reached.** With the published recipe we get 68.0% (six features) and 64.2% (ten). Our plan counted 83 to 93 as reproduced. The best of 18 other recipes, tried later, gives 78%. The public program tests one random tenth of the codas once. With our best recipes the luckiest of 30 such tenths gave 87%. We cannot say what made the difference: the figure's data files and settings are not released, and we did not run the authors' program.

## Ship or dive?

[T-345](ship-noise-vowel-audit.md) had found that noise codas were made deeper. All of this section was chosen after the score.

| | Quiet | Noise |
| --- | ---: | ---: |
| Depth of the whale, median | 16 m | 83 m |
| Vertical speed, median | 0.2 m/s | 1.1 m/s |
| Codas shorter than 0.6 s, in bouts above 25 m | 4% | 5% |
| the same, in bouts below 25 m | 38% | 56% |

- Depth and speed alone tell the mark about as well as the coda does: 68.3% and 59.0%.
- Marks moved between bouts of like depth: 65.3%, p = .031, and .064 with stretches out. Undecided.
- Marks moved between bouts of like depth **and** speed: 68.7%, p = .15 and .21. The true marks no longer stand out.
- Deep bouts alone still pass (p = .041 and .014). Shallow bouts do not (.14 and .09).

**How far this goes.** On invented codas the last of these tests finds a reaction in 30% of noise codas in 92% of trials, and in 15% of them in 23%. So a strong reaction shared by all whales is unlikely and a small one is open. In the other direction, invented whales whose form follows the dive and never the ship pass our planned rule in 3 to 12% of trials, fewer than the plan had expected. The dive is a possible explanation, not a proven one. A whale may also dive because of a ship. Then holding depth fixed hides a true effect.

## How even is it?

With stretches kept out, true marks do better than 50% in 8 of the 14 records that have both marks. In 078a and 085a no noise coda at all is recognised (0 of 32). Leaving out any one record keeps the verdict, except 119b, which makes it undecided. With one record per date, so that two tags on one day do not count twice, the scores are 67.9% (p = .06) and 53.6% (p = .30).

## The paper's other results

Noise minus quiet inside each record, against the same moved marks. Planned, two-sided.

| | Difference | 95% of moved marks | p |
| --- | ---: | --- | ---: |
| Duration | −0.14 s | −0.18 to +0.17 | .12 |
| Share of "a" codas | +0.15 | −0.22 to +0.20 | .19 |
| The same, 1+1+3 only | +0.14 | −0.30 to +0.30 | .48 |
| Share with more than one mismatched click | +0.04 | −0.05 to +0.05 | .09 |

All four point the way the paper says, and none is outside what moved marks give. The published p values, .029 to .0004, come from models that allow for the whale but not for the stretch of recording. We did not measure how large a difference this check could find.

## What to keep

- **What the data support:** in these recordings codas marked with ship noise tend to be shorter, and the mark can be guessed from a coda a little better than from the stretch alone.
- **What they do not show:** that the whales change their codas because of ships, or that a coda reveals a ship with high accuracy.
- **For any classifier on whale calls:** keep whole stretches out, and score marks that mean nothing. In our invented data, whales with strong habits that never react are classified at 76%.
- **What would settle it:** ships passing whales at the same depth and speed, with a measured noise level, on days not used here.

## Limits

- 13 dates, one island, 2014 to 2016. No new whales. The same recordings as T-345, T-477 and T-591.
- The noise marks are the authors'. Water rushing past a fast tag is also loud. We did not hear the sound.
- The false alarm rate of the planned rule was 1 to 2.5% on invented whales without any dive link.
- The rise of the score with loudness, Figure 6c, cannot be checked. The levels are not released.
- The program feeds four pulse intervals that the paper does not list. A pulse interval follows body size. Alone they carry nothing beyond the stretch, so they do not explain the published number.

## Replay

Python 3 with numpy, scipy, scikit-learn and openpyxl. Inputs and checksums are in the plan. The depth files are listed in [s06.sha256](../../experiments/ship-noise-classifier/s06.sha256).

```sh
cd experiments/ship-noise-classifier
python3 -I noise_codas.py structure Results.xlsx
python3 -I noise_codas.py simulate Results.xlsx --worlds 400
python3 -I noise_codas.py score Results.xlsx codasp_w_urn.csv
python3 -I check.py Results.xlsx 99
python3 -I posthoc.py depth Results.xlsx S06_FOLDER 999
python3 -I posthoc.py robust Results.xlsx 499
python3 -I posthoc.py records Results.xlsx
python3 -I posthoc.py recipes Results.xlsx
python3 -I posthoc.py power Results.xlsx S06_FOLDER 100
```

A second program by the same agent, with its own reader, bouts and moved marks, gives 69.8% against 60.2% (p = .02) and 61.1% against 51.7% (p = .03) ([output](../../experiments/ship-noise-classifier/check.txt)). It uses the usual support vector machine and other random parts. No person has checked this.

Data: Diamant, Gruber, Gero and Beguš, [S82R](../../SOURCES.md#s82r-recording-identifiers), no licence stated, link only. Depth: Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen, [S06](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0. Field work: the Dominica Sperm Whale Project.
