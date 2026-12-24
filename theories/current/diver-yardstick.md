# T-2750 · How much does a companion's move tell in another deep diver? A yardstick for sperm whales

**By our planned rule the measure does see companions in goose-beaked whales, but only just.** For sperm whales, knowing that a companion has just come up or gone down took 0.5% off the error of a forecast ([T-2544](../failed/companion-gain.md)). In goose-beaked whales tagged together the same measure gives **+25.7%** (p .019, limit .025). With other random draws p runs from .015 to .036, and a second program gives .037. The range over whole groups is −23 to +47%. So this alone proves little, and the rule's verdict on the two species is *difference open*.

**A simpler count, planned but without a vote, is much clearer.** How many of a whale's moves come within two minutes of the same move of a companion, beyond chance?

| | Groups | Moves | **Made together, beyond chance** | Range, whole groups drawn again |
| --- | ---: | ---: | ---: | ---: |
| **Goose-beaked whales tagged together** | 6 | 265 | **56%** | +17 to +95% |
| Goose-beaked whales tagged on other days (strangers) | 8 pairs | 417 | −1% | −3 to 0% |
| **Sperm whales** | 11 | 2,418 | **3%** | −2 to +9% |

Every start and end of a deep dive counts as a move, once for each companion on record.

**So a gain of a few percent is small, not "as good as it gets".** Four of the six goose-beaked groups dived almost as one. None of the eleven sperm whale groups came near that.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2750](https://github.com/DenisSergeevitch/whales2human/pull/2750) · [plan, public before the score](../../experiments/diver-yardstick/plan.md) (`3252ba472`) · [output](../../experiments/diver-yardstick/output.txt) · [checks after the score](../../experiments/diver-yardstick/after.txt)

## Why we asked

This project has many measures of how one sperm whale's move follows from another's, and many small answers. Without a scale nobody can say if "a few percent" means loose companions or a blunt measure. T-2544 had tried its measure on five goose-beaked males and got +59%, but those males had been [published](https://doi.org/10.1111/mms.12799) as diving in step. We took groups that nobody had chosen for that.

Goose-beaked whales (*Ziphius cavirostris*, also Cuvier's beaked whale) hunt for about an hour a kilometre or more down, then make shallow dives for an hour or two.

## The test

- **Six groups, 13 whales**, tagged on the same day off California (2011 to 2015) and in the Bahamas. One of the groups is confirmed by the team as whales seen together. For the others we only know the day. First 48 hours after the last tag went on.
- **Forecast measure of T-2544, unchanged.** A companion has just moved, this whale has not yet. Will it follow within ten minutes? How much does knowing the companion's move improve a forecast from the whale's own habits, compared with companions moved by 30 to 120 minutes?
- **Strangers:** eight pairs tagged at least two days apart, on record in the same waters at the same hours. A shared clock of day, food or navy sonar would show in them too.
- **False alarms** of the whole rule on made-up whales without a link: 0.5 to 2.5%. It finds groups that all stay in step every time, and in 56% of trials if half of them do.

## Result of the planned rule: SEEN, DIFFERENCE OPEN

| | Cases | Squared error taken off | p |
| --- | ---: | ---: | ---: |
| **Goose-beaked whales, 6 new groups** | 90 | **+25.7%** (−23.2 to +46.9) | **.019** |
| Strangers | 204 | +1.0% (−2.6 to +2.3) | .26 |
| Sperm whales | 1,183 | +0.5% (−1.1 to +5.4) | .11 |
| Goose-beaked less sperm whales | | +25.2 (−24.3 to +45.4) | |

## Group by group

*The table is after the score.* It shows why the range is so wide: there are two kinds of groups.

| Goose-beaked group | Joint moves | Beyond chance | Error taken off the forecast |
| --- | ---: | ---: | ---: |
| January 2015, whales 36 and 37 | 58 of 58 | +100% | +16% |
| January 2014, 24 and 25 | 48 of 50 | +96% | +51% |
| Bahamas pair | 8 of 9 | +89% | +76% (2 cases) |
| January 2012, 19 and 20 | 27 of 36 | +75% | +35% |
| March 2013, 22 and 23 | 6 of 36 | +16% | −144% |
| January 2011, 14, 15 and 16 | 2 of 76 | 0% | −22% |

- **Sperm whales:** the best group reaches +43% (12 of 26 moves, 31 March 2015), then +19 and +14%. The other eight lie between −8 and +9%.
- **Together does not last for all.** Whales 22 and 23, the pair known to be from one group, were in step for 6 of 27 moves on the first day and none of 9 on the second. Whales 36 and 37 still made 166 of 174 moves together in their second week.
- **The minus signs** come from the forecast itself. It learns one number for "a companion moved" from all other dates. Groups in step teach it to expect a follower, and that is wrong for whales that have parted.

## What this says about the earlier measure

**The forecast measure is a poor tool for whales that move together.** If two whales go within the same minute, nothing is left to forecast, and the measure drops the move. The groups most in step left it 12, 13 and 2 cases. It saw them, but on the edge.

So a small number from that measure should not stand alone. For the sperm whales here the simple count says the same as the forecast: little is shared, 3%. That supports the small answer of T-2544 for these groups. It does not make every earlier "no" of the project right, since most used other measures.

## Trying to break it

All after the score, unless marked.

- **A shared clock?** No sign. Strangers in the same waters share −1% (planned) and never more than 2% in any pair.
- **Sonar off California?** Not a test. The planned row without sonar holds the same 90 cases, because no sonar is on record for these whales in the 48 hours used. For part of that time the table only says that none was reported, not that there was none.
- **One record filed twice?** No. Joint dives of 36 and 37 differ by about 32 s in start, 24 s in length and 64 m in depth. In the pair 19 and 20 the length is often equal, because older tags store it in steps of 64 s.
- **One group makes it?** The forecast gain stays between +12 and +40% without any one group, but p rises to .21 without 2011 and .13 without 2014. The verdict SEEN is fragile.
- **Other widths.** Within 1, 5 and 10 minutes goose-beaked whales share 51, 59 and 62%, sperm whales 2, 5 and 5%. A clock error of a minute or two in the sperm whale tags cannot explain the gap.
- **Sperm whales further apart?** Partly. Our sperm whales counted as companions within 10 km. In the Gulf of California the share grows as they come closer: 3% within 10 km, 8% within 2, 12% within 1, 18% within half a kilometre. That is still far from 75 to 100%. In their first 48 hours: 5%.
- **Who leads?** Turned round in time the gain is the same, +24.7% (planned). So the whales are in step. The test does not show that one follows the other.
- **A second count** from the plan's rules, sharing no code: 90 cases, +25.0%, p .037. Joint moves on seconds, not minutes: 52% beyond chance ([program](../../experiments/diver-yardstick/check_joint.py)). The same model wrote both. No person has checked them.

## Other species: too few to say

| Planned, no vote | Joint, beyond chance | Error taken off |
| --- | ---: | ---: |
| Four published goose-beaked groups (Cioffi) | 66% | +42% (−0.1 to +59) |
| Short-finned pilot whales, one trio, Bahamas | 4.5%, p .17 | +16%, p .025 |
| Blainville's beaked whales, one pair, tagged 6 hours apart | none of 13 | no number, 8 cases |

## Limits

- **Six groups, and the clear result was not the one that decided.** The count of joint moves was in the plan as a row without a vote. Its comparison between species, 52 points (+13 to +91), was worked out after the score.
- "Together" means different things: tagged on one day for the beaked whales, within 10 km or tagged on one day for the sperm whales.
- Beaked whales come from lists of dives sent by satellite, most sperm whales from depth each second. With dive times only, the sperm whale forecast gives the same (+0.7%).
- The number of cases for each group was known before the score and hints at the outcome. The plan says so.
- No sound. Nothing here shows that any whale listens to another.

## What next

Use the count of joint moves beside any forecast, with strangers as chance and whole groups as the unit. **Next test:** sperm whales tagged in one close group, with distances: does the share keep rising below half a kilometre? For pilot whales and Blainville's beaked whales: more groups with two dive tags. The [tags of 2018 off Hatteras](https://github.com/williamcioffi/zc_series) hold more goose-beaked groups, at one depth every five minutes.

## Sources

- **Erin A. Falcone, Gregory S. Schorr, Stephanie L. Watwood, Stacy L. DeRuiter, Alexandre N. Zerbini, Russel D. Andrews, Ronald P. Morrissey and David J. Moretti** (2017), [Diving behaviour of Cuvier's beaked whales exposed to two types of military sonar](https://doi.org/10.1098/rsos.170629), [data](https://doi.org/10.5061/dryad.125g5), CC0, read from the [Zenodo copy](https://zenodo.org/records/4952811). They tagged the whales and marked the deep dives and the sonar times.
- **Trevor W. Joyce and colleagues** (2018), [Bahamas dive records](https://doi.org/10.5061/dryad.14v89), CC0 ([S2544J](../../SOURCES.md#s2544j-bahamas-dive-records)).
- **William R. Cioffi and colleagues** (2021), [zc_sync](https://github.com/williamcioffi/zc_sync), link only ([S2544C](../../SOURCES.md#s2544c-beaked-whales-diving-in-step)).
- **Erin A. Falcone and Gregory S. Schorr** (2013), [report on the surveys of 2012 and 2013](https://cascadiaresearch.org/files/NPS-OC-14-002CR.pdf): whales 22 and 23 were tagged in one group.
- Sperm whales: the sources of [T-2544](../failed/companion-gain.md#sources).
