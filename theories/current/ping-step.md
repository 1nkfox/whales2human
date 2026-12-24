# T-2652 · Do sperm whales begin to click in step with the pings of a sonar?

**Undecided. We saw no clear sign of it, but could not exclude a link as strong as the one found with codas.** People played sonar to 11 tagged sperm whales, one ping every 20 seconds. The whales began to click in the seconds around a ping's arrival 162 times, where chance gives 150 (p = .26; p is the chance of a gap this large with no link at all). That would mean that pings set off 5% of the starts, with a range from none to 14%. On the same clock run over the 40 minutes *before* the sonar, when no ping sounded, the excess was as large (8%).

**Why it matters.** A tagged whale off Dominica often begins a coda (a short pattern of clicks used as a call) in the second after another whale begins one ([T-737](wearer-join.md)). About 11% of its starts are tied to the other's in this way. One simple reason would be that any sudden sound makes a whale start. Here a machine made the sound, so no shared mood can fake a link. **A pull much stronger than the one seen with codas is excluded (more than about one start in seven). One of the same size is not.**

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2652](https://github.com/DenisSergeevitch/whales2human/pull/2652) · 24 December 2026 · exploratory, on recordings used here before for other questions · [plan and program](../../experiments/ping-step/plan.md), public as `eaab4f71b` before the score · [output](../../experiments/ping-step/score.txt)

## The test

In 2016 and 2017 the 3S team put tags on male sperm whales off Norway and sailed towards them with a naval sonar for 40 minutes at a time ([S299R](../../SOURCES.md#s299r-regular-search-trains), [Isojunno et al. 2021](https://doi.org/10.1111/mms.12890)). The released table says when each run of hunting clicks began, to a tenth of a second. It also shows that ping number n left the ship at 20 × n seconds.

We took every start of clicking after at least 5 seconds of silence. We asked how many fell from 1 s before to 5 s after a ping reached the whale. By chance it is 30%. Chance was made by turning each whale's clock, which keeps its own rhythm.

The whales did notice the sonar. In the same trials the field team scored at least one change of behavior in 18 of 34 sonar sessions and 5 of 12 silent approaches. A stop in hunting was scored only with sonar ([Curé et al. 2021](https://doi.org/10.3390/jmse9040444)).

## Result

| | Whales | Starts | In the window | By chance | Share set off by pings (95% range) | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **All sonar, planned** | 11 | 500 | **162** | 150.0 | **+5% (−4 to +14)** | .26 |
| Pings of 1 s alone | 11 | 326 | 108 | 97.8 | +6% (−5 to +18) | .27 |
| Continuous sonar, a new sweep every 20 s | 10 | 174 | 54 | 52.2 | +2% (−14 to +18) | .80 |
| Ship comes on without sonar, same clock | 11 | 165 | 40 | 49.5 | −12% (−27 to +4) | .11 |
| **40 minutes before each session, same clock** | 11 | 473 | 160 | 141.9 | +8% (−2 to +17) | .06 |
| Before any session, same clock | 11 | 1,277 | 388 | 383.1 | +1% (−8 to +10) | .82 |

**By the rule set before the score this is undecided.** For "not as with codas" the one-sided 95% limit had to be below 11%. It is 12.2%, and 14.3% after subtracting the time before any session. T-737's page also gives a second way of making chance, by which its share is 13%. Against that number the first limit would pass and the second would not. We keep the number we wrote down.

**Loudness does not help.** An answer should be clearest when the sonar is loudest. The excess sits in the first 20 minutes, while the sound grows (+9%), and is gone at full strength (+1%). The louder pings give −3%, the less loud ones +14%. None of these differs clearly from zero.

**No single whale decides.** Without any one of them the share is +2% to +6%. The largest part of the excess comes from sw16_126a (38 of 100 starts, 30 by chance).

**Falling silent** is not tied to pings either: 120 of 425 silences began in the window, 127.5 by chance, a share of −4% (−13 to +6). This row was planned, but had no say.

## Attempts to break it, chosen after the score

[Program](../../experiments/ping-step/after.py), [output](../../experiments/ping-step/after.txt).

- **A second count,** written from the text of the plan without the first program, gives the same 162 of 500.
- **Could wrong tag clocks hide a step?** We let every session have its own unknown delay. The starts bunch no more than in sonar-free pieces of the same whales (p = .22), and 20 s is an ordinary period (rank 16 of 37 between 12 and 30 s). This looser test would find a share of 20% in 89% of made-up sets, but one of 11% in only 28%.
- **Is the way of the sound wrong?** With no travel time, always 5 s, or twice ours, 151 to 160 starts fall in the window, 150 by chance.
- **Is it hidden in one kind of silence?** After silences of 10 to 20 s 85 of 223 starts are in the window, 66.9 by chance. After shorter ones 45 of 168, 50.4 by chance. This is the most striking of four groups we looked at after the score, so it is at most a hint.

## What it does and does not tell

- **A strong pull of any sound on a whale's clicking is unlikely.** At most about 70 of the 500 starts (14%) can belong to pings. About 3,750 pings were sent, and the whales had no marked clicks for 41% of the time. So at most about one in twenty of the pings that met a silent whale started it.
- **It does not explain the joint starts of codas.** These are hunting clicks of males that feed mostly alone. Codas come from families at the surface.
- **Whales may stop heeding a ping that comes every 20 seconds.** The first pings are too few to test.
- **A slow reaction is invisible here.** The published reactions to this sonar build up over minutes. A test that looks only a few seconds after a sound, like most tests here, would miss them.
- **The share rests on a guess:** that 80% of real answers fall in the window. The error of the tag clocks and the true distance of the ship are not published. With clocks off by 2 s the planned test finds a link of 11% in only half of made-up sets.
- Silences were marked by people who listened to the tag. If a loud ping hid some clicks, a silence could look longer than it was. We asked for 5 s to avoid this.

## What would settle it

The same table of click runs for the 2019 trials. Their [open files](../../SOURCES.md#s160w-norway-2019-paired-tags) hold 27 more sonar sessions on 15 whales, but only minute by minute. At 16 starts a session that would be roughly 430 more starts, almost twice as many as here. Better still: single codas and single noises of the same loudness, played by the clock to families at the surface. We found no open recording of that kind.

**"Undecided" would turn into "no"** if new sessions bring the limit below 11%. It would turn into "yes" if the excess holds on new whales and is absent before the first ping.

## Replay

The commands are at the end of the [plan](../../experiments/ping-step/plan.md#replay). For the later checks:

```sh
python3 -I experiments/ping-step/after.py Supplement_data.csv
```
