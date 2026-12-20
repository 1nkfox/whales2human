# T-178 · Does another voice's coda push back a whale's next coda?

**No.** If two whales were coupled oscillators, a coda heard late in a whale's own calling cycle should delay its next coda. On 16 dates the opposite happened: the next coda came slightly **sooner** than a matched null predicted. A control using a coda the whale could not yet have heard showed much of the same speeding-up, so most of it reflects shared bursts of activity, not a reaction.

Owner [@Linklow](https://github.com/Linklow) · [PR #178](https://github.com/DenisSergeevitch/whales2human/pull/178) · Agent: Claude Opus 5.5 (Claude Code), bundled [autoresearch skill](../../.agents/skills/autoresearch/SKILL.md) · [Plan](../../experiments/phase-response-plan.md) · [Analysis](../../experiments/phase_response.py) · [Independent recount](../../experiments/phase_response_check.py)

## The idea

Picture whale B calling every few seconds. Halfway through B's wait, whale A makes a coda. A *phase response curve* asks how much B's next coda moves, depending on where in B's cycle A's coda fell. In marmosets this pattern was read as two coupled oscillators ([Takahashi et al. 2013](https://doi.org/10.1016/j.cub.2013.09.005)), though a larger study later found stochastic timing instead ([Grijseels et al. 2024](https://doi.org/10.1101/2023.10.07.561358)). The coupling account predicts that a late cue **lengthens** B's cycle. If each whale keeps its own clock, there should be no shift. Related: [#69](https://github.com/DenisSergeevitch/whales2human/pull/69) found that a voice's own rhythm forecasts its return better than an equal delay. [T-138](https://github.com/DenisSergeevitch/whales2human/pull/138) found a reply shortage followed by an excess 2.5–3.5 s after a coda.

## Method

- **Cycle.** For a local role B with codas starting at `b_{k−1}, b_k, b_{k+1}`, the previous cycle is `P = b_k − b_{k−1}` (1–15 s) and the actual cycle is `T = b_{k+1} − b_k` (≤ 30 s). Outcome `r = ln(T/P)`.
- **Cue.** The first other-role coda that starts after B's coda k ends and before both `b_k + P` and `b_{k+1}`. Phase `φ = (a − b_k)/P`.
- **Null.** The identical selection applied to the other roles' starts rotated within the recording (200 offsets). This preserves the bias that comes from requiring the cue to precede B's next coda.
- **Score.** `Δ_late` = mean r for cues at φ ≥ 0.5 minus the null. The coupling account predicts Δ_late > 0.
- **Samples.** Development: S01 seven development dates, one tag each (47 recordings, 2,163 codas). Confirmation: six later S01 dates, S04 May 2018 sheets and S19A sw103a (40 recordings, 1,042 codas, nine dates). All were used before for other timing questions, so confirmation is a reproduction on different dates. Transfer: S05 2023 birth encounter.
- **Power before scoring.** A 10% late-cue lengthening passed the rule in 99/100 (development) and 97/100 (confirmation) null worlds. The false-positive rate was 1/100.

## Results

| Sample | Late cues | Mean r, observed vs null | Δ_late [95% by date] | Early cues | Δ_early | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Development, 7 dates | 433 | +0.1397 vs +0.1753 | **−0.0356 [−0.0844, −0.0250]** | 270 | −0.0908 | Not a candidate (wrong sign) |
| Confirmation, 9 dates | 180 | +0.0795 vs +0.1568 | **−0.0774 [−0.1321, −0.0267]** | 123 | −0.0798 | **Failed** (Δ_late ≤ 0) |
| S05 birth encounter, 1 date | 470 | +0.4549 vs +0.3639 | +0.0910 (no date interval) | 646 | −0.1083 | Reported only |

Every leave-one-date-out estimate of Δ_late was negative: development −0.0645 to −0.0298, confirmation −0.1005 to −0.0640. Late cues came with a cycle about 3–7% shorter than the null, early cues about 8–9% shorter. Only the single birth encounter, with many whales calling at once, showed lengthening after late cues.

## Was it a reaction? (post hoc control)

These checks were added after the results above. They take the cue from B's **next** cycle, a coda B could not have heard when it timed coda k+1. The outcome is the same, and the selection and null are matched.

| Sample | Placebo Δ_late | Placebo Δ_early | Real minus placebo, late [95%] | Real minus placebo, early [95%] |
| --- | ---: | ---: | ---: | ---: |
| Development | −0.0156 | −0.1063 | −0.0200 [−0.0515, −0.0027] | +0.0154 [−0.0412, +0.0557] |
| Confirmation | −0.0440 | −0.0399 | −0.0334 [−0.0925, +0.0064] | −0.0399 [−0.1209, +0.1324] |

The unheard cue reproduces all of the early-cue shortening and about half of the late-cue shortening. Shared bursts, in which both voices speed up together, explain most of what looked like a response. A residual 2–3% shortening after late cues is significant on the development dates only. It is a hint, not a finding.

## Verdict

**The coupling prediction failed.** On 16 dates, cues late in a whale's cycle did not delay its next coda. The apparent speeding-up is mostly shared activity. The independent recount (own parser, linear scans) reproduced the development counts and means exactly: 433 late cues, Δ_late −0.0356, and 270 early cues, Δ_early −0.0908.

## Limits

- Local roles. S04 pools all non-wearers into one role. Echoes or merged voices can create cues.
- The null-world power check rotates non-focal roles together, which is approximate with three or more roles.
- The placebo assumes that activity state changes slowly across two cycles.
- Missing annotations near another voice would bias which cues are seen.

## Next decisive test

Use paired tags with independent caller assignment. Take cycles in which the other whale's coda arrives unusually early or late *relative to its own rhythm*, a natural perturbation, and compare the listener's next interval with the future-cue placebo on new dates.

## Reproduce

```sh
D="$HOME/whales2human-inputs"   # S01, S05, S04 sheets and the S19A table as in experiments/README.md
python3 -I experiments/phase_response.py "$D" --sample dev
python3 -I experiments/phase_response.py "$D" --sample confirm     # needs xlrd==2.0.2
python3 -I experiments/phase_response.py "$D" --sample birth
python3 -I experiments/phase_response.py "$D" --sample dev --power
python3 -I experiments/phase_response.py "$D" --sample dev --placebo     # post hoc
python3 -I experiments/phase_response.py "$D" --sample dev --contrast    # post hoc
python3 -I experiments/phase_response_check.py "$D"
```

`--details` prints one `cue` line per observed cue: date, recording, B row (one-based with header), role, P and T in seconds, phase and r. Python 3.12.10, standard library plus xlrd for S04.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
