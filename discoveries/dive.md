# W02 · Five clicks and a long dive

**The first five clicks gave a useful clue to how long the caller would stay down.** That clue might be available to another whale. We have yet to show that a listener uses it.

For each of 45 excursions off Dominica, take the first eligible call assigned to the whale wearing the tag. When its fifth click arrived, the tag had to be deeper than 10 m. Start the clock there. A return means spending five continuous seconds at 10 m or shallower.

| First to fifth click | Away at least 20 min | Back sooner | Median time to return |
| --- | ---: | ---: | ---: |
| Under 0.5 s | **19** | 1 | 46.1 min |
| At least 0.5 s | **2** | 23 | 2.3 min |

## The five trips that matter most

A simple forecast gets **42 of 45** right. Exchanging fast and slow labels among excursions recorded by the same instrument gives **26.24** correct on average. The calls come from 12 instruments over seven dates. Five dates have a nonzero advantage over the exchange baseline. All five favor the sound forecast. Flipping whole date effects gives one equally favorable arrangement in 32.

A second forecast asks only whether the tag was already descending at least 0.9 m/s before the call. It gets **43 of 45** right. Both forecasts were right on 40 trips. Their five disagreements all come from two days.

| Date | Sound alone right | Movement alone right | Rows in the dialogue CSV |
| --- | ---: | ---: | --- |
| 2 March 2015 | 1 | 2 | 232, 514, 1197 |
| 31 March 2015 | 1 | 1 | 2472, 2552 |

These are the trips a critic should examine first. A large raw association leaves little information about whether the sound adds anything once the animal's motion is known.

## Later dates (held test)

**Weakened.** We applied the same rule unchanged to tags from dates that were not used to choose it. Before any later trip was computed, the selection code was checked on the development tags. It reproduced every count above, and 44 of the 45 manifest rows with identical decisions.

| First to fifth click | Away at least 20 min | Back sooner |
| --- | ---: | ---: |
| Under 0.5 s | **9** | 0 |
| At least 0.5 s | **4** | 5 |

**Fast openings still went with long stays, 9 of 9.** But four of nine slower openings did too. The sound forecast was right on **14 of 18** trips (77.8 %). The planned minimum was 80 %. The other two criteria passed: a difference of 0.56 in the share away, against at least 0.50, and a one-sided Fisher p of 0.015. Earlier descent at 0.9 m/s or faster was right on **16 of 18**.

The test ran in two steps. The six later dialogue dates (1 April 2015 to 13 May 2016) gave 14 trips on five dates: 9 of 9 against 2 of 5, sound 12 of 14, p 0.027. That first step passed. An addendum, written after that first result and before any sw103a trip was computed, then added sw103a (12 April 2016), which is in the [retagged table](../SOURCES.md#s19a-retagged-deployment) but not in the dialogue CSV. Its four trips were all slower openings. Two of them were made while the whale was already descending at 1.2–1.3 m/s, and both were followed by dives of about 45 minutes. The sound got those wrong and movement got them right. The addendum's rule was to report the pooled verdict, so the result is **weakened**, not held.

Across the 18 trips, sound and movement disagreed six times. Movement was right four times. The two trips the sound won had descent speeds of 0.86 and 0.82 m/s, just under the cutoff. On the first 14 trips, a speed cutoff from 0.5 to 0.8 m/s gets all of them right (post hoc). Pooled with the development trips, the one fast opening made at a descent below 0.5 m/s was followed by a quick return. So the later dates add no sign that the opening carries information beyond the caller's movement. Open PRs reach the same rival on the development trips: [#211](https://github.com/DenisSergeevitch/whales2human/pull/211), [#224](https://github.com/DenisSergeevitch/whales2human/pull/224) and [#356](https://github.com/DenisSergeevitch/whales2human/pull/356) weigh the opening against descent on the development trips.

The later sample leans on 1 April 2015 (7 of 18 trips). On that date, two pairs of trips by the two tagged whales are the same descents, 13 s and 49 s apart. The later dates had been used for [F04](../theories/failed/dive-state.md) and other questions, but not for this outcome. The [date rules](../experiments/README.md#which-recordings-count) treat them as already scored, so whether they count as unseen for this outcome is for review to decide.

[Plan](../experiments/w02-later-plan.md) · [replay](../experiments/README.md#w02-on-the-later-dates) · @aklto · [#876](https://github.com/DenisSergeevitch/whales2human/pull/876).

## How we read the tag

- Use the development dates and usable tag-wearer assignments with at least five clicks. Exclude ambiguous duplicate assignments and conflicting click times. An excursion runs between sustained visits to the shallow band. Require at least 20 minutes plus five seconds of future coverage.
- Use the trailing median of five 10 Hz pressure samples. Estimate descent speed from the change between six seconds and one second before the first click. Pressure increases with depth.
- The [event manifest](../experiments/dive-events.csv) fixes the 45 selected calls. Row numbers include the header as row one. The [replay](../experiments/README.md#dive-forecasts) reconstructs all three decisions on these rows. It leaves the original call selection fixed.

The half-second rule and the 20-minute horizon were specified after earlier explorations of these dates. The longest short trip had 13.43 minutes remaining and the shortest long trip 36.44 minutes. A wide range of cutoffs would separate them. There is no basis for a precise time message. Repeated tags may capture the same exchange, and a tag label can misidentify the caller.

**Caller check.** A later [voice marker audit](../theories/current/voice-marker.md) found that rows 2100 and 2152 (31 March 2015) have a pulse interval closer to another whale's than to the labelled wearer's usual value, in both tag views. This is evidence of a possible caller mismatch, not proof. As a sensitivity analysis, without them the sound forecast is 40/43 and movement 41/43. Eight of the 45 rows could not be checked: six are missing from the IPI table and two come from a tag with too few codas for a signature.

[Sharma et al. dialogue records](../SOURCES.md#s01-dominica-dialogues) · [Jacobs et al. sensor data](../SOURCES.md#s06-depth-and-posture) · [The posture counterexample](../theories/failed/descent-command.md) · [How to test for a listener response](../theories/current/dive-intention.md)

[Opening replay and two-row sensitivity](../experiments/source-replay.md) · [#139](https://github.com/DenisSergeevitch/whales2human/pull/139). Excluding the two candidate disputes in #71 leaves sound at 40/43 and movement at 41/43. Caller identity remains uncertain.
