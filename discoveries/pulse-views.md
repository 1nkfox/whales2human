# Two tags agree on the clicks and disagree on the pulses

A sperm whale's click can contain several pulses. We asked whether a change
in the time between the first two pulses **inside** a click helps predict
another whale's [next turn](../theories/failed/pulse-turn-5s.md).
The forecast failed. Checking its input exposed a separate problem.

**Two tags apparently recorded the same two calls. One measured no change
in pulse spacing. The other measured a change of 1.37 milliseconds.**
Treating the change measured at one recorder as a property shared by all
listeners would give conflicting answers in this example.

## A pair you can check by hand

On 29 April 2014 off Dominica, the two call starts were **5.0663 seconds
apart on each tag**. Compare these rows in the [Assayag et al. table](../SOURCES.md#s-ipi-retagged-codas),
counting the header as row 1. For each call take the median of the first
three inter-pulse intervals (IPI1–3), then subtract the earlier median.

| Recorder | Earlier → later row | Change in median pulse spacing | Using all five clicks |
| --- | --- | ---: | ---: |
| sw119a | 3554 → 3555 | 0.000 ms | 0.000 ms |
| sw119b | 3648 → 3649 | +1.367 ms | +1.342 ms |

The four gaps **between** clicks provide a separate way to match the calls.
Across all eight gaps, the largest difference between recorders is just
0.0167 ms. Fourteen other unique matches nearby support the clock offset.
[Sharma et al.](../SOURCES.md#s01-dominica-dialogues) list the same starts
and local roles in rows 3460–3461 and 3554–3555 of their dialogue CSV.
The two tables share observations. Neither tag assigned either call to
its wearer. Only sw119a supplied a movement forecast.

Could a difference in clock rate stretch one measurement? For the earlier
call, dividing each gap on B by its counterpart on A gives ratios between
0.999953 and 1.000146. The pulse median ratio is **0.543767**. A uniform
time scaling of that call cannot account for both. Which pulse was
identified, reflections, recording angle, transcription and an incorrect
match remain possible explanations. Neither table alone resolves them.

## How often did that matter?

We linked calls without using pulse spacing, role or movement. A change
means an absolute median difference of at least 0.20 ms, the screen in
[#60](https://github.com/DenisSergeevitch/whales2human/pull/60). Our
turn forecast used the continuous difference. The table counts pairs of
successive matched calls, with the tags ordered alphabetically.

| Sample | Pairs | Neither tag | First only | Second only | Both |
| --- | ---: | ---: | ---: | ---: | ---: |
| All qualifying pairs | 183 | 151 | 12 | 10 | 10 |
| Both tags mark both calls as coming from other whales | 68 | 55 | 4 | 9 | 0 |
| Pairs used in the forecast on the first tag | 43 | 39 | 1 | 3 | 0 |

The last two rows are overlapping checks. Of 68 pairs marked as incoming
on both tags, **13 crossed the threshold on one recorder and none on both**.
Seven disagreed even with one measurement ≤0.15 and the other ≥0.25 ms.
Tightening the click match from 2 to 1 ms gave 11 single-tag changes
and zero shared changes in 67 such pairs. A stricter rule can create new
unique matches and change which linked calls are adjacent.

A small number of changes limits this comparison. Shared changes would
be rare even under independence. Of those 68 pairs, 57 came from 31 March
2015 (seven disagreements), ten from 29 April 2014 (six) and one from
19 March 2015 (zero). Dropping the largest date leaves six disagreements
in 11 pairs. Adjacent pairs can reuse calls. These counts do not establish
a general rate or a tendency for whales to receive opposite signals.

## How we tried to break the match

- On each multi-tag [development date](../experiments/README.md#which-recordings-count),
  match four positive opening gaps to within 2 ms each. Require a unique
  partner in both directions per tag pair. This gave 263 links. Reversing
  the four gaps on one tag gave zero. That decoy does not rule out matching
  repeated rhythms or shared annotation decisions.
- Order links by the first tag. Require adjacent links in the same order
  and recording segment on each tag, at most 15 s apart, with separations
  agreeing to 20 ms. All 226 candidates had another link within 120 s
  supporting the first offset to 0.10 s. The pulse quality screen from
  the forecast excluded 43. The three contributing dates supplied 54,
  3 and 126 pairs in chronological order.
- In 41 of 183 pairs at least one call carried role 1 on both tags.
  See [#21](https://github.com/DenisSergeevitch/whales2human/pull/21).
  We assign no caller identity from those labels. Signed pulse changes
  had the same direction in 113 pairs, opposite directions in 41 and
  at least one zero in 29. The largest absolute discrepancy was 1.967 ms
  (3550 → 3551 against 3644 → 3645). We chose the example above after
  matching because the click timing agreed closely and it entered the forecast.

The next decisive check is to mark pulses blind on synchronized waveforms
of these same calls, distinguish direct arrivals from echoes and localize
the caller independently. Receiver-specific measurements could still matter
to a listener. The two-tag check limits what we can infer about the source.

[Matching plan](../experiments/pulse-turn-5s-plan.md#independent-measurement-challenge-before-linking-views) ·
[Replay and row locators](../experiments/README.md#pulse-spacing-and-turns) ·
[Five-second forecast](../theories/failed/pulse-turn-5s.md)
