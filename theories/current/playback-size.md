# T-2663 · How large must a test with played codas be?

**It depends on what whales do when they hear one.** A coda is a short group of clicks that sperm whales use as a call. Suppose a team plays single codas and single noises of equal loudness to tagged whales at the surface, and whales answer one coda in three and no noise.

| If the answer is | Days with a tagged whale, for an 80% chance to see it | Planned words |
| --- | ---: | --- |
| a call of its own within 30 s | **10** | within three seasons |
| a turn of the body by 60° | **12** | within three seasons |
| a dive within 2 min | **18** | out of reach |

These numbers are for the best of four ways to choose the moment, one tagged whale and at most 8 plays a day. One good season here had 7 such days, three seasons had 14. The planned verdict is therefore **"depends on the answer"**.

**Two things make it harder than the table looks** (numbers for at most 6 plays a day, the limit we recommend).
- If whales also answer noises, half as often as codas, calls need about **50 days**, turns 80 and dives 150. A test this small can find a clear preference for codas, not a mild one.
- Old reports on sperm whales hint at an answer to about one coda in five, not one in three. That needs 18 days for calls, 30 for turns and 40 for dives.

**This is a design calculation. It shows nothing about whales: not that they answer, and not that they do not.** Nothing was played and nobody was contacted. [This project does not authorize](../../AGENTS.md) playing sounds to animals.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2663](https://github.com/DenisSergeevitch/whales2human/pull/2663) · 24 December 2026 · [plan, public before the tables](../../experiments/playback-size/plan.md) · [output](../../experiments/playback-size/output.txt) · [later checks](../../experiments/playback-size/after.txt) · [second program](../../experiments/playback-size/check.txt) · follows [T-1331](../../experiments/listener-days/README.md), [T-116](terminal-ornament.md), [T-475](../../discoveries/published.md#the-coda-playbacks) and [#2652](https://github.com/DenisSergeevitch/whales2human/pull/2652)

## How we worked it out

We took 22 tag records from Dominica, 14 days from 2014 to 2016, with depth, direction of the body and codas. Into these real days we dropped made-up plays at moments a person on a boat could choose. Made-up answers of known size were written into the record of the whale. Then we asked how often a simple test finds them, and how often it says yes when it should not.

**What is new.** T-1331 counted days for *natural* codas, which come in bouts and cannot be drawn by lot (11 to 18 days). Nobody here had worked out a test in which the moment and the sound are chosen.

**What the whales do anyway** just after such a moment, by the plan we recommend: 0.3% begin a coda within 30 s, 6% turn by more than 45°, 8% leave the surface within 2 min. This is why a call is the cheapest answer to see and a dive the dearest. A whale that dives is also gone for the next plays.

## The design we would choose

| | |
| --- | --- |
| **Sounds** | One coda or one noise of equal loudness. Lots decide the order, one of each in every two plays |
| **When** | A tagged whale has been up for 2 minutes and no coda was heard for 3 minutes. At least 10 minutes between plays, **at most 6 a day** |
| **Measure, named beforehand** | Does the tagged whale begin a coda of its own within 30 s? |
| **What counts as one case** | One family on one day, however many plays and whales. Score: share of codas answered minus share of noises answered |
| **Size** | **14 days, 14 whales, about 73 plays**, half of them codas |
| **False yes** | 0 to 3 in 100 at 14 days, whether nobody answers, the boat is answered, or any sound is |
| **What a no would rule out** | Whales that call back to **one coda in three** or more, and to no noise. Such whales would be found 96 times in 100. One coda in five would be missed in 35 of 100 |

**The smallest honest version** is 9 days and about 47 plays. It has an 80% chance if every second coda is answered. Its no would rule out only calls to about six codas in ten. **Fewer than 6 families can show nothing about families in general**, however strongly they answer: with 5 cases all on one side, chance alone still gives p = .06. The one systematic playback of codas so far had [four groups](../../discoveries/published.md#the-coda-playbacks).

**Fewer plays a day hardly cost more plays in all, only more days.**

| At most so many plays a day | Days: call | turn | dive | Plays in all, call |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 25 | 40 | 100 | 46 |
| 4 | 14 | 18 | 30 | 50 |
| **6** | 12 | 14 | 21 | 62 |
| 8 | 10 | 12 | 18 | 63 |
| 16 | 10 | 10 | 18 | 85 |

## Which ways of doing it say yes when they should not

In every row codas are no more than any other sound. Yes in 100 studies of 14 days, plan "soon", for calls / turns / dives:

| Comparison | Nobody answers | The boat is answered, 1 in 3 | Any sound is answered, 1 in 3 |
| --- | ---: | ---: | ---: |
| **Coda against noise, by lot** | 0 / 6 / 1 | 4 / 5 / 4 | 3 / 4 / 4 |
| Coda against the whole procedure without a sound, by lot | 0 / 4 / 1 | 3 / 5 / 4 | **95 / 76 / 62** |
| After the coda against before it | 0 / **45 / 47** | **100 / 100 / 100** | **100 / 100 / 100** |
| Coda against quiet moments picked later, without the boat | 0 / 6 / 2 | **98 / 84 / 81** | **98 / 81 / 80** |
| Four codas first, then four noises | 2 / **11** / 2 | 3 / 6 / 6 | 3 / 7 / 4 |

- **Before and after is the worst.** For turns and dives it is wrong in almost half of the studies even when nobody answers anything. A whale that is up now can only leave later, and its turns before and after such a moment are not alike.
- **Silence as the only control** shows that whales hear a sound. It does not show that a coda is special.
- **No lottery** fails when whales tire of the sounds: 14 of 100 instead of 2 for calls.
- **Counting each whale at each play as a case** when they answer together: 8 to 10 of 100 instead of 2 to 5.
- **Trying four measures and reporting the best:** 7 of 100. Three measures at once, each held to a stricter limit, need 14 (call), 18 (turn) and 30 (dive) days.

## What else changes the size

Calls, plan "soon", up to 8 plays. The base is 12 days at one in three and 9 at one in two.

| Change | One in three | One in two |
| --- | ---: | ---: |
| Each sound heard makes the next answer 30% rarer | 18 | 12 |
| Three kinds of play: coda, noise, nothing | 18 | 10 |
| Whales call by themselves after 10% more plays than the tables list | 18 | 10 |
| The same, 20% more | 21 | 12 |
| The boat needs 5 minutes to reach a whale, not 2 | 12 | 8 |
| Half an hour between plays | 12 | 9 |
| Answers come four times slower | 14 | 9 |

- **A second tagged whale saves little:** on the 7 days that have one, 8 days instead of 10 for calls, 12 instead of 14 for turns. Whales of a family are seldom up together (two or more at 29% of plays), and what one play does to two whales is one case.
- **Playing only while whales talk** is hardly possible to plan from these records: 11 of 14 days gave fewer than two such plays. The tables list few codas at the surface ([T-1653](../../experiments/listing-share/README.md)), so real chances may be better. For the same reason we cannot say how to test whether a coda makes others *stop* calling.
- **A smaller turn, 30°,** needs 40 days instead of 14.

## Days or families?

The table counts days, each with another family. That is hard to get. In 20 years of [field notes](../../SOURCES.md#s120-dominica-pulse-intervals) from Dominica a year met 2 to 15 families, 8 in the middle year. The 14 tag days here come from five.

- **Coming back works if families are alike:** 8 families on 2 days each, or 7 on 3 days, instead of 12 families once (calls, one in three).
- **It misleads if they differ.** Let half of the families answer only codas and half only noises. Then 15 days with 5 families say yes in 16 of 100 studies about families in general, if each day counts as a case. Average the days of a family first.
- **A smaller question is cheaper:** do *these* whales answer? The lottery alone settles that, with each pair of plays as a case. It finds one in three in 89 of 100 studies with 10 days (71 with families as cases) and stays honest. It says nothing about other families.

## Did the predictions hold?

| Prediction in the plan | Result |
| --- | --- |
| P1. The lottery against noise says yes in at most 7.5% of studies in every planned case | Held, 5.5% at most |
| P2. The other three comparisons are wrong in more than half | Held, 55 to 100%. Against silent plays only when any sound is answered: there a yes that comes from the boat alone stays rare |
| P3. A second whale saves less than a quarter of the days | Held, 0 to 20%, but on coarse steps |
| P4. Five families counted by days mislead | Held, 16% |

## We tried to break it

Chosen after the tables.

- **A second program,** written from the plan without the first one's code: 11, 12 and 18 days for call, turn and dive with 8 plays, 11, 16 and 22 with 6. The first gave 10, 12, 18 and 12, 14, 21.
- **Luck:** five other sets of random runs give 12 days for calls every time. **For turns with 6 plays they give 18 four times and 14 once, so read "14" as 14 to 18.** Dives: 18 to 25.
- **One day or one family left out:** calls 10 to 12, turns 14 to 18, dives 18 to 25.
- **Playing only in the first minutes after a whale comes up,** when it seldom leaves, does not rescue the dive: 21 days, because there are fewer plays.

## Limits

- **All sizes of answers are guesses.** Dolphins called back to a copy of their own name whistle in [8 of 12](https://doi.org/10.1073/pnas.1304459110) plays, within some 4 s, and to other whistles in 2 of 22. Killer whales called after [8 of 8](https://doi.org/10.1111/j.1748-7692.2010.00433.x) plays of their own pod. For sperm whales and codas there are only old reports without a control sound: [18 and 26%](../../discoveries/published.md#the-coda-playbacks). We found no playback of codas to tagged sperm whales.
- **Real whales had no boat with a speaker beside them all day.** They may leave, or call less.
- **Above 14 days the same 14 days come again.** Those numbers are extrapolations.
- **The calls whales make by themselves are undercounted at the surface.** The rows with 10 and 20% more show what that can cost.
- **We leave open** which coda to play, whose, how loud, and whether a loudspeaker passes for a whale. A no could mean any of these.
- **Whales at depth** may hear a play too. They are not scored.

## Before anybody plays a sound to a wild whale

These are questions for a team, its ethics committee and the authorities, not advice.

- **Is it allowed?** Off Dominica research in the Sperm Whale Reserve needs a permit under section 23 of the Fisheries Act. The [Sperm Whale Reserve Act 2025](https://dominica.gov.dm/laws/2025/sperm_whale_reserve_act_9_of_2025.pdf) (section 29) also asks for the view of the Chief Whale Officer and an inspection by a ranger, and allows two research vessels at a time. We read excerpts, not the whole law. Tagging, and the home country of the team, need approvals of their own.
- **Is it worth the disturbance?** The [guidelines of the Society for Marine Mammalogy](https://marinemammalscience.org/about-us/ethics/marine-mammal-treatment-guidelines/) ask for the smallest number of animals that can answer the question, a pilot study where much is unknown, care for mothers and young, and a rule set beforehand for reducing or ending exposure. A test too small to answer disturbs whales for nothing. By our numbers a test with fewer than 6 families cannot speak for families in general.
- **Who stops it, and at what sign?** A whale that leaves, falls silent, or bunches around a calf.
- **Could the recorded evidence settle it first?** [T-116](terminal-ornament.md) asks for a signal with a clear expected answer before any play, and finds none so far.

## Next

Nothing for the open recordings. Whoever plans such a test can put their own plan, plays a day and expected answers into [plays.py](../../experiments/playback-size/plays.py). What would sharpen it most is a day of tagged whales with a silent speaker boat nearby: how often do they call, turn and leave?

## Replay

```sh
python3 -I experiments/playback-size/plays.py score S19A.csv S06_FOLDER   # 20 s
python3 -I experiments/playback-size/after.py S19A.csv S06_FOLDER         # 20 s
python3 -I experiments/playback-size/check.py S19A.csv S06_FOLDER         # 2 min
```

Sources: [S06](../../SOURCES.md#s06-depth-and-posture) (Jacobs et al., CC BY 4.0), [S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag et al., link only), [S120](../../SOURCES.md#s120-dominica-pulse-intervals) (Mevorach et al., link only).
