# T-1779 · Complement-rhythm result

**The frozen contrast code failed.** Exchanging the previous coda's longest and shortest gaps did not predict the next coda. On seven reused S01 dates the equal-date combined contrast was **−0.038494982**; all three required component gains were negative. The exact date sign-flip p-value was 1.0.

- Owner: @siriusfreak · [PR #1779](https://github.com/DenisSergeevitch/whales2human/pull/1779)
- [Frozen plan](complement-rhythm-plan.md), commit `3a089e0b98`, before any complement score
- Scorer committed in `b0c93a8989` after a gate of 205 exchanges and before reading outcomes
- Parent control: [T-1775](https://github.com/DenisSergeevitch/whales2human/pull/1775), which tested time reversal rather than rank inversion
- Reused exploratory annotations, not independent biological replication

## Commands

Raw inputs remain outside Git. The exact pinned downloads are:

```sh
curl -fsSL https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o /tmp/complement/S01.csv
curl -fsSL https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o /tmp/complement/S19A.csv
python3 -I experiments/complement_rhythm.py --self-test
python3 -I experiments/complement_rhythm.py --s01 /tmp/complement/S01.csv --gate
python3 -I experiments/complement_rhythm.py --s01 /tmp/complement/S01.csv \
  --s19a /tmp/complement/S19A.csv --rows /tmp/complement/rows.csv
```

Expected SHA-256s are `1856c8bf…15da2` for S01 and `17b37605…69856` for S19A. The first full command stopped on an S19A row whose click count exceeded the available ICI columns; the parser was changed only to abstain on that malformed row (`KeyError`), and the complete command was rerun. No selection threshold or outcome formula changed.

## Main result

Errors are mean squared differences of normalized cumulative click positions; lower is better. `E_C` is the proposed complement. `E_D` averages equally complemented decoys from the same recording and role.

| Date | Exchanges | E_C | E_F forward | E_R reverse | E_H history | E_D decoys | Combined |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 5 | 0.002176 | 0.006786 | 0.002702 | 0.001397 | 0.001424 | +0.001027 |
| 2014-04-24 | 9 | 0.082757 | 0.000373 | 0.083579 | 0.000074 | 0.079319 | −0.056168 |
| 2014-04-29 | 1 | 0.084589 | 0.002402 | 0.084589 | 0.000062 | 0.080346 | −0.056986 |
| 2015-03-02 | 85 | 0.061756 | 0.004076 | 0.063289 | 0.002071 | 0.059770 | −0.039784 |
| 2015-03-19 | 18 | 0.062207 | 0.002183 | 0.062476 | 0.000995 | 0.056155 | −0.042429 |
| 2015-03-26 | 58 | 0.059839 | 0.004411 | 0.059605 | 0.002176 | 0.053177 | −0.039917 |
| 2015-03-31 | 29 | 0.053481 | 0.001879 | 0.056582 | 0.000302 | 0.052640 | −0.035207 |
| **Equal date** | **205** | **0.058115** | **0.003159** | **0.058975** | **0.001011** | **0.054690** | **−0.038495** |

The component contrasts are forward − complement **−0.054956**, history − complement **−0.057104**, and decoys − complement **−0.003425**. Complement also loses to reverse. Six of seven dates have negative combined contrast. The only positive date has five exchanges and still favors history and decoys over complement.

Every leave-one-date-out value is negative: **−0.045082, −0.035549, −0.035413, −0.038280, −0.037839, −0.038258, −0.039043**. Thus no single date creates the failure. The largest group is 85 exchanges on 2015-03-02; removing it leaves combined −0.038280.

## Eligibility and transfer

S01 supplied 2,491 selected-tag rows and 2,359 valid codas. Scored exchanges by date were **5, 9, 1, 85, 18, 58, 29 = 205**. Exclusions were printed for delay, intervening codas, duplicate B, missing/old history, indistinguishable forward/complement shapes and too few decoys. One date has one exchange; equal-date weighting prevents it from dominating the total but does not make it an independent encounter estimate.

The full S19A 2016-04-12 table supplied **312** eligible exchanges on one date. Its equal-date errors were E_C 0.044390, E_F 0.004527, E_R 0.045292, E_H 0.002395 and E_D 0.042420; combined **−0.027942**. This is a negative sensitivity panel, not transfer: the plan requires at least two dates, and S19A also reuses annotation decisions and overlapping encounters.

## Interpretation and limits

The data strongly prefer B's own previous coda. Forward A is second. Rank inversion is slightly worse than time reversal and worse than matched decoy inversions. The result rejects this exact longest-to-shortest contrast rule; it does not reject every possible complementary rhythm or prove that whales cannot use contrast.

Roles, callers, reception, echoes and annotation completeness are not independently verified. Repeated exchanges on one recording are correlated. S01 and S19A have been extensively examined, so even a positive result would have required untouched encounters. No hearing, intention, grammar or translation is inferred.

The synthetic self-test verifies exact planted-complement recovery, preservation of sorted gaps and separation from forward/history/decoys. An independent second implementation checked the primary rows and aggregates; see the theory page for its final agreement.
