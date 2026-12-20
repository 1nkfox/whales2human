# Are delayed starts actually the next marked turn?

@TeaOwl, exploratory decomposition of #138, motivated by the failed
forecast in #200. I read both results, including 107 observed vs 74.70
expected, and the #138 code before this plan. No counts by intervening
role inspected. Prior work has used all three dates. No new holdout.

First reproduce #138 P1 on S19A sw103a and the launch S04 sheets with
both binary roles and at least a 30 s padded span. Treat each recording
separately within its date. As there, count each B start in (2.5,3.5]
seconds after the last A click for distinct local roles, and shift B
as a train on the same padded span at the same 200 offsets. A role
may pool whales. At A end the window is defined. Later starts are
outcomes, never predictors.

Partition every real and shifted hit by whether another onset falls
strictly between A onset and B onset. Classify the first intervening
start as B itself, A again or another role. Recompute order after
each shift. Keep tied endpoints or ambiguous first roles separate.
Only a unique adjacent pair can count as the very next marked turn.
Also report first B since A onset even if another role starts between
them. Count unique observed B rows. Count the number of A opportunities
with a later annotated window boundary inside the observed span.
No inference of continuous coverage, silence or a particular listener.

Hypothesis: more than half the pooled excess (observed minus mean
shifted count) survives requiring adjacency, with positive adjacent
excess on every date and after omitting each recording. Failure of any
condition rejects this interpretation of the aggregate. If total counts
cannot be reproduced, reconcile before interpreting. Report signed
changes even if a subset exceeds 100% of net excess. Show examples
and all hit locators, test omitting both disputed sheets from #108
and removing anchors without a fully bounded window through the last
annotated click. Shared bout rhythm and labeling are rival explanations.
No fitting. Rebuild with a second implementation on the same inputs.
Run python -I experiments/next_turn.py DATA --rows with xlrd 2.0.2.
