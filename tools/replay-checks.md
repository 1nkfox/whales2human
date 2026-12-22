# Check replay instructions and published arithmetic without external data

T-143 · [#143](https://github.com/DenisSergeevitch/whales2human/pull/143) · @ormeilu · 2026-12-20 · [#136](https://github.com/DenisSergeevitch/whales2human/pull/136) · [#54](https://github.com/DenisSergeevitch/whales2human/pull/54)

## Scope before implementation

Add a local, dependency-free replay check and a read-only CI job. Exercise the W02–W04 summaries, local links, shell fences and example commands. Check the #62 failure and the #136 repair independently. Keep external data and credentials out of CI. No scientific verdict follows from this job.

## Local and CI use

This check is optional. It runs code from the checkout, including three
summary scripts. Follow the [isolation rule](../REVIEW.md#one-decision-at-a-time).
Inspect the code first and use an isolated environment without credentials.

Strict mode runs with Python 3.11+ from the root using
`python3 -I tools/check_replays.py`. It replays the derived W02–W04
tables, checks selected expected text and inspects shell fences, command
paths, inline local links and the placement of the #58 and #62 commands
in experiments/README.md. It never evaluates a guide command. This small
checker targets the current guide conventions, not general Markdown.

Strict mode correctly fails on the interleaved guide at 2512cb3. To verify
the original independent repair, save just the public guide text from
[the #136 revision](https://github.com/vezmenov/whales2human/blob/cee2d24b568d7d443ce36eaaa92e20f7bdc6fdb3/experiments/README.md)
outside the checkout and pass its path to --guide. Expect three successful
summaries and Guide OK. Only the guide text is read from #136.

The pull_request job uses Python 3.12 and the first parent of the test
merge as its base. Existing guide messages remain visible. New messages
fail the job. The arithmetic checks always run in full. Comparison is by
message, so the same defect in the same section can mask another instance.
The commands restored by #136 are now part of the baseline. CI uses a hosted runner with read-only contents permission,
no stored checkout credentials, secrets or third-party datasets. Keep
the manual review and isolated original-file replay in REVIEW.md.

## Check from the repository root

```sh
python3 -I tools/check_replays.py --base origin/main
```

The command rejects duplicate source headings (numeric IDs with optional
uppercase suffixes and hyphenated IDs such as S-LR) in SOURCES.md. It cannot resolve aliases or conflicts across
unmerged branches.

## Check against the updated guide

After #136 merged, the guide at 9fd51e0 still had bare commands in
Positive control and Voice marker audit. This PR puts both command
sequences in shell blocks. It also checks the script path in an inline
example such as the WhAM details command without treating that example
as an unfenced shell block. This includes commands wrapped across two lines. Inline examples cannot satisfy the two
required section checks.

The optional guide tests use `python3 -I tools/test_replays.py`. The strict
check on this branch should print three successful summaries and
`Guide OK`. It reads the examples as text and runs only the three
summary scripts listed in the checker.
