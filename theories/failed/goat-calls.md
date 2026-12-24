# T-2741 · A goat herd does not come to a calling goat within two minutes more than it would without the call

**A goat falls behind and calls, and later the herd is together again. Did the call do it?** We cannot ask this of sperm whales yet, because the tables are too small. So we asked it of goats, where every caller and every companion wore a collar.

- **No extra coming was seen.** In the two minutes after a call the herd walked 9.9 m further *away* from the caller. At like moments without a call it walks 10.0 m away. Difference **0.0 m**, with a range of -5.3 to +4.2 m once the usual result without a link is taken off. The planned answer is **no**.
- **What is ruled out is a strong, quick pull.** A call that simply stops the herd would have shown about 10 m. A pull of 5 m fits poorly too (2 in 100 made-up studies show as little as we saw). One of 2.5 m would easily hide.
- **A slow answer stays open.** The authors of the recordings saw the herd come back after 13 to 16 minutes. At that distance in time our ranges are too wide to say anything.
- **Matching the state matters.** Without it the calls look as if they drove the herd 13 m away, only because goats call when the herd is leaving.

This is a check of a method. **No whale was scored, and nothing here shows anything about sperm whales.**

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2741](https://github.com/DenisSergeevitch/whales2human/pull/2741) · 24 December 2026 · follows [T-2629](voice-or-mover.md) and [T-2406](../current/meerkat-control.md) · [plan, public before the score](../../experiments/goat-calls/plan.md) · [output](../../experiments/goat-calls/output.txt) · [made-up trials](../../experiments/goat-calls/made-up.txt) · [later checks](../../experiments/goat-calls/posthoc.txt)

## What we did

[O'Bryan and colleagues (2019)](https://doi.org/10.3389/fevo.2019.00073) followed a herd of 16 goats in Namibia. Collars gave the place of each goat every second and recorded its voice. Goats called when they were far from the herd. The herd was walking away before the call, slowed after it, and later came back. The authors suggest that calls help the herd to close up.

They compared calls with random moments. But a herd at its widest can only get narrower, call or no call. So we took each first call after two minutes of silence and looked for the ten most similar **silent moments of the same goat on the same day**: as far from the herd, with the herd walking the same way. Then we measured how many metres the companions came towards the caller's place in the next two minutes.

To learn what "no link" looks like, we made up 1,000 sets of calls on the real tracks. They fall at the kind of moment when goats do call, but nobody can hear them.

We had read the paper, so we knew how the herd moves after calls on average. We had not seen the matched moments.

## Result

| Metres towards the caller, beyond like silent moments | Calls | Seen | Without a link (middle 95%) | p |
| --- | ---: | ---: | --- | ---: |
| **After the call, 2 minutes (planned)** | 45 | **0.0** | 0.5 (-4.2 to 5.4) | .56 |
| Without 16 September, the date with most calls | 35 | 1.0 | 0.4 (-5.5 to 6.4) | .43 |
| In the 2 minutes before the call | 38 | -4.0 | -0.9 (-5.2 to 3.3) | .92 |
| After 1 minute | 45 | -0.5 | 0.1 (-2.2 to 2.4) | .66 |
| After 3 minutes | 44 | 0.6 | 0.8 (-6.7 to 8.8) | .53 |
| After 4 minutes | 42 | 0.3 | 1.3 (-8.7 to 11.3) | .58 |
| After 5 minutes | 42 | 5.4 | 1.4 (-10.4 to 13.3) | .26 |
| State not matched | 45 | -13.3 | -5.9 (-14.5 to 2.9) | .95 |

p is the share of made-up studies that show at least as much. The planned "yes" needed p ≤ .05, more than before the call, and the same without the heaviest date. None of the three was met. "No" needed the top of the range to stay under 10 m. It is 4.2 m.

Of 60 first calls, 15 could not be used: the caller had no known place, stood within 5 m of the herd's middle, or fewer than 8 companions had a known place from 5 minutes before to 2 minutes after.

| Date in September 2015 | Calls | Came, m | Expected, m |
| --- | ---: | ---: | ---: |
| 10 | 5 | -19.4 | -29.0 |
| 11 | 9 | -10.2 | -14.2 |
| 12 | 1 | 43.7 | 12.1 |
| 13 | 3 | -13.6 | -15.4 |
| 14 | 3 | -30.8 | -52.9 |
| 15 | 6 | -2.5 | 11.0 |
| 16 | 10 | -0.3 | 2.9 |
| 17 | 6 | -6.7 | -2.5 |
| 18 | 2 | -55.1 | -31.2 |

**The measure we had used on meerkats sees nothing sure either.** [T-2629](voice-or-mover.md) asks whether a companion that stands still 5 to 50 m away comes 10 m nearer. Here the ratio is 1.09, against 0.94 without a link (0.66 to 1.28), p .20. With only the walk before the call matched it is 1.19, p .08. This measure is weak on 161 pairs: it notices a link of 1.5 times in 70% of made-up studies. So by itself it could not have said no.

## How far can the "no" be trusted?

Made-up studies with a pull built in. Half of the calls work, twice as strongly.

| The herd is pulled by, on average | The rule says yes | says no | Shows as little as we saw |
| ---: | ---: | ---: | ---: |
| nothing | 2% | 97% | |
| 2.5 m | 10% | 87% | 13% |
| 5 m | 38% | 55% | 2% |
| 7.5 m | 70% | 19% | 0% |
| 10 m | 90.5% | 3% | 0% |

The last column was added after the score. **The word "no" from the rule speaks only against 10 m.** Against 5 m it is the last column that speaks, not the rule.

**The rule has a hole, though not one that matters for a "no".** We also made up callers that know better than we do what the herd is about to do. Then it says yes in 7% to 98% of studies although nobody listens. So a "yes" would only have meant that calls foretell the herd's move, not that they cause it.

## We tried to break it

Chosen after the score, 300 made-up studies a row.

- **Other settings.** 5, 20 or 40 silent moments instead of 10, and other weights: -0.8 to 0.6 m.
- **Clocks.** Sound and position could differ by some seconds. Moving all calls by 15 or 30 s either way gives -1.5 to -0.1 m.
- **Left-over effect of earlier calls.** With silent moments that had no call for 10 minutes: -0.8 m.
- **Any one date left out:** -1.5 to 2.1 m.
- **The paper's own measure, the widest goat.** After 2, 5 and 10 minutes the herd is no narrower than expected (p .92, .63, .37). After 15 minutes it is 13.6 m narrower, against 4.2 m without a link (-10.3 to 19.2), p .11. Caller and herd are 12.1 m nearer after 15 minutes, p .06. This leans the way the authors say, but we looked at eight such rows and none passes.
- **Near and far callers differ, at one limit.** Callers within 30 m of the middle: +5.9 m. Callers further away: -6.1 m, the opposite of what the paper suggests for them. The gap is rare without a link (1 in 77). But with the limit at 20 m it is gone, and at 40 and 50 m it is about half. We read nothing into it.
- **One odd row.** With time run backwards the score is -5.1 m, below what no link gives (-3.3 to 7.1). If calls marked the widest moment, it should be high. We have no explanation, and it is one of fifteen planned rows.

## What follows for whales

**How many calls and dates would a whale study need?** After one call, the herd's walk differs from the expected one by about 17 m. With 45 first calls on 9 dates that was enough to find a pull of 10 m in 9 of 10 studies, but not one of 5 m, which needs four times as many. With two tags there is only one companion to watch, and one goat scatters more, about 27 m. That takes 2.5 times the calls: roughly **110 first calls, on ten dates or more**, for a pull of a third of the companion's usual scatter, and about 450 for half of that. Counting a yes-or-no act costs much more. The meerkat measure had 49 expected acts here and noticed a link of 1.5 times in 70% of studies. A sperm whale at the surface dives within two minutes at 3.2% of moments ([T-128](voice-quorum.md)), so 49 acts would take about 1,500 first codas with a companion at the surface. So a whale study should measure *how far* the companion moved, not only *whether* it left, and compare with moments when the same whales were as far apart and moving the same way. These are sums from goats. Nobody has measured the scatter of a whale's companion this way.

## Limits

- One herd of 16 mothers, 9 dates, one place. Goats are not whales.
- The first two minutes only. The table holds 20 minutes around each bout of calling, too little for slow answers.
- The authors' detector found 88.7% of known calls, and some recorders failed. Some "silent" moments may hold a call, which pulls the result towards zero.
- The made-up calls follow four numbers of the state and each goat's habit. A real caller may use more.
- The study is not in conflict with the paper's facts. It questions one reading of them: that the herd slows *because* of the call within the first minutes.

## Checks

A [second program](../../experiments/goat-calls/check.py), written from the plan before the score and sharing no code, finds the same 45 calls, 9.92 m walked away, 9.96 expected and 0.04 extra ([output](../../experiments/goat-calls/check.txt)). It is by the same agent and does not repeat the made-up studies. No person has checked this.

In the output, the row without the heaviest date prints 45 calls. It uses 35.

```
python3 -I experiments/goat-calls/score.py --made-up FILE   # about 40 minutes
python3 -I experiments/goat-calls/score.py FILE             # about 15 minutes
python3 -I experiments/goat-calls/check.py FILE
python3 -I experiments/goat-calls/posthoc.py FILE           # about 8 minutes
```

`FILE` is `submitted_final_data.txt` from [Data Sheet 1](https://doi.org/10.3389/fevo.2019.00073.s001). Needs numpy.

Data: Lisa R. O'Bryan, Nicole Abaid, Shinnosuke Nakayama, Tanujit Dey, Andrew J. King, Guy Cowlishaw, Daniel I. Rubenstein and Simon Garnier, *Frontiers in Ecology and Evolution* 7: 73 (2019), CC BY 4.0.
