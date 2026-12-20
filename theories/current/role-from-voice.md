# T-27 · Can a whale's own codas reveal its life stage?

**Status: inconclusive.** We tested one simple number, the coda variety of a single whale. It did not separate young whales from adults cleanly enough to pass our pre-registered test. It also did not fail outright. Our rule gives no life-stage label to any unnamed voice. Draft PR [#27](https://github.com/DenisSergeevitch/whales2human/pull/27) · owner [@vsem-azamat](https://github.com/vsem-azamat) · [frozen plan](../../experiments/role-from-voice-plan.md) (commit `6bc0b7d`).

## Why ask

A sperm whale **coda** is a short, patterned burst of clicks. Researchers sort codas into named **types**. For example, `1+1+3` means two spaced clicks followed by three quick ones, and `5R1` means five evenly spaced clicks. A **social unit** is a stable family group of females and their young. A **calf** depends on its mother. A **juvenile** is older but not yet adult.

Gero, Whitehead and Rendell (2016, [doi:10.1098/rsos.150372](https://doi.org/10.1098/rsos.150372)) studied three Dominica units recorded from 2005 to 2010. Young whales used more coda types than adults, a mean of 8.6 against 4.9. They described this as a kind of "babbling". If that difference were strong and dependable, it could label voices whose identity is unknown. The [listener track #26](https://github.com/DenisSergeevitch/whales2human/pull/26) could then ask whether a coda's effect depends on the age of the whale that hears it.

The raw count of types depends on how many codas a whale contributed and on how many days it was recorded. Young whales came from only three units. A whole unit can have a richer or poorer repertoire than another. Our test was designed to separate those effects from age.

## What we did

The data are the coda table `DominicaCodas.csv` from [S01](../../SOURCES.md#s01-dominica-dialogues) by Sharma et al. (2024), with the Dominica Sperm Whale Project. Each row is one coda, with a date, a type, a social unit and a whale number (`IDN`) where the original team identified the caller. Age classes come from Gero's 2012 PhD thesis (Dalhousie, handle [10222/15852](https://dal.scholaris.ca/handle/10222/15852), pp. 23–28 and 79–86) and Konrad's 2017 MSc thesis (handle [10222/73515](https://dal.scholaris.ca/handle/10222/73515), Table 3.1). Both were fixed before scoring.

- **The unit is one whale in one era, never one coda.** Codas from the same whale are correlated, so each whale counts once.
- **The score is R20.** It is the expected number of different types among 20 of the whale's codas drawn at random. Codas typed `-NOISE` are removed. A whale with fewer than 20 remaining codas abstains. Rarefaction removes the advantage of simply having more codas.
- **Older era, 2005–2010.** We used the same whales as Gero et al., so this part is a reproduction on the same recordings and cannot confirm their result. To pass, three results had to hold together: an AUC of at least 0.80, a p value of 0.05 or less when age labels are shuffled within units, and a balanced accuracy of at least 0.75 when each whole unit is held out. The AUC is the chance that a random young whale scores above a random adult.
- **Day guard.** The same score is computed per recording day, so that recording many days cannot create variety.
- **Later era, 2014–2016.** The cutoff fitted on older whales was frozen. It was then applied to tag wearers recorded by a different method. At least 80% of adults had to stay "adult".

## What we found

`python3 -I experiments/role_from_voice.py --codas "$D/S01/DominicaCodas.csv"` checks the file's SHA-256 and prints everything below.

| Older era, 5 young vs 9 adult whales in units F, J, U | Observed | Pass needs | Fail if |
| --- | ---: | ---: | ---: |
| AUC of R20 | **0.711** | ≥ 0.80 | < 0.65 |
| Shuffle of age labels within units, exact | **62/360 = 0.172** | ≤ 0.05 | > 0.20 |
| Whole unit held out, balanced accuracy | **0.789** (4/5 young, 7/9 adults) | ≥ 0.75 | < 0.60 |
| Day guard, mean R10 per day | AUC **0.778**, passes | ≥ 0.70 | |
| Later era, adults staying adult under frozen cutoff 4.34 | **8/10**, passes at the boundary | ≥ 0.80 of ≥ 6 | < 0.70 |

**Verdict: inconclusive.** The older-era result missed the AUC and shuffle thresholds without reaching the failure line. The planned rule says any such combination is inconclusive. Young whales score higher on average (mean R20 4.58 against 3.40). However, a random reassignment of ages inside each unit produces an AUC this large about one time in six. The pooled exact Mann–Whitney p, which ignores units, is 240/2002 = 0.12.

Every whale with its score is listed in the script output. The decisive misses are these:

- **Oedipus**, unit J, nursing in 2007, has the second-lowest score of all 14 whales, 1.58. In 2008, 44 of his 44 non-noise codas were `1+1+3`. Rather than babbling, he used his clan's most common type almost exclusively.
- **Pinchy and Sophocles**, both adult females, score above the cutoff with 5.09 and 5.63.
- In the later era, the adults **Fruit Salad** (5.46, one day) and **6052** (4.41, one day) score as young. **Tweak**, the only young tag wearer, about seven years old, is at the boundary with 20 codas and scores 4.00. He would be called adult. One whale cannot measure sensitivity.

## Challenges to the result

These checks were part of the plan. They are reported only and do not alter the verdict.

- **One unit drives it.** With unit J removed, the AUC is 0.917. With unit U removed, it falls to 0.571, and with unit F removed, to 0.667. Removing one whale gives a range from 0.639 without Spoon to 0.861 without Oedipus. The apparent age difference depends on which family is included.
- **The youngest records show the least variety.** In the planned strict-age version, Scar is limited to 2005, aged 8–10, and Oedipus to his nursing years 2007–2008. Their R20 values become 1.56 and 1.00, and the AUC drops to **0.533**. Scar's high overall score comes from 2008–2010, when he was older.
- **4R1.** Gero et al. reported that all calves used `4R1`. In this table, 3 of 5 young whales and 2 of 9 adults have at least one `4R1` coda. Scar and Oedipus have none. The 2016 paper defined calves differently and used coda classification from that time. This comparison does not show their observation to be wrong.
- **Days on which young whales and adults were both identified.** There were 18 such unit-days. On 13 of them both had at least 10 codas. The young whale used more types than the adults' mean on 8 of those 13.
- **Possible change between eras.** Four of the five adults recorded in both eras changed by more than 1 in R20. For example, Pinchy's score went from 5.09 to 3.26. In 2014–2016 the `IDN` identifies only the tagged whale. Same-day tags can assign the same coda to both wearers. The listener track found this on the `sw119a`/`sw119b` pair, which includes 6052. We did not remove these duplicate assignments because the plan did not call for it.

**Follow-up, exploratory, added after we saw the verdict** (`--followup`). We compared each young whale's year against the adults of its own unit in that same year. This holds unit and year fixed. Of 11 young whale-years, 6 were above the adult mean, 4 below and 1 tied. The below and tied years are all four of Oedipus's years and Scar's earliest year, 2005. Thumb, a calf in 2005, was above, mostly through long `6i` to `9i` codas. Spoon, Canopener and the older Scar were also above. So the difference does not track age in a simple way. It differs between individuals and families. This was examined after viewing the data. It is an idea for a new test and should not be treated as a finding.

## What this does and does not mean

- This does not show that young whales use the same repertoire as adults. Fourteen whales from three families cannot settle that question either way.
- It does show that a single variety score is **not reliable enough to label unknown voices**. Without labels, family differences and individual exceptions such as Oedipus exceed the age effect. No role table was written for the S01 dialogue voices.
- Coda attribution in the older years was carried out using inter-pulse matching and photo identification. If nearby whales' codas were sometimes credited to a small whale, its variety would be inflated. This cannot be tested with these files.
- Age and sex are partly confounded. Four of the five young whales are male. Canopener, a juvenile female, has a score of 4.87 and was correctly classified when her unit was held out.

## A test that could decide it

Use **new whales**. The candidates are calves and juveniles in units other than F, J and U, or the same families recorded after 2016 with identified callers. Freeze the age-within-unit comparison before scoring. Compare each young whale with adults of its own unit recorded in the same year, and follow individuals across years instead of pooling a young-versus-adult split. Our follow-up suggests that a pooled score will mainly reflect family membership and individual habits, such as Oedipus's near-exclusive `1+1+3`. A collection that has codas attributed by tag for several young whales would also test whether the attribution method creates the variety.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
