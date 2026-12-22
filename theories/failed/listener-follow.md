# T01 · The paired-start summaries do not forecast a listener's move

**No listener forecast is established.** The fast/slow departure split in the
W05 proposal is real in its 45-row summary, but the movement columns belong to
the same event row as the opening. The table does not link that movement to a
second whale. A separate 19-pair timing summary records three later starts
before click two of the earlier call reached the recorder. Under the direct
path and source-assignment assumptions, click two cannot have caused those
starts. The samples are exploratory and overlap familiar recordings.

This audits the proposed W05 claim in [open PR #937](https://github.com/DenisSergeevitch/whales2human/pull/937), not a merged finding. The exact plan is
[here](../../experiments/listener-follow-audit-plan.md); reproduce the
arithmetic from the repository root with:

```sh
python3 -I experiments/listener_follow_audit.py
```

## What the summaries say

The 45 rows in `experiments/dive-events.csv` give this event-level contrast:

| Opening | Events | Descending | Away |
| --- | ---: | ---: | ---: |
| Fast | 20 | 17/20 (85%) | 19/20 (95%) |
| Slow | 25 | 2/25 (8%) | 2/25 (8%) |

This is a strong association with recorded movement, but its unit is an event
row. No listener ID, listener movement window or separately paired outcome is
present. The date table has seven dates, and no date has both fast and slow
events with the proposed listener outcome. Thus the contrast cannot show what
one whale's clicks forecast about another whale's next movement.

In `experiments/paired-starts.csv`, 16/19 pairs are coded together and 3/19
`both_split`. The three split rows have margins of −48.65160 ms, −115.49160 ms
and −77.01667 ms between the later start and arrival of click two from the
earlier call. They are all from the table's three separate recording/date
entries (two on 2015-03-26, one on 2018-05-20). These timings challenge a
response to the completed early gap in those examples. They do not exclude a
response to click one, an overdue beat, a common event or shared movement.

The script prints exact source hashes, date breakdowns and the three timing
rows, and checks the reported counts. Hashes on this checkout:

| File | Rows | SHA-256 |
| --- | ---: | --- |
| `dive-events.csv` | 45 | `12b3e74147c3ee497712ee967bd9b88346ae4936aa61e3519be10cac7efb1429` |
| `paired-starts.csv` | 19 | `72b11eed24a749b91aa6f5bf2cf1fbfd6a1a18118c57215a18b3b3ea4113f6a4` |
| `two-tag-starts.csv` | 37 | `05cbdfcfc2e1eaeb6ebff70aff517d74b0cacde80a0368212f2e28849d6efcf2` |

## What this rules out, and what it does not

It rules out treating the 85–95% versus 8% departure split as a scored
listener forecast from these files. It also rules out click two as a cause of
the three negative-margin starts if the source assignments and direct-path
assumptions hold. It does **not** show that another whale never responds, that
click one was too late, or that the rows correctly identify two individual
whales. The annotations do not resolve echoes, direct propagation to the
listener, hearing, or whether the listener's movement was already underway.

The next decisive test needs synchronized, independently localized caller and
recipient tracks, a continuously observed recipient movement series, measured
arrival time at the recipient, and a frozen comparison against the
recipient's pre-cue movement and the pair's shared state. Keep all views of
each encounter in one split and report every miss and ambiguous assignment.

## Sources and status

Exploratory reanalysis of committed derived summaries from [S01 Dominica
dialogues](../../SOURCES.md#s01-dominica-dialogues) and the existing [W03
paired-start analysis](../../discoveries/paired-starts.md). No source files or
new external material were added. The original source tables, identities and
sound paths were not independently reconstructed here. This is a calculation
check and interpretation audit, not biological replication.
