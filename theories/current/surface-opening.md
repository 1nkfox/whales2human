# Does the wearer's own fast opening at the surface say it will leave soon?

22 December 2026 · @aklto with Claude Code (Opus 5.5) · PR pending · Stage 3 (caller), parent [W02](../../discoveries/dive.md) · [Frozen plan](../../experiments/surface-opening-plan.md) · [Replay](../../experiments/README.md#surface-opening-and-the-wearers-departure)

**Inconclusive. The frozen rule abstains. The later dates give 41 anchors in only 3 surface intervals on 2 dates, against the 10 intervals and 3 dates the plan required. On the development dates, adding the cue made the leave-one-date-out forecast worse (gain −0.059, better on 1 of 5 dates).** No result here supports a surface warning in the caller's own opening. The progress bar does not move. A passing result would not have moved it either, because every date here is reused ([why](#what-this-can-and-cannot-show)).

## Question

[W02](../../discoveries/dive.md) is the only caller pattern on record. A fast opening (first to fifth click under 0.5 s) in the tag wearer's first coda deeper than 10 m went with a long dive, and earlier descent predicted that dive just as well. This test moves the same cue to a decision point where the whale has not yet started down: **the surface**. At the end of each coda the wearer makes in the top 10 m, does a fast opening tell how soon the wearer leaves, beyond its elapsed surface time, depth, vertical speed, pitch and recent calling?

## Method (frozen before scoring)

- **Anchors, outcome, baseline, fit and score** come unchanged from [T-514](surface-chorus.md), by importing its code. Anchor: a wearer coda (S19A `Focal` = 1) ending above 10 m, after an earlier 30 m dive, with an observed departure. Outcome Y: seconds until the wearer last leaves the top 10 m before reaching 30 m and staying deeper than 20 m for 60 s. Score: mean absolute error of ln(Y + 10 s), averaged over anchors within each surface interval, then over intervals, then over dates.
- **Cue F:** the anchor's own `ICI1 + … + ICI4` < 0.5 s (W02's cutoff, not tuned). Anchors need ≥ 5 clicks.
- **Baseline M0:** ln elapsed time since the last 30 m sample, depth, 10 s vertical speed, 5 s pitch, own codas in 60 s, other codas 30–180 s before. **M1** = M0 + F. Fitted once on the seven development tags, scored once on the later tags.
- **Verdict rule:** abstain if fewer than 3 later dates have both F values, fewer than 10 later surface intervals, or fewer than 5 fast anchors in either set. Otherwise supported only if G > 0, M1 wins on ≥ 2/3 of later dates, the F coefficient is negative (sooner), and a within-tag circular shift of F gives p ≤ 0.05.

## Counts

| Tag | Date | Set | T-514 anchors | With a 5-click opening | Fast (F = 1) | Surface intervals |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 106a | 2014-04-16 | development | 0 | 0 | 0 | 0 |
| 114b | 2014-04-24 | development | 1 | 1 | 0 | 1 |
| 119a | 2014-04-29 | development | 12 | 10 | 0 | 1 |
| 061b | 2015-03-02 | development | 121 | 121 | 23 | 6 |
| 078a | 2015-03-19 | development | 0 | 0 | 0 | 0 |
| 085a | 2015-03-26 | development | 32 | 32 | 10 | 2 |
| 090a | 2015-03-31 | development | 27 | 27 | 0 | 3 |
| 091a, 091b | 2015-04-01 | later | 15 | 15 | 7 | 2 |
| 097a | 2015-04-07 | later | 0 | 0 | 0 | 0 |
| 100b | 2015-04-10 | later | 26 | 26 | 3 | 1 |
| 103a | 2016-04-12 | later | 0 | 0 | 0 | 0 |
| 134a | 2016-05-13 | later | 0 | 0 | 0 | 0 |
| **Development** | 5 dates | | 193 | **191** | **33** | **13** |
| **Later** | 2 dates | | 41 | **41** | **10** | **3** |

Two development anchors (119a) lack a usable five-click opening. The 33 fast development anchors come from 5 surface intervals on two tags (061b and 085a). The 10 fast later anchors come from 3 intervals. Codas within one surface interval share one departure, so the effective sample is the interval count, not the anchor count.

## Result

| Readout | M0 MAE | M1 MAE | Gain | Note |
| --- | ---: | ---: | ---: | --- |
| **Primary, later 2015-04-01** (15 anchors, 2 intervals) | 1.223528 | 1.220590 | +0.002939 | |
| **Primary, later 2015-04-10** (26 anchors, 1 interval) | 2.249823 | 2.248664 | +0.001159 | |
| **Later date mean G** | | | **+0.002049** | 2/2 dates; F coefficient −0.0093 |
| Development, leave one date out (5 scored dates) | 0.756584 | 0.815755 | −0.059172 | M1 better on 1/5; coefficient negative in 5/7 folds |

The decision rule printed: G > 0 ✓, 2/2 dates ✓, negative coefficient ✓, shift p = 0/1000 ✓, but **later dates with both F values 2 < 3** and **later intervals 3 < 10**. **Verdict: inconclusive (abstain).**

How small the later gain is: the frozen coefficient is −0.0093 on ln(Y + 10 s), i.e. a fast opening shifts the forecast by about 1 %. A gain of 0.002 in log error is negligible next to the 1.2–2.2 baseline errors. The circular-shift p of 0/1000 is not evidence. With F fixed per anchor and 3 intervals, any shift that moves fast labels off their own anchors lowers this tiny gain, so the control has no meaning at this sample size. It is reported because the plan required it.

## Secondary readouts (not used for the verdict)

- **Movement screen** (anchors not sinking ≥ 0.2 m/s over 5 s and not pitched ≤ −5°): 73/191 development and 5/41 later anchors remain. Later gain +0.003968, M1 better on 1/2 dates.
- **Continuous cue** ln(span): development coefficient +0.1885 (longer opening → later departure, the planned direction). Later gain +0.067139 on 2/2 dates. This line is secondary and rests on the same 3 intervals.
- **W02-style table**, first anchor per surface interval, departure within 300 s: development, fast 0/2 and slower 0/11; later, fast 0/3 and no slower first anchors. In these tags almost no surface interval with a wearer coda ended within five minutes of that coda.
- **Medians by date:** on 061b, fast anchors left after a median 667 s and slower after 636 s. On 085a, fast anchors left after 1,871 s and slower after 879 s, which is the opposite of the planned direction. The fast-versus-slow contrast on the two development tags that have fast anchors does not point consistently toward "sooner".

## Counterexamples and cases to inspect

- **085a, interval starting at sample 199233 (2015-03-26).** Seven fast codas (S19A lines 1871–1882, spans 0.439–0.494 s), all just under the 0.5 s cutoff, made while the wearer was sinking slowly and pitching down (to −11°). It stayed near the surface another 31 minutes. Under W02's logic a fast opening goes with an imminent dive. Here it did not. The spans sit so close to the cutoff that a 10 % slower measurement would relabel them.
- **100b (2015-04-10).** The single later interval on this date lasts about 2.5 hours after the anchors (Y ≈ 8,850–8,960 s). This long surface period sets most of the later baseline error. Whether it is a long rest, socializing or a tag problem is not checked here.
- **061b, interval starting at sample 162017.** Three fast codas while pitched down to −13°, with departure 164–172 s later. This is the closest case to the hypothesis, and its posture already points to the dive (a movement rival).

## What this can and cannot show

- **Not held, not transferred.** All 13 tags are on spent Dominica dates ([date rules](../../experiments/README.md#which-recordings-count)). F04 and the W02 later-date check scored the later dates. T-514 printed outcomes for these very anchors with another cue. Before the plan we looked for an unseen collection with codas, caller identity and the caller's depth (S04, S429C, S148M, S23, S590Z, S05, S506M, S58B, S81A, and a web search on 22 December 2026) and found none. So the caller stage can't pass *held* with public data at present, and this study is exploratory by design.
- **Coverage.** S19A annotation covers only part of the surface time (T-514 found 4.1 % of shallow time within 30 s of any annotated coda). Anchors exist only where annotators marked wearer codas. Unannotated surface calling is not silence.
- **Caller identity** rests on S19A `Focal`. A miscredited coda would put another whale's opening on the wearer.
- **Rivals.** Preparatory state (posture, breathing), chorus activity and the long-surface-period tags are not separated from the cue. The movement screen removes most anchors.
- **Units.** Anchors within an interval are not independent. The verdict rests on interval and date counts, which are too small.

## Checks

- `experiments/surface_opening_check.py` is a separate implementation (pandas reader, `scipy.io.loadmat`, numpy least squares; it imports neither script). It recomputes every anchor, the cue, the outcome, the frozen fit and the later scores, and gets the same counts (191/33 development, 41/10 later, 3 intervals), the same coefficient (−0.0093), the same per-date gains to six decimals and the same abstention. It does not recompute the shift control or the secondary lines. It follows the same specification, so it checks the implementation, not the design.

## Next test

A caller test that can pass *held* needs caller-attributed codas with the caller's depth from recordings nobody here has scored: for example, a future DSWP or CETI release of tags after 2016 with coda annotation, or an Azores or Pacific DTAG set with focal coda labels. Fix this rule (anchor, cutoff, baseline) as written and require at least 10 surface intervals on 3 dates with both fast and slower openings.

## Related work

[T-514](surface-chorus.md) (same anchors and outcome, another whale's coda as the cue; inconclusive). [W02](../../discoveries/dive.md) (the same cue at depth). Open [#94](https://github.com/DenisSergeevitch/whales2human/pull/94) (departure-anchored census: a fast opening by any voice in the minute before 1 of 87 departures; this study is coda-anchored, wearer-only and asks for a gain over the wearer's state). Open [#155](https://github.com/DenisSergeevitch/whales2human/pull/155) (call rate in the 2 min before dives; rate, not opening tempo). Open [#224](https://github.com/DenisSergeevitch/whales2human/pull/224) and [#356](https://github.com/DenisSergeevitch/whales2human/pull/356) (W02 against descent speed on deep trips). Open [#172](https://github.com/DenisSergeevitch/whales2human/pull/172) (fast openings and a recipient's departure, a listener design).

Sources: [S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero, Paradise and Diamant; recordings by the Dominica Sperm Whale Project) and [S06](../../SOURCES.md#s06-depth-and-posture) (Jacobs et al. 2024).
