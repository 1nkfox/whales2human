# Check encounter overlap and spent dates before scoring

@ormeilu · 2026-12-20 · [#109](https://github.com/DenisSergeevitch/whales2human/pull/109) · [#83](https://github.com/DenisSergeevitch/whales2human/pull/83) · [#54](https://github.com/DenisSergeevitch/whales2human/pull/54)

## Scope before implementation

Build a small offline register for the launch dialogue dates and overlapping tag and annotation views. Reject a proposed split if views of one encounter cross partitions or previously examined groups are claimed as untouched. Test aliases, missing groups, duplicate IDs and reservations. The register is a conservative starting inventory, not a certificate of independence.
