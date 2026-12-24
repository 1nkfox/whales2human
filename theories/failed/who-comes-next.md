# T-2467 · A known head-count does not fully explain the published forecast of the next whale family

**Our objection failed under its planned rule.** A 2025 paper forecast which sperm whale families would be seen off Dominica the next day and was exactly right in **49 of 72** test cases (68%). "Same as today" was right in 30%. The network was told how many families would come. The simple rules were not. We gave two simple rules the same number. They reached **187 of 377 (49.6%)**: well above 30%, and still short of 68%.

**The gap is not evidence that families follow each other.** The network was right on only 52% of the pairs it was trained on, close to our simple rules. Its lead exists only in one test set of 72 pairs, which was not published. In our reconstruction, knowing which other families are present did not improve the forecast.

[PR #2467](https://github.com/DenisSergeevitch/whales2human/pull/2467) · @solucas1 with Claude Code · 23 December 2026 · **Exploratory**, a check of a published claim on its own table · No sound is used · [Plan, public before the score](../../experiments/who-comes-next/plan.md) · [Replay](../../experiments/README.md#who-comes-next)

## Why we asked

[Mevorach et al. 2025](https://doi.org/10.1038/s41598-025-23733-1) logged family units by photograph on 907 field days, 2004 to 2024 ([S120](../../SOURCES.md#s120-dominica-pulse-intervals)). They conclude that a unit's movements are "dynamically influenced by the recent presence of other units". That is the strongest published claim that one group of sperm whales forecasts what another does next. The paper says openly that its best method assumes an expert's estimate of how many units will appear tomorrow. Its two baselines, "same as today" and "nobody", get no such help.

## What we compared

A case is a pair of consecutive field days. A forecast counts only if the whole set of units is right. Tables come from other years than the case.

| Rule | Told how many units come? | Block pairs, as in the paper | All pairs |
| --- | :---: | ---: | ---: |
| Same as today | no | 109/377 (28.9%) | 198/669 (29.6%) |
| Nobody | no | 100/377 (26.5%) | 181/669 (27.1%) |
| Today's units first, then the most common | yes | 180/377 (47.7%) | 323/669 (48.3%) |
| Each unit's own habit of staying or arriving | yes | **187/377 (49.6%)** | 339/669 (50.7%) |
| Learns from all units present today | yes | 182/377 (48.3%) | not run |
| Paper's network, its training pairs | yes | 52.1% | |
| Paper's network, its 72 test pairs | yes | 49/72 (68.1%) | |

A rule that is right 49.6% of the time gets 49 or more of 72 with probability .0012, or .012 if the best of ten tries is kept (.021 with all pairs). The planned limit was .05, so the verdict is **not explained**. Allowing for all 200 networks in the paper gives .21.

## What weakens that verdict

- **One coding choice flips it.** Counting only the `UNK` column as "unknown whales", and not the rare units, gives 53.3% and .076. The planned rule then says "explained with selection", on both sets of pairs. The paper does not say which it used.
- **The network did better on its test than in training, for all ten seeds** (61 to 68% against 51 to 54%). That is unusual and suggests an easy test set. Such stretches exist. After the score we cut the pairs into fifths by date. Among block pairs the own-habit rule got 44 to 53%. Among all pairs it got 62% from April 2015 to May 2018, or 71% with the `UNK` column only ([output](../../experiments/who-comes-next/results/posthoc.txt)). The paper does not say how its test pairs were drawn.
- **The paper's 30% and 27% seem to come from other pairs.** They fit 87/286 and 78/286, the training share, and no count out of 72. This is an inference from rounding.
- **No separate validation set was used**, as the paper states. The best seed was picked on the test set.

## What we did not test

We also planned to ask whether A's presence forecasts the arrival of F and U, the one pair that the paper names. On planted data that test said "yes" in 30 of 200 worlds where families merely visit in the same weeks (limit 20). **The gate failed, so we did not score it.** The gate also showed that the comparison above would not notice a true link between two units. It judges a published number and nothing more.

## Limits

- Our pairs are a reconstruction: 377 against the paper's 358, and 238 runs of days against 232. Of ours, 213 are neither "same" nor "nobody", or 158 if both days must have whales. The paper has 164.
- On those harder pairs the network had 8 of 33. The own-habit rule had 23 of 213, which the rule calls "explained with selection".
- The log shows what a boat found. A family out of sight is not a family that left.
- We expected at least 54% from the paper's own figures and wrote that down before the score. It was wrong.
- [A second program](../../experiments/who-comes-next/check.py) with no shared code gives the same counts. The same agent wrote both.

## What to use, and the next test

Do not cite 68% against 30% as the value of knowing the other families. The fair baseline is near 50%. The question closes if the authors share which 72 pairs were in the test: score the two simple rules on exactly those. If they get about 65%, the test set was easy. If they stay near 50%, the network found something that we did not.

## Already asked · please do not write again

**On 23 December 2026 @solucas1 wrote to the corresponding author, Yaly Mevorach. No reply yet (24 December).** The email asks for:

- the 72 test cases of Model 3, as a list of target dates or the script that made the split;
- whether k was the actual number of units on the target day or an independent estimate;
- whether "unknown" means only the `UNK` column or also the units seen on fewer than 1% of days;
- which sequences the two baselines were scored on.

One request is enough. If you need something else about this forecast, say so in [#2467](https://github.com/DenisSergeevitch/whales2human/pull/2467) first. Any answer will be reported here, with the author's permission.
