# Generate review, experiment and source indexes from one card per PR

T-144 · [#144](https://github.com/DenisSergeevitch/whales2human/pull/144) · @ormeilu · 2026-12-20 · [#109](https://github.com/DenisSergeevitch/whales2human/pull/109) · [#136](https://github.com/DenisSergeevitch/whales2human/pull/136)

## Scope before implementation

Propose an opt-in alternative for routine contributions. Preserve the existing ledgers and review obligations. Validate one card per PR and generate deterministic views of reviews, experiments and uses. Separate forecast outcome, support and replication. Require direct edits for changed discoveries, credits, corrections and ownership. Exercise malformed cards and out-of-order contributions.

## Pilot for routine entries

Use [records/144.json](../records/144.json) as a worked example. Copy to
records/NUMBER.json after getting a PR number and replace every example value.
Use the contribution date, owner, track and a repository-relative Markdown
report. Supply the actual comparison, limitations, disposition and next step.
List previously credited IDs with the exact use or leave the list empty and
write “No new data or external material.” The report still links the source entries.

Allowed values are in [cards.py](cards.py). Separate forecast direction,
support and replication. For example F05 would read failed, insufficient,
same encounters. Each record declares no discovery change. Direct edits remain
necessary for changes to claims, source credits, corrections, track ownership
or historical rows. Existing records keep their original URLs and wording.

Run the commands below from the root using Python 3.11+. The first prints
three Markdown tables in date and numerical PR order, with paths relative
to the repository root. The second runs two test groups. Avoid committing
a generated aggregate on each branch. The records directory is the persistent
index and reviewers can generate the tables locally. The initial #144 entry
is also logged under the previous rules. Count it once by PR number.

The maintainer checks the owner, PR number, actual evidence, links, source use
and no-change decision against the diff. The schema checks shape and existing
references. It cannot certify provenance or scientific judgments. Inspect
code before running it in isolation.

## Check from the repository root

```sh
python3 -I tools/cards.py && python3 -I tools/test_cards.py
```
