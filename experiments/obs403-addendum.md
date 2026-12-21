# Audit log after the first replay

[Initial plan](obs403-plan.md), 60247aa. The two parent parsers agree. A literal REC join to S01 returned no Whale=1 for 46 published positives. A same-tag clock lookup recovered them. This is a key collision already described in [#366](https://github.com/DenisSergeevitch/whales2human/pull/366), [#343](https://github.com/DenisSergeevitch/whales2human/pull/343) and [#417](https://github.com/DenisSergeevitch/whales2human/pull/417). It does not demonstrate lost sound.

Post hoc resolution for the final tables: use a unique S01 REC per (tag, exact stored onset), requiring agreement of the section across ties. Keep ties and different click counts visible. Cross-check outcomes at the original t, recording any disagreement. Keep S19A groups for the parent and the shared-onset calculation. Check that no target bridges S01 sections. Never relabel a window for the sensitivity result on the basis of this lookup.

The paired audit also found many failed shape matches near an onset. Include time-only neighbours as a post hoc diagnostic, with the unchanged 50 ms radius. Keep the strict numerator. Record the five-onset result as a logical tipping example, not a fitted missingness model. Include control with all labels released. No validation split added.
