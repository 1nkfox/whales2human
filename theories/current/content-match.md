# T-889 · Does it matter *what* the wearer heard begin?

**Status: inconclusive on 2014–2016, evidence gap on May 2018.** We found no sign that the
content of a heard onset matters. Every kind of heard onset raised the wearer's start hazard by
about the same amount. The data cannot exclude a moderate content effect.

**Question.** [#737](https://github.com/DenisSergeevitch/whales2human/pull/737) and
[T-865](lead-placebo.md) ask whether *an* onset from another whale predicts the tagged whale's
(the *wearer's*) next coda start. The project's goal is a *specific sound*. Here we split heard
onsets by content. Their first gap is known once the second click has arrived. An onset
**matches** if that gap is within 15% of the first gap of the wearer's own last coda. If
whales join codas that open like their own, matching onsets should invite a start more than
non-matching ones.

[Plan](../../experiments/content-match-plan.md), frozen in
[`6661b601`](https://github.com/DenisSergeevitch/whales2human/pull/889/commits/6661b601f359085e5272cea2b2c5724e8895475f) before any
onset was split by content. Owner @YevgeniyMovsesov,
[PR #889](https://github.com/DenisSergeevitch/whales2human/pull/889), stacked on
[#865](https://github.com/DenisSergeevitch/whales2human/pull/865). Both collections passed the #737
reproduction gates and were scored once each.

## Result

The model is the own-cycle Cox model with base covariates, as in #737. Heard onset is
(t − 1, t]. The unheard placebo is the same split for onsets in (t, t + 1], which the wearer
cannot yet have heard.

| | 2014–2016 (S19A, 959 starts) | May 2018 (S04, 248 starts) |
| --- | ---: | ---: |
| Heard, matching: O / E_own, HR | 77 / 38.06, 2.42 | 17 / 8.50, 2.07 |
| Heard, not matching | 84 / 46.06, 2.20 | 13 / 8.84, 1.78 |
| Heard, content not yet known (second click after t) | 106 / 55.34, 2.27 | 23 / 10.84, 2.13 |
| HR_match / HR_unmatch, heard (95%) | **1.10 (0.53–2.27)** | 1.16 (0.39–3.93) |
| Same ratio, unheard placebo | 1.06 | 0.97 |
| Dates favouring content | 5 of 12 | 1 of 2 |
| **Frozen verdict** | **inconclusive** | **evidence gap** (E_own match 8.50 < 15) |

- **The content-blind onset carries as much as a matching one.** When only the first click had
  arrived, the hazard ratio was 2.27 on S19A and 2.13 on May. A start follows an onset whatever
  its opening, including before the opening can be known. This is what a timing-only cue
  predicts.
- **No band choice rescues content.** On S19A the ratio was 0.93 at a 10% band, 1.22 at 25%,
  1.16 after the shared-click screen and 0.78 without the dominant tag sw061b. On May it was
  1.02 and 1.09 for the two bands, and 1.16 after the screen.
- **It is not refuted,** because the S19A upper bound (2.27) does not exclude an effect of 1.5×.
  The per-date counts are small (often under 5 matched starts).

## What this means

Within the #737 own-cycle model, we see no evidence that the heard opening rhythm tells the
wearer anything beyond "a coda has started". This agrees with earlier content tests on other
outcomes ([T-131](../failed/matched-reply.md), [T-135](../failed/type-switch.md),
[T-189](../failed/identity-reply.md), [T-15](../failed/count-copy.md)). Unlike them, it uses
the wearer's own cycle and an unheard placebo.

## Limits

- Exploratory, reused recordings. On S19A one tag supplies 39% of starts. On May only 2 dates
  and 3 tags were used, too few for the frozen rule.
- The first gap is a coarse summary of content. Pulse spectra, click count and the full rhythm
  are not used, because they are not known when the onset begins.
- The 15% band is an assumption. Matching is relative to the wearer's last coda, not its
  repertoire.

## Next test

Detecting a content effect of 1.5× with about 80% power needs roughly six to seven times the
S19A data. That figure comes from the jackknife standard error of the log ratio (0.37) and is
approximate. Use a larger
annotated tag collection, with the same frozen model, and pool it only with an equal-weight date
rule.

## Reproduce

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/content_match.py --test
python3 -I experiments/content_match.py "$D"     # S04 part needs xlrd==2.0.2
```

The inputs are the same as for [T-865](../../experiments/README.md#t-865-lead-placebo-for-wearer-joining).
The run takes about 7 minutes. [Sources](../../SOURCES.md#s19a-retagged-deployment) ·
[Log](../../LOG.md) · [Rules](../../AGENTS.md)
