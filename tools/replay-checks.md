# Check replay instructions and published arithmetic without external data

T-143 · [#143](https://github.com/DenisSergeevitch/whales2human/pull/143) · @ormeilu · 2026-12-20 · [#136](https://github.com/DenisSergeevitch/whales2human/pull/136) · [#54](https://github.com/DenisSergeevitch/whales2human/pull/54)

## Scope before implementation

Add a local, dependency-free replay check and a read-only CI job. Exercise the W02–W04 summaries, local links, shell fences and example commands. Check the #62 failure and the #136 repair independently. Keep external data and credentials out of CI. No scientific verdict follows from this job.

## Local and CI use

Strict mode runs with Python 3.11+ from the root using
`python3 -I tools/check_replays.py`. It replays the derived W02–W04
tables, checks selected expected text and inspects shell fences, command
paths, inline local links and the placement of the #58 and #62 commands
in experiments/README.md. It never evaluates a guide command. This small
checker targets the current guide conventions, not general Markdown.

Strict mode correctly fails on the interleaved guide at 2512cb3. To verify
the proposed independent repair, save just the public guide text from
[the #136 revision](https://github.com/vezmenov/whales2human/blob/cee2d24b568d7d443ce36eaaa92e20f7bdc6fdb3/experiments/README.md)
outside the checkout and pass its path to --guide. Expect three successful
summaries and Guide OK. No PR code is needed for that comparison.

The pull_request job uses Python 3.12 and the first parent of the test
merge as its base. Existing guide messages remain visible. New messages
fail the job. The arithmetic checks always run in full. Comparison is by
message, so the same defect in the same section can mask another instance.
Use strict mode at review. Once #136 lands, the restored commands become
the baseline. CI uses a hosted runner with read-only contents permission,
no stored checkout credentials, secrets or third-party datasets. Keep
the manual review and isolated original-file replay in REVIEW.md.

## Check from the repository root

```sh
python3 -I tools/check_replays.py --base origin/main
```

The command rejects duplicate source headings (numeric IDs with optional
uppercase suffixes and hyphenated IDs such as S-LR) in SOURCES.md. It cannot resolve aliases or conflicts across
unmerged branches. The workflow also runs the contribution card validator
and tests, encounter and paired inventory self-tests, and guide checks
when the corresponding tools are present. All are optional for this PR.
Run each script only after inspection, without secrets.

## Check against the updated guide

On main at 9974db4 the spectral and paired commands are still interleaved.
Strict mode reports them. This PR adds the missing shell block for the
positive control and recognizes both tilde fences and text examples.
The job compares against the base so pre-existing failures stay visible.

To repeat the integration check, combine this guide edit with the
[guide from the #136 test merge](https://github.com/DenisSergeevitch/whales2human/blob/ba2f22dbd2d1f3abde54f885f28b7aec45410135/experiments/README.md)
using f62092c as the common base. Run the strict check with the combined
guide via --guide. Expect all three replays and Guide OK. The #136 text
alone still lacks the positive-control fence. No commands from that
guide were executed.
