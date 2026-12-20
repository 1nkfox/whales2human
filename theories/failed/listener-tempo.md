# T-26 · A listener's own reply tempo on other days did not help

**Status: failed, as pre-registered.** We asked whether knowing *which* whale is listening helps forecast how quickly it answers another whale's coda. It did not help. Fork is the only whale tagged on three development dates. Her own reply delays from her other days gave a slightly *worse* forecast than other whales' delays on all three of her days. Her result sat in the middle of a fair null. Draft PR [#26](https://github.com/DenisSergeevitch/whales2human/pull/26) · owner [@vsem-azamat](https://github.com/vsem-azamat) · [frozen plan](../../experiments/listener-identity-plan.md) (commit `3917f88`) · [scorer](../../experiments/listener_identity.py).

## Why ask

A sperm whale **coda** is a short, patterned burst of clicks. Whales often exchange codas, one answering another. The project wants evidence about the whale that *hears* a sound, the recipient. Most open listener tests pool every tagged whale into one "listener" ([#1](https://github.com/DenisSergeevitch/whales2human/pull/1), [#2](https://github.com/DenisSergeevitch/whales2human/pull/2), [#12](https://github.com/DenisSergeevitch/whales2human/pull/12), [#14](https://github.com/DenisSergeevitch/whales2human/pull/14) and the [T02](../current/shared-rhythm.md) group). If individual listeners answer at their own steady pace, pooling could blur a real link between a sound and the reply. And if listeners' replies did carry a personal signature, the timing of a reply might later help say *who* or *what kind of whale* was listening.

We first hoped to compare young and adult listeners, or a calf answering its mother. The recordings cannot support either comparison. Only one tagged listener is young (Tweak, a juvenile male, with 7 usable replies). No mother and offspring wore tags on the same day. So we asked the narrower question these data can answer. Does a **repeat listener** keep its own reply tempo from one day to the next?

## What we did

The data are the dialogue table from [S01](../../SOURCES.md#s01-dominica-dialogues) by Sharma et al. (2024), with the Dominica Sperm Whale Project. Each row is one coda heard on a suction-cup tag, with its start time, length, click gaps and a local voice number. Voice 1 is the whale wearing the tag. We named each wearer by joining the dialogue rows to the same file's `DominicaCodas.csv`, using the same date, the same number of clicks and every click gap within 0.5 ms. On every tag, voice 1 carried exactly one whale number (`IDN`) and every other voice carried none. Whale attributes come from Gero's 2012 PhD thesis (Dalhousie, handle [10222/15852](https://dal.scholaris.ca/handle/10222/15852)). We cite facts only and do not reproduce its tables.

- **A turn** is another voice's coda that is followed, next in the same annotated stretch (`REC` segment), by a coda from the wearer. The reply must start after the incoming coda starts and no later than 10 s after it ends. The **delay** runs from the end of the incoming coda to the start of the reply. It is negative when the reply overlaps.
- **Guards.** We dropped an incoming coda if it repeated a wearer coda from the previous second (a possible echo). We also dropped a reply if the same coda was credited to the wearer of another tag that day. We found the clock offset between same-day tags from matching codas.
- **The unit is one tag-date, one listener on one day.** Turns within a day are correlated and are not independent trials. A tag-date counts only with at least 5 turns.
- **The forecast** for each turn blends the median of the wearer's earlier delays that same day with a prior from *other* days. The prior gets the weight of 5 turns. The **self prior** is the average of the same whale's medians on her other days. The **pooled prior** is the median of every other whale's medians on other days.
- **Score.** The gain is the mean absolute error (MAE) with the pooled prior minus the MAE with the self prior. A positive gain favours identity.
- **Test and null.** T is Fork's mean gain over her three development dates. We formed every set of three eligible development tag-dates on three different dates, treated each as a pretend whale and computed its T in the same way. The p value is the share of those sets that score at least as high as Fork.
- **Decision, fixed in advance.** Identity helps only if all three gains are positive, p ≤ 0.05 and T is at least 5% of the pooled MAE. The prediction fails if T ≤ 0 or p > 0.20.

## What we found

`python3 -I experiments/listener_identity.py "$D/S01/sperm-whale-dialogues.csv" "$D/S01/DominicaCodas.csv"` checks both files' SHA-256 and prints everything below.

**Counts.** S01 has 3,840 codas on 22 tags over 13 dates. The 13 development tags have 3,030 codas: 1,133 from wearers and 1,897 from other voices. There were 612 places where the wearer's coda came next after another voice. No turn was dropped as an echo or for starting too early. Twelve replies were dropped as disputed credits, 6 each on Pinchy's and Fork's tags on 31 March 2015. Five replies came more than 10 s later and abstained. That leaves **595 turns on 11 eligible tag-dates, from 9 whales on 7 dates.** Two tags had no usable turns (sw078b and sw114a).

| Fork (IDN 5151) | Turns | Self prior | Pooled prior | MAE, pooled | MAE, self | Gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| sw078a · 19 Mar 2015 | 46 | 1.193 s | 0.825 s | 1.606 s | 1.624 s | **−0.019 s** |
| sw085a · 26 Mar 2015 | 115 | 0.066 s | 1.022 s | 1.733 s | 1.750 s | **−0.017 s** |
| sw090b · 31 Mar 2015 | 13 | 1.234 s | 0.825 s | 1.700 s | 1.763 s | **−0.062 s** |

| Planned test | Observed | Identity helps if | Fails if |
| --- | ---: | ---: | ---: |
| T, mean gain | **−0.033 s** | ≥ +0.084 s and all three > 0 | ≤ 0 |
| Pretend-whale sets with T at least Fork's | **81/129 = 0.628** | ≤ 0.05 | > 0.20 |

Both failure conditions hold. **Fork's own history adds nothing here.** Her result ranked 81st of 129. The pretend-whale T values ranged from −0.189 to +0.224 s, with a median of −0.014 s.

**Why it fails: Fork does not keep one tempo.** Her median delay was 0.11 s on 19 March, 2.36 s on 26 March and 0.02 s on 31 March. That spans almost the whole range of the 11 development tag-dates, from −0.30 to 3.11 s. On 31 March, Fork and Pinchy wore tags in the same encounter. Pinchy's median was 2.27 s and Fork's was 0.02 s. So the shared day did not make them similar either.

## Checks against the result

The planned null already compares like with like. A self prior averages only one or two daily medians, while the pooled prior is a median of six to eight, so a self prior is noisier by construction. The pretend-whale sets carry the same handicap, so they measure what identity adds beyond that noise.

These checks were **written after the verdict was seen** (`--followup`). They cannot change it.

- **No single tag-date drives it.** Leaving each non-Fork tag-date out of the pool kept T between −0.032 and −0.013 s and p between 0.48 and 0.63. Removing Atwood (sw061b), the largest tag with 286 turns, gave T −0.013 s and p 42/88.
- **Prior weight.** With k = 1, 2, 10 or 20 turns, or with the prior alone, T stayed negative (−0.014 to −0.157 s) and p stayed between 0.55 and 0.71.
- **Same encounter as the prior.** We gave Fork the whole-day median of the other tag in her encounter as a prior. This peeks at later turns, so it is descriptive only. It was no better than her own other-day prior: MAE 1.626 vs 1.624 s on 19 March, and 1.964 vs 1.763 s on 31 March.
- **Delays have two modes.** On every eligible tag-date except one, some replies overlap the incoming coda or follow it within 0.5 s, and others come 2–3 s later. The share of fast replies ranged from 0% (sw114b) to 75% (sw119a). Fork's was 57%, 38% and 69% on her three days. A daily median flips between the two modes.
- **Within one day the tempo moves.** On 26 March, Fork's medians in her 12 segments with at least 3 turns ranged from −0.84 to +4.19 s. Her day was a sequence of fast and slow stretches, not a steady personal pace.

## Secondary analyses (planned, cannot change the verdict)

1. **Reused dates.** We repeated the test for every whale with at least two eligible tag-dates across all 13 dates. These are Fork, TBB (5759), Laius (5981) and Jocasta (5987). Six of those dates were already spent by [F04](dive-state.md), so this is **not an unseen test**. Gain was positive on 2 of 10 whale-days (TBB on 1 April 2015 and 29 April 2014). The mean gain was −0.162 s. Shuffling whale labels among the 19 eligible tag-dates, with seed 26, 10,000 draws and no whale twice on one day, gave p = 9,647/10,000 = 0.965. The real labels scored lower than almost all shuffled labels, which offers no support for a personal tempo.
2. **The young listener.** Tweak (6070, sw078c) had 7 turns with a median delay of 1.22 s. That is above 64% of the 11 development medians. This is one whale on one day, and it supports **no** statement about life stage.
3. **Same coda, two listeners.** On 31 March 2015, 92 codas by third voices were linked between Pinchy's and Fork's tags as non-wearer codas on both. The next annotated coda was Pinchy's own on her tag 24 times. It was Fork's on her tag 5 times. Both wearers came next 4 times, and neither did 67 times. Pinchy's tag has more annotated wearer codas (142 vs 41), so this is descriptive and partly reflects annotation.
4. **Life-stage labels for other voices.** The [ROLE track](https://github.com/DenisSergeevitch/whales2human/pull/27) wrote no labels, because its test was inconclusive. We saw ROLE's result on the shared track board after our plan was frozen. It did not affect any choice here. This analysis is **not available**.

## What this rules out, and what it does not

It rules out a simple idea for these recordings. A listener's reply delay from other days does not add usable information to what the same day already shows. This holds for Fork, the only whale tagged on three development days, and for the other repeat wearers on reused dates.

It does **not** show that sperm whales lack individual reply styles. Fork's three days fall within 12 days with her family unit U, and this is one whale. The dialogue table is a partial annotation, so a missed coda between two annotated ones lengthens a delay, and an empty stretch is not silence. Voice 1 is the wearer by convention. The tag hearing a coda does not show that the wearer heard it or was answering it. Callers have no identities, so caller identity, kinship and unit could not enter. Reply *probability* was not tested, because we had seen the turn counts before planning.

## What a next test needs

- A listener tagged on several days with many turns. Score the same comparison on **new encounters**.
- A description of the situation that separates fast, overlapping replies from slow ones before the reply arrives. The two-mode pattern above is an exploratory observation from these same recordings. It is a lead, not a finding. Link the [T02 shared-rhythm](../current/shared-rhythm.md) PRs, which study the timing of the next opening.
- Identified callers, so a listener's response to kin and to non-kin can be compared within the same encounter.

## Reproduce

See [experiments/README.md](../../experiments/README.md#listener-identity). Add `--followup` for the checks above, and `--details` to list every turn and exclusion by CSV line number. An independent reimplementation of the counts is pending in PR #26.
