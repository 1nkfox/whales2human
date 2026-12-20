# T02 | Will the second gap widen?

Exploratory S01 test by @TeaOwl with Codex. Saw launch results, PR titles,
header, role frequencies and first row before scoring. Unlike #34 on tempo,
predict signed change in milliseconds (second gap minus first).

Use only single-deployment development dates March 2 and 26, 2015 (sw061b,
sw085a). No fitting. Within exact REC sort by TsTo. Take consecutive role
1, other positive role, role 1 triples. At the other role's third click
predict gap change on the next annotated start conditional on it being
role 1 within five seconds. Require previous wearer start within five
seconds before cue onset and completed before it. All three need two
positive gaps. Reject tied starts and a wearer already starting by cue
click three. Also check a 200 ms buffer after that click.

Compare repeating the wearer's last change with moving halfway toward
the cue. Shared rhythm or averaging could mimic copying. Cycle cues
by one eligible case within REC and cue role (wrap, singletons fixed).
Also halve the prior change toward zero. Report rows, exclusions and
absolute errors via python -I experiments/gap_change.py ../tea-dialogues.csv
(S01 ledger hash). Require equal-date MAE at least 1 ms below persistence,
positive gain on each date and lower error than both controls overall
and with buffer. Report leave-one-date-out range. Failure retires this
rule here. Missing date or no movable cues leaves comparison inconclusive.
