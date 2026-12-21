# T-1055 · Does a reply shorten the caller's next coda?

**No reply effect was detected.** A whale makes two codas in a row. When another voice started a coda in between, the second coda was 1.1% shorter than the first one predicts, against a chance spread of about ±4% (p = 0.61; 262 pairs with a reply, 309 without, on the seven development dates). Click counts did not drop either (p = 0.34). Every planned variant gave the same answer.

The test could have seen a shortening of roughly 5% or more. It cannot speak to smaller ones, and four dates carry it, one of them two thirds of the pairs.

Exploratory · [plan](../../experiments/reply-shortening-plan.md) frozen in `6c69ee4`, revised with the scorer in `3ff026c` before any real pair was scored · @sergey-nechaev · [#1055](https://github.com/DenisSergeevitch/whales2human/pull/1055)

## Why ask

In human dialogue a signal is compressed against what the partner already knows. When two people keep referring to the same thing, the description shortens, and pieces drop out right after the listener confirms (Clark & Wilkes-Gibbs 1986; [Hawkins et al. 2020](https://arxiv.org/abs/1912.07199)). Compression is also argued to shape animal signals generally ([Ferrer-i-Cancho et al. 2013](https://arxiv.org/abs/1303.6175)). I read the two arXiv abstracts; the 1986 paper I know from a search summary. None of this is about whales.

The whale version has the form this repository looks for: another whale's sound (the reply) predicting what the caller does next (a shorter coda), beyond the caller's own last coda. Nothing here assumes codas refer to anything.

## What was compared

- **Pair:** two successive codas, p then q, of one role in one recording of [S01](../../SOURCES.md#s01-dominica-dialogues), starting 1.5 to 8 s apart, with some other role calling in the 20 s before p.
- **Reply:** another role starts a coda at least 0.5 s after p starts and at least 0.5 s before q starts.
- **Outcome:** how much shorter or longer q is than p alone predicts. The prediction is a line from ln duration of p to ln duration of q, with an intercept per click count of p, fitted for each date on the other development dates and without the reply flag. Fitted on all development dates its slope is 0.87: a coda mostly repeats the length of the last one.
- **Same surroundings in both directions of time.** Only pairs where other voices were equally present before p and after q, and equally co-starting with p and with q. A state that codas merely share has no direction in time, so on such pairs it cannot make q differ from p on average. A reply that changes the next coda can.
- **Null:** the reply flag shuffled 10,000 times inside date × gap × surroundings.
- **One view per exchange.** 37 of 219 recordings repeat another tag's view of the same exchange and were dropped first (38 links, one clock offset per tag pair).

Role is a local label, not an identity. A coda on the recording is not known to have been heard by the caller.

## Result

| Comparison, development dates | Pairs, reply / none | Reply minus none | p |
| --- | ---: | ---: | ---: |
| **Primary: q against what p predicts** | 262 / 309 | **−1.1%** | **0.61** |
| Clicks dropped (sign of p − q) | 262 / 309 | −0.04 | 0.34 |
| Tempo alone, equal click counts | 217 / 272 | −0.1% | 0.95 |
| Raw change in place of the prediction | 262 / 309 | −2.5% | 0.23 |
| Co-starts not required to match | 368 / 445 | 0.0% | 0.99 |
| Every pair, exact surroundings as strata | 617 / 716 | −0.3% | 0.80 |
| One tag per date | 255 / 305 | −0.6% | 0.77 |
| Role 1 only | 79 / 116 | −2.0% | 0.33 |
| Strata also by click count of p | 243 / 289 | −0.5% | 0.82 |
| Strata also by the role's last change | 172 / 221 | −2.6% | 0.25 |
| Without the context rule | 278 / 559 | −0.6% | 0.81 |

The central 95% of the shuffled values runs from −4.0% to +4.1%. Shifting it onto the observed value gives a rough interval of −5.0% to +3.1% for the reply effect. That treats the effect as one constant shift and the pairs as exchangeable, so read it as an order of magnitude.

Among the 726 pairs with matching surroundings, q was shorter than predicted in 131 of 272 with a reply and 231 of 454 without.

**Reading under the frozen rule: no reply effect detected.**

## By date

| Date | Pairs, reply / none | Reply minus none |
| --- | ---: | ---: |
| 2015-03-02 | 164 / 215 | +0.2% |
| 2015-03-19 | 26 / 16 | +0.6% |
| 2015-03-26 | 32 / 28 | −2.2% |
| 2015-03-31 | 24 / 39 | −8.8% |

Three more development dates hold 1 to 12 pairs a side and do not qualify. Leaving any one date out, p stays between 0.24 and 0.98. Without 2015-03-02 the difference is −2.9% (p = 0.24, 98 / 94 pairs). The one date that leans toward shortening, 2015-03-31, has 63 pairs.

The six later dates hold 30 and 33 pairs in comparable strata; two dates qualify, so they **abstain** (+1.8%, p = 0.75). They have been scored for other questions and would not be an unseen test in any case.

## What changed before scoring

The first frozen version compared the raw change ln(q/p) between answered and unanswered pairs within date × gap × click count. Before scoring anything real I ran it on synthetic worlds with a known answer (200 per rule):

| Synthetic world | First version | Revised version |
| --- | --- | --- |
| Nothing planted | a direction in 1 | a direction in 5 |
| A shared state shifts durations | a direction in 10, mixed 3 | shorter in 3, mixed 1 |
| A long coda draws a reply, which changes nothing | **shorter in 111** | no direction, mixed 26 |
| A reply shortens the next coda by 8% | found in 164 | found in 199 |

A long coda is followed by a shorter one anyway, so if long codas draw replies, "answered" pairs shorten for no reason. The revision asks whether q is shorter than p predicts, uses the time-symmetric pairs, and requires the raw change to agree in sign. It is recorded in the plan as Revision 1. On the real data the first version also finds nothing (+0.7%, p = 0.54, 909 / 307 pairs), so the revision did not change the verdict.

One more slip: my hand-worked expectations for the self-test were wrong on the first run. I had forgotten that the replying role's codas form pairs too. The code was right; the expectations were corrected.

## Counterexamples and one thing seen on the way

Post hoc, from `--examples`. A reply and a much longer q: `sw061b003` role 2, p at 17429.2 s lasting 0.360 s, q 4.0 s later lasting 0.831 s, both five clicks. No reply and a much shorter q: the same role at 17322.0 s, 0.819 s then 0.441 s. Large changes of form happen with and without a reply.

The scorer also prints the opposite direction as a description: when q is longer than p predicts, is it more often followed by another role's coda? On the development dates yes, by 2.0% (p = 0.043, 690 / 871 pairs), and on the later dates by 3.4% (p = 0.13). This was not a prediction, it is one of some twenty printed comparisons, and it is not corrected for that. It points the same way as [T-1034](https://github.com/DenisSergeevitch/whales2human/pull/1034), where an extra click precedes a change in chorusing. It is a lead for a frozen test, not a result.

## What this does not establish

- **No small effect is excluded.** Shortenings under about 5% are within the noise.
- **Not independent encounters.** Four dates qualify and 2015-03-02 supplies 379 of 571 pairs. Successive pairs share a coda, so the pair-level p is, if anything, optimistic.
- **An unanswered pair may be an unannotated reply.** The dialogue table is a partial annotation. The context rule narrows this and does not remove it.
- **Hearing is assumed.** Role 1 is usually treated as the tag wearer; that subset agrees (−2.0%, p = 0.33) on 195 pairs.
- **One line for every role.** Whales and coda types may differ in how closely a coda repeats the last one. The raw-change variant errs the other way and agrees.
- **Duration and click count only.** A reply could change rhythm or timing without changing length.
- **Human reduction is slow and partner-specific.** It builds over repeated references to one thing. A next-coda test would miss a change that needs many exchanges or a known referent.

## Replay

See [Reply and the next coda](../../experiments/README.md#reply-and-the-next-coda). One input, standard library only, fixed seeds. A second run reproduced the scored output byte for byte.
