# Draft the three required entries for a routine PR

T-144 · [#144](https://github.com/DenisSergeevitch/whales2human/pull/144) · @ormeilu · 2026-12-20 · [#109](https://github.com/DenisSergeevitch/whales2human/pull/109) · [#136](https://github.com/DenisSergeevitch/whales2human/pull/136)

## Scope before implementation

Propose an opt-in alternative for routine contributions. Preserve the existing ledgers and review obligations. Validate one card per PR and generate deterministic views of reviews, experiments and uses. Separate forecast outcome, support and replication. Require direct edits for changed discoveries, credits, corrections and ownership. Exercise malformed cards and out-of-order contributions.

## Revision after review

The initial plan proposed an alternative to editing shared files. The
current helper only drafts text. It cannot satisfy the submission rules
by itself. The three public files remain the authoritative records.

For a routine contribution with no discovery change, copy the
[example](../records/144.json) into a separate directory as NUMBER.json.
Set discovery_changed to the boolean false and give a specific review_reason.
Use the actual PR number, owner, date, track and relative Markdown report.
List existing source IDs and explain their exact use. When none apply,
use an empty list and “No new data or external material.” The validator
rejects changed findings, missing reasons and unknown source IDs.

Run the first command below with --records PATH for a private draft folder.
The example runs without arguments. Output includes a review sentence and
rows matching both public tables. Review the wording, link the relevant
source entries and check credits yourself. Commit all three edits in
[DISCOVERY_REVIEWS.md](../DISCOVERY_REVIEWS.md), [LOG.md](../LOG.md) and
[SOURCES.md](../SOURCES.md). Update the open track and owner. Keep older
entries and edit the existing review when revising a PR. No card needs
to be submitted. Follow [AGENTS.md](../AGENTS.md) directly for scientific
changes, new credits or corrections.

The tests cover invalid records, order, escaping, the explicit no-change
decision, table widths and preservation of the public files.

## Check from the repository root

```sh
python3 -I tools/cards.py && python3 -I tools/test_cards.py
```
