# Does a whale hold still after it hears a call?

@lazarevtill with Claude Code (Claude Opus 5.5) · exploratory · 2026-12-21 ·
frozen with its sensitivity before the movement after any of these calls was scored

## Where the question comes from

[T-429](heard-call-plan.md) left one lead at the moment of another whale's
coda, a score of 38.4% for rotation 2 to 4 s after 131 isolated calls. It was
chosen from 24 measures after seeing the score. A review for this plan then
showed that the lead is weaker than we wrote. The measure subtracts two
earlier changes, and **three of its four terms come from before the call**.
Without the term after the call it scores 32.4%. Listeners rotated *more* than at the
comparison moments throughout, also at 2 to 4 s (59.9%). What is left after
the call is a short dip against the seconds around it (42.0%).

A whale holding still to listen would dip. So would a restless spell that is
dying down, or a measure that carries over movement from before the call.

Here the lead becomes a prediction with a direction, on **other calls**, with
the rival built into the comparison. The movement before the call is matched
and not only subtracted, so just what follows time zero can move the score.

- **Prediction 1, a call.** After another whale's coda reaches the tag, the
  wearer rotates less at 2 to 4 s than at nearby moments when it had been
  rotating just as much and no coda arrived.
- **Prediction 2, a new voice.** It rotates less after a coda in a different
  voice from the one before than after a coda in the same voice, in the same
  stretch of calling. Both sides hold a call, so being in an exchange cannot
  explain a difference.
- **Rival.** Calls fall at the end of restless spells. Moments matched on the
  movement just before them then show the same drop, and the scores stay at
  50%.

These are the same tags and dates as T-429, all studied before. A success
would be a lead that held on calls not used to choose it. It would not be an
independent replication. None of the calls behind the lead is used for
prediction 1. The review did score 6 of its 302 calls with the older measure,
inside an average over 173. We have seen no other result on the rest.

## Who, when and what

- **Records.** [S19A](../SOURCES.md#s19a-retagged-deployment) codas and
  [S06](../SOURCES.md#s06-depth-and-posture) v2 movement, as in T-429, with the
  same checksums, release times and clock.
- **Call.** A coda of three or more clicks credited to a non-wearer. Time zero
  is its first click on the wearer's tag. No wearer coda starts within the next
  4 s. It lies at least 13 s from every call behind the lead, and at least 4 s
  after the previous call kept here. Earlier codas may be close, unlike T-429.
- **Matched moments, prediction 1.** On the same tag, 5 to 60 s before or
  after the call, in whole seconds, nearest first. No non-wearer coda starts
  within 2 s of the moment and no wearer coda starts in the next 4 s. Depth is
  within 5 m or 25%. The vertical direction is the same. The log rotation rate over the previous
  5 s **and** over the previous 2 s each lies within .3 of the call's, about
  35%. Moments are at least 2 s apart. Keep up to eight and need three.
- **Matched calls, prediction 2.** Here all non-wearer codas can serve, also
  those behind the lead. The voice is the median pulse interval inside the
  clicks (`IPI`), which reflects body size. The previous non-wearer coda ended
  at most 15 s earlier. A difference up to .05 ms means the same voice and
  above .10 ms a new one. The rest are left out. Each new-voice call is
  compared with up to eight same-voice calls within 300 s whose wait since the
  previous coda is within 2 s of its own. Depth, direction and both prior
  rotation rates must match, here within .5. One matched call is enough.
- **Measure.** Log of 1° plus the rotation rate between 2 and 4 s after time
  zero, minus its mean over the previous five one-second steps. This is the
  measure behind the lead.

## Score and decision

For each call, the share of its matched moments that it outranks. Average over
calls. Guessing gives 50%, and holding still gives less. The *p* value is
one-sided and flips all calls of a date together, 9,999 times, because dates
and not calls are the independent unit.

There are two predictions, so each is held to .025.

- **Held on these dates** if *p* ≤ .025, *p* ≤ .025 again without the date
  with the most calls, and *p* ≤ .05 when all dates that share a tagged whale
  flip together. Fork, for one, wore tags on three dates. That leaves seven
  groups.
- **Retired, for a response of the reference size,** if *p* > .025. The
  reference is rotation slowed by 30% in half of the listeners for prediction
  1 and in all of them for prediction 2. Both reach *p* ≤ .025 in more than
  90% of simulated studies.
- **Inconclusive** if *p* ≤ .025 but either of the other two conditions fails.

Reported without a vote:

- the 0 to 2, 4 to 6 and 6 to 8 s bins, 2 to 4 s against those three, and each
  date;
- prediction 1 with time zero moved by 4, 8 and 12 s either way. A drop of the
  same size there would not belong to the call;
- the calls behind the lead under this stricter match (`lead`);
- the wearer's own codas (`own`). If the wearer holds still after those too,
  the drop goes with calling in general and does not need hearing.

## Sensitivity, committed before scoring

| | Prediction 1 | Prediction 2 |
| --- | ---: | ---: |
| Calls kept | 302 | 212 |
| Tags, dates | 20, 14 | 17, 13 |
| Matched moments or calls | 1,653 | 555 |
| Calls on the largest date, 2 March 2015 | 123 | 92 |
| Share outranked on rotation before time zero | 51.5% | 49.7% |
| Left out: a wearer coda within 4 s | 704 | 275 |
| Left out: too few matches | 709 | 222 |
| Left out: overlaps an earlier call | 136 | 69 |
| Left out: no movement record | 28 | 7 |

For prediction 1 another 474 of the 2,353 non-wearer codas lay near a call
behind the lead. To measure sensitivity we named a random matched moment the
pretend call and slowed its rotation at 2 to 4 s. *By date* is *p* ≤ .025 with
whole dates. *Full rule* adds the other two conditions.

| Planted change | Prediction 1, by date | full rule | Prediction 2, by date | full rule |
| --- | ---: | ---: | ---: | ---: |
| Nothing (false alarms) | 2.2% | 1.2% | 1.6% | 0.8% |
| Rotation × .7 in half of calls | **91.0%** | **76.8%** | 37.0% | 21.2% |
| Rotation × .7 in all calls | 100% | 100% | **94.5%** | **72.8%** |
| Rotation × .5 in half of calls | 100% | 97.8% | 78.0% | 51.0% |
| Rotation × .5 in all calls | 100% | 100% | 100% | 93.0% |

Planted changes are independent between calls. Real calls in one exchange are
not, so detection is on the generous side.

**Does real bunching raise false alarms?** We slid the whole call sequence of
each tag against its movement by a random amount of at least two minutes and
scored it as if it were real. That keeps the bunching and removes the meaning.
Prediction 1 averaged 50.1% over 360 runs and passed *p* ≤ .025 in 3.1% of
them. Prediction 2 averaged 49.9% over 120 runs and passed in 1.7%.

## Considered and dropped

Does a whale hold still when its own coda is **answered**, compared with the
same moment after a coda nobody answered? This would be the cleanest contrast.
It cannot be run here. In 231 of 325 cases the wearer calls again within 4 s,
which mixes its own calling into the measure. Forty calls remain, and a halved
rotation in half of them would be noticed in only 25% of studies.
