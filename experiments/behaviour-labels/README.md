# T-1632 · What the tagged whales were doing, second by second

**A table of behaviour for all 27 tag files of [S06](../../SOURCES.md#s06-depth-and-posture): 187.5 hours, 14 dates.** Dive phases, vertical rest and lying level at the surface can be used, with the limits below. Social behaviour cannot be read from it. Two faults of the recordings matter to other pages: **seven recorders ran before they were on a whale**, and **nine tags seem to have moved on the whale**, in 31.6 hours marked here.

This is data, not a finding. No coda table was opened to make it, and it says nothing about calls. The labels come from depth, gravity and compass. There was no video and no sound, so the names are candidates.

[Table](bouts.csv) · [times on the whale](deployments.csv) · [expected output](output.txt) · [blind answers](blind.csv) · [replay](../README.md#behaviour-labels)

## The files

[bouts.csv](bouts.csv) has one row for each stretch in which no label changes, 4,099 rows. Written out again it equals the labels of each of the 674,861 seconds. [Checksum](bouts.sha256).

| Column | Meaning |
| --- | --- |
| `tag`, `start_s`, `end_s` | Seconds from the start of the sensor file. `end_s` is not included. |
| `phase`, `behaviour` | Method A: rules on depth and posture. **Use these.** |
| `phase_b`, `behaviour_b` | Method B: a second opinion. Where it differs, the second is uncertain. `phase_b` uses depth alone. |
| `tag_position` | `ok` (143.6 h), `moved` (31.6 h) or `unknown` (12.3 h). See [below](#where-the-tag-moved-on-the-whale). |

A second is a sample number divided by the rate. The records of 091a and 078c [skip some seconds](../../theories/failed/next-click.md#a-clock-that-is-11-seconds-off), so they drift against other clocks.

**Corrected in review, 22 December 2026.** The first version applied the 30 s minimum of `level_at_surface` before it took out seconds in which the whale rolled or tipped over. That left 60 pieces shorter than 30 s, 727 seconds in all. They are now `unlabelled`. No other label and no blind window of this label changed, and the build stops if a stretch is shorter than its minimum.

## What each label is good for

Agreement is the overlap of the two methods (Dice), averaged over dates. Chance is the same after shifting one method by 5 to 20 minutes.

| Label | Rule | Agreement, lowest date | Chance | Good for | Not for |
| --- | --- | --- | --- | --- | --- |
| `surface` | Shallower than 5 m, or a dip under 10 m | .98, .95 | .19 | Time at the surface | Breaths |
| `shallow` | A dive of 10 to 200 m | .88, .63 | .28 | Separating short dives | |
| `descent` | Dive of 200 m or more, until the first upward pitch | .85, .72 | .06 | Splitting deep dives, in minutes | The exact second of change |
| `bottom` | Between descent and ascent | .88, .47 | .51 | Splitting deep dives, in minutes | **Feeding**, which is not shown here |
| `ascent` | From the last downward pitch | .86, .76 | .04 | Splitting deep dives, in minutes | The exact second of change |
| `drift_rest` | At least 60 s nearly vertical, slow, at most 2 strokes in 30 s, outside deep dives | .97, .93 (7 dates) | .28 | Bouts of vertical rest, their times and length | Total rest. Proof of sleep |
| `level_at_surface` | At least 30 s level on a steady heading | .88, .06 | .11 | Quiet time at the surface | Telling rest from slow travel. 115a and 133b, presumed young |
| `unlabelled` | Everything else, and all deep dives | | | **Nothing. Treat as unknown** | "Active" or "not resting" |

All phases together agree at kappa .87 (dates .78 to .93). **About 3.5 hours of `unlabelled` below the surface are as still as vertical rest**, by strokes and vertical speed, against 9.1 hours of `drift_rest`. So the absence of a rest label is not activity.

**Strokes** are not in the table. The program writes them for every second. Use them as rates over 30 s or more, below the surface. The two methods count within one stroke in 82% of 30 s windows (chance 52%). Single strokes in deep dives match within 1 s at F1 .83 (chance .23) where both sensors see them and .60 (.24) where one is nearly blind. The program also writes turning (rank correlation .45 at the bottom to .76 in ascent) and jerk (.73 for the largest burst in 10 s).

### A blind second judge

A second judge named the behaviour in pictures of depth, posture and jerk, without the labels. Answers were sealed before the key was opened.

| Windows | Judge agrees with method A | Shuffled answers |
| --- | --- | --- |
| First draw, 15 per label | **85 of 105** | 14% |
| New draw from the 11 tags that had few windows | **30 of 40** | 19% |
| In the new draw, one behaviour fills the window | 23 of 25 | |
| In the new draw, behaviour changes in the window | **7 of 15** | |

By label, both draws: vertical rest 15 of 15, level at the surface 20 of 21, bottom 22 of 23, descent or ascent 24 of 27. Vertical rest did not occur in the tags of the new draw.

**This is weak evidence.** The judge and the author are the same kind of model, and the author made the pictures. Neither had video or sound. Agreement shows that a name fits the traces, not what the whale did.

### Named at first, then dropped

- **Tumbling.** The two methods overlapped at .29. The judge agreed in 19 of 21 windows, but in 5 of the 6 newly drawn ones the whale was only tipping over to dive or arriving at the surface. 32% of its time came from the two presumed young animals.
- **Travel under water.** The methods never agreed on it.
- **Other.** The judge agreed in 0 of 19.
- **Breaths.** Barely above chance. They need sound.

The first three are still in [blind.csv](blind.csv), so that the count of 105 and 40 can be checked. In the table they are `unlabelled`.

## Never use the table as a whale's history

**Every label looks ahead.** "Descent" already knows that the whale will pass 200 m, "ascent" that it will not turn down again. A forecast that is given these columns up to the moment of a call has seen part of the answer.

We cut the records at 1,097 moments and labelled the earlier part again, alone.

| Label in the table | Differs when only the past is known |
| --- | --- |
| `ascent`, last second | **66%** (it still looks like the bottom) |
| `ascent`, two minutes earlier | 47% |
| `descent`, last second | **24%** (it still looks like a shallow dive) |
| `level_at_surface` and `drift_rest`, last second | 100% (a stretch counts only once it has lasted) |
| Behaviour, two minutes earlier | under 0.1% |
| Phase, in dives that ended at least 60 s earlier | 30 of 14.4 million comparisons |

**As history** you may use:

1. **The labels as known at that moment.** `known_at(folder, tag, t)` in [labels.py](labels.py) drops everything from second `t` on before it computes anything.
2. **The table, for dives that ended at least 60 s earlier**, and for behaviours at least two minutes old. Read whether a dive has ended from depth before `t`.
3. **The raw samples before `t`**, with filters that run forward only.

`tag_position` looks at the surface after a dive, so it may drop cases but never predict.

**The table itself is for** choosing or grouping cases, describing time, and outcomes that lie wholly after a call. Leave a gap, because a label reaches back up to a minute. Grouping by a phase that is known only later can select on the outcome, so say so when you do it.

A small leak remains even in `known_at`: we read the times on the whale and set the smallest stroke after seeing whole records.

## Before the tag was on the whale

Read by eye from posture, pressure and the start of the breathing rhythm. Earlier seconds "at the surface" are a boat or a pole, not a whale. The table starts here.

| Tag | On the whale from second |
| --- | ---: |
| sw14_106a | 9,925 |
| sw14_114a | 3,050 |
| sw14_119a | 697 |
| sw15_078b | 642 |
| sw15_090c | 1,806 |
| sw15_091b | 5,373 |
| sw16_133b | 2,343 |

The other 20 start on the whale as far as we can see. The end comes from the floating posture for 24 tags and by eye for 100a. 061a and 078b end on the whale. [All times](deployments.csv).

## Where the tag moved on the whale

A whale lying level at the surface should read near 0°. We took the median posture near the surface between deep dives. A stretch is `moved` if that is more than 15° off, and a dive if either side is off or the two sides differ by more than 15°. The limit is ours. A real tilt of the animal is not excluded.

| Tag | Hours marked | Tag | Hours marked |
| --- | ---: | --- | ---: |
| sw15_090b | 9.0, the whole record | sw15_078c | 2.7 |
| sw15_090c | 5.8 | sw14_119b | 1.9 |
| sw16_115a | 4.7, the whole record | sw15_091b | 1.8 |
| sw15_078a | 3.4 | sw15_100b | 1.4 |
| | | sw15_061b | 0.9 |

**Leave out 115a, and the end of 090b from its last deep dive on.** They are the worst. In other `moved` stretches do not trust `descent`, `bottom`, `ascent` or `behaviour`. `phase_b`, `surface` and `shallow` come from depth alone and are not affected. `unknown` means under a minute near the surface on one side, mostly at the ends of records.

## Limits

- **One author wrote both methods**, and both use the same pressure.
- **27 files are not 27 whales.** Some were tagged [more than once](https://github.com/DenisSergeevitch/whales2human/pull/907). Count dates or whales. No date is new: most of these deployments are also in S01 or S19A.
- **Waves and breathing rock a whale at the surface**, so strokes there are partly not strokes.
- **At the bottom the tag reads "on its side" 29% of the time and "upside down" another 29%.** Strokes taken from the usual pitch angle fade or change sign then. Method A reads them in the whale's own frame.
- The magnetometer of 114b rocks against gravity, so method B flips its sign. [T-429](../../theories/current/heard-call.md) found an unstable compass in 106b, 114b, 119b and 134a.

## Credit

Recordings: Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen, [S06 v2](https://doi.org/10.17632/msvscjgtfp.2), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The labels are our derived work, under the same terms. The authors have not endorsed them. The phase rule and the idea of vertical rest follow Miller et al. 2004 and 2008 as quoted in [Isojunno and Miller 2015](https://doi.org/10.1890/ES14-00130.1), full credit in [S1632L](../../SOURCES.md#s1632l-dive-phase-and-vertical-rest-rules). The other limits are ours.

@yesetsissenov with Claude Code (Opus 5.6).
