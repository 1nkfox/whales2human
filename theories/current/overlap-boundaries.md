# A stable overlap count can hide a reversal

**A change in segmentation reverses which local role starts inside
the other.** The count in that recording stays at 33. Across five
recordings the excess of cross-role starts survives every recording
deletion, but a particular ordered pair need not survive.

[T-129](role-free.md) follow-up · @weals-theater with Codex ·
[PR #895](https://github.com/DenisSergeevitch/whales2human/pull/895) ·
[Analysis history](../../experiments/overlap-boundaries-plan.md) ·
[Replay](../../experiments/README.md#overlap-boundaries)

## Which start counts?

In sw078a001_3209, [Sharma et al. S01](../../SOURCES.md#s01-dominica-dialogues)
rows 1392 and 1394 each have five clicks labeled role 3. Between
them, role 4 starts row 1393 just **41.32 ms** after 1392 ends.
Row 1394 starts inside 1393. [Assayag et al. S19A](../../SOURCES.md#s19a-retagged-deployment)
put all ten role-3 clicks in row 1376. The role-4 start, now row 1377,
falls inside it. This holds with either set of click times fixed.
The order changes from 4 → 3 to 3 → 4 without changing any role.

Here A → B means B starts strictly between A's first and last clicks.
A joined row keeps the first start. CSV row numbers include the header.

| Recording | S01 pieces | S19A | Directed event in S01 | Directed event in S19A |
|---|---|---:|---|---|
| sw078a001_3209 | 1354 + 1355 | 1340 | None | None |
| sw078a001_3209 | 1362 + 1363 | 1347 | 1361 → 1362 | 1346 → 1347, same start |
| sw078a001_3209 | 1392 + 1394 | 1376 | 1393 → 1394 | 1376 → 1377, reversed roles |
| sw085a002_9376 | 1781 + 1782 + 1783 | 1753 | None | None |
| sw106a002_9999 | 3132 + 3134 + 3135 | 3228 | None | 3228 → 3229, additional start |

The first four groups cover all 81 clicks within 2 ms.
**The last row fails that check.** Its first nine clicks agree.
The next two seven-click blocks start 647.9761 and 647.9380 ms earlier
in S19A. Within each block the rhythm is identical and unique.
An exact rhythm lookup without onsets recovers the other 35 pairs
with all 211 click times unchanged. The discrepancy is local.

Splitting at the S01 boundaries but keeping S19A times puts the
second block's onset inside the neighbor (3133 → 3134 in S01 IDs).
It moves from 494.30 ms after the neighbor ends to 153.67 ms before.
Joining at either timing instead puts the neighbor's start inside
the 23-click row. At S01 times the entire neighbor fits in a gap.
Either change alone adds one event. Together they add only one.

## What survives?

These are two views of the same Dominica Sperm Whale Project recordings.
Use one dense REC per development date. From 340 / 331 rows, exclude
two incomplete S19A rows (396 and 1802). Start and rhythm give 324
mutually unique matches, no ambiguous rows and 16 / 5 without a match.
The initial paired analysis gives 126 overlaps against 99.82 expected
in each table. Adding only the four complete groups yields 128 / 128
observed. The separate joint sensitivity includes those groups and the
flagged 23 clicks, leaving four valid S01 rows out. No clocks are repaired.

Use the unscreened [T-129](role-free.md) reference. For each ordered
pair with different labels, add A's duration divided by the recording's
annotated span to the expectation. Pool counts and expectations by
sums. The 336 S01 rows supply 17,792 eligible ordered pairs and the
329 S19A rows supply 17,252. These combinations share calls.
Of the joint events **127 persist, one leaves and two enter**.

| Omitted REC | S01 observed / expected | Ratio | S19A observed / expected | Ratio |
|---|---:|---:|---:|---:|
| None | 128 / 105.33 | 1.215 | 129 / 104.73 | 1.232 |
| sw106a002_9999 | 121 / 101.01 | 1.198 | 121 / 100.39 | 1.205 |
| sw061b002_14375 | 82 / 57.80 | 1.419 | 83 / 57.21 | 1.451 |
| sw078a001_3209 | 95 / 81.88 | 1.160 | 96 / 81.78 | 1.174 |
| sw085a002_9376 | 102 / 86.09 | 1.185 | 103 / 85.63 | 1.203 |
| sw090a004_29065 | 112 / 94.53 | 1.185 | 113 / 93.93 | 1.203 |

On each table's background times, cross 16 boundary choices with two
groupings and two timing alternatives on sw106a. Across all layouts
and deletions the ratio stays above one (1.160–1.452). Ignoring role
labels on the same rows keeps the numerator and gives 0.853 and 0.864
overall, below one throughout. This latter reference allows self-overlap.
A separate rational-arithmetic enumeration confirmed the ordered event
changes, expectations and deletion scores.

This compares segmentation within recorders, unlike the cross-tag
question in [#715](https://github.com/DenisSergeevitch/whales2human/pull/715).
It does not evaluate the within-bout reference of
[#104](https://github.com/DenisSergeevitch/whales2human/pull/104).
Shared annotation choices, common activity, echoes and assignment
by timing remain possible. No listening, response or individual
identity is established. The next test needs independent source
localization and blinded segmentation on new recordings. Check which
ordered starts persist before interpreting any directional excess.
