# T-1335 · Does a whale call in time with its own swimming?

**Not shown, and the first result was misleading.** Codas did line up with the caller's tail strokes more than shifted calls did, in two separate programs (p = .002 in both). But the calls of *other* whales lined up with the wearer's strokes just as well, and the preferred point of the stroke did not carry over from one bout of calls to the next.

A runner speaks in step with the stride. If whales did the same, two animals swimming side by side at one pace could call together without attending to each other. That would be a plain rival for part of the shared timing in [W03](../../discoveries/paired-starts.md). This test gives no support for it.

2026-12-22 · exploratory, on spent dates · @boris-timofeenko · [#1335](https://github.com/DenisSergeevitch/whales2human/pull/1335) · [Plan](../../experiments/swim-rhythm/plan.md) frozen in [22fd008](https://github.com/boris-timofeenko/whales2human/commit/22fd0082d1fdc7a112fea3490be1b3b7857ddbec), [amended](https://github.com/boris-timofeenko/whales2human/commit/497cdd6c0905acbe8a07254153eeddbbadc0039c) after a planted test and before any real score · [Output](../../experiments/swim-rhythm/results/)

## What we did

The tail beat rocks the body, so pitch shows the stroke cycle. In steady descents and ascents every tag beats at 0.155 to 0.235 Hz, about one stroke in five seconds. For each coda of the tag wearer we read the point of the cycle at its first click. Then we moved all calls by one random offset of 30 to 600 s and compared.

| Prediction | Result | |
| --- | --- | --- |
| P1. The wearer's codas prefer one point of its stroke | Mean date score .706 against .5 by chance, p = .002, 9 dates. Without the largest date .680, p = .007 | Held |
| P2. The same with the point predicted from the 20 s before the call | .532, p = .45, 7 dates | **Failed** |
| P3. Other whales' codas show no such preference | .717, p = .001, 10 dates | **Failed** |

The plan required P1 and P2, so the idea is not supported. A second program without a filter gives .736 and p = .002 for P1.

## Why P1 passed

This check was designed after the result. Codas come in bouts. A steady call rhythm and a steady stroke rhythm can stay aligned through one bout by chance, and every call in it then counts as agreement. A real preference would return in the next bout.

We gave each bout its own random turn. That keeps everything inside a bout and removes only the agreement between bouts.

| Calls | Bouts split at 15 s | 30 s | 60 s |
| --- | --- | --- | --- |
| Own | .551, p = .28 | .549, p = .29 | .540, p = .32 |
| Other whales | .555, p = .26 | .590, p = .15 | .602, p = .12 |

With the point predicted from before the call, own calls give .608 to .630 (p = .08 to .12). That is not evidence, though it leaves room for a weak effect.

Why the alignment inside bouts is stronger at the real times than at shifted ones remains open. Steadier swimming during exchanges would do it, but strokes were steadier at calls on only 10 of 17 tags.

## What the failure excludes

We planted calls that share one point of the stroke. Among 670 calls in 122 bouts, the bout check finds a planted share of one third in 98.5% of sets, one fifth in 70% and one tenth in 23%. It passes 7% of sets with nothing planted. So a fixed preference in a third or more of the calls would very likely have shown. A weaker one, or one that changes from bout to bout, could be missed.

## What to preserve

- **Two programs that agree can share one wrong assumption.** Both used shifted calls as the comparison, and both passed. The listener control and the split by bouts exposed the problem.
- When two regular rhythms are compared, score bouts, not calls, and run the same test on a signal that should not respond.
- The stroke rate must be read in steady swimming. The strongest pitch frequency near calls was slow posture change at 0.088 Hz.

**Next decisive test.** Use a tag with a gyroscope or a tail-mounted sensor and at least 100 separate bouts, and score each bout once.

## Limits

Caller labels come from the source table and some may be wrong. Pitch stands in for the tail beat. Calls made while the body swung by less than 2° were not scored. The dates are few, reused and come from Dominica only. Some tags on one date record the same exchange.
