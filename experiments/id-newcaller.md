# Shape distance fails to outperform duration for missing templates

[Plan e0e895e35](id-newcaller-plan.md) · [Code](id_newcaller.py) · [Coverage](id-newcaller-coverage.csv) · [Query scores](id-newcaller-queries.csv) · [ID pairs](id-newcaller-pairs.csv) · [AUC and omissions](id-newcaller-summary.csv)

Only **75 of 1,066** missing-template queries can be compared with
an enrolled name on the same date in the same competitive gallery.
Nine mixed cells on seven dates have 205 enrolled queries and 11
distinct ordered ID pairs. The missing-template AUC is the chance
that a missing query gets a larger distance than an enrolled one,
giving ties half credit. The primary score divides nearest distance
by half that template's nearest-rival separation.

| Missing label | Dates | Missing / enrolled calls | Shape by date | Duration by date | Shape by pair | Duration by pair |
|---|---:|---:|---:|---:|---:|---:|
| All | 7 | 75 / 205 | .604 | .626 | .543 | .558 |
| First recorded S01 day | 3 | 63 / 100 | .571 | .570 | .659 | .639 |
| Earlier in another cell | 4 | 12 / 105 | .628 | .669 | .476 | .512 |

The primary comparison fails under both balanced weights.
Dropping May 3, 2008 reduces shape AUC by ID pair to .458 overall
and .394 on first dates. Omitting ID 5979 reduces the overall
pair score to .443. Raw nearest distances give shape .618 vs
duration .608 by date and .570 vs .534 by pair. This secondary
choice changes the ordering without establishing a stable lead.

## Why pooling looks better

All 1,946 cross-name call combinations give shape .721 vs duration
.425. A single S 5R1 cell on April 1, 2015 contributes 756 of them.
That pair (5726 versus 5759) scores .914 vs .304, while 7I on the
same date scores zero vs one from just two comparisons. Individual
combinations reuse calls. Equal dates balance eligible pairs within
cell then cells within date. Equal ID pairs balance cells within
date then dates within pair.

Of 2,676 named [S01](../SOURCES.md#s01-dominica-dialogues) queries,
1,943 have two or more earlier candidates. One S 8I query on
April 7, 2015 has coincident duration templates and no missing
counterpart. Its exclusion leaves all mixed cells intact. Of 417
competitive first-date calls only 63 have enrolled counterparts.
Of 119 other competitive missing calls only 12 do. In particular
the 5586 series on March 2, 2015 supplies no mixed comparison.
An ID absent in the supplied unit/type/count gallery can be known
elsewhere. This exercise cannot infer a new animal, physical caller
or behavior from Gero and colleagues' catalogue labels.

[Historical variability](id-newscatter.md) requires at least three reference days for the nearest candidate. Only 43 of 1,066 missing-template calls have that support and just one has an eligible comparison in its cell. No first appearance remains comparable.

[Removing the unit restriction](id-newglobal.md) extends coverage to 109 missing-template calls on 13 dates. Among calls from IDs on their first recorded date only 84 of 793 qualify, and the normalized shape score gives an AUC of 0.491 by date.

[A chronological rejection test](id-newreject.md) compares raw and relative distance against their medians on previously observed returns. On 2,131 queries with comparable support, adding the raw cutoff to #2333 removes two wrong names and two correct names. Neither cutoff improves the late decisions on common support.

## Replay

From the repository root use Python 3.11 and `../inputs/S01/DominicaCodas.csv` from Sharma et al. and the Dominica Sperm Whale Project ([S01](../SOURCES.md#s01-dominica-dialogues)). The script verifies the input checksum.

Run `python3 -IB experiments/id_newcaller.py ../inputs`.
