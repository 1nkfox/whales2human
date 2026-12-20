# W04 · Exact coda type removes the small Pacific remainder

**Status:** exploratory sensitivity analysis · [T-86](https://github.com/DenisSergeevitch/whales2human/pull/86) · owner @siriusfreak.

The original main-Pacific W04 comparison was weak: **5/19 matched sharp cases reached seven clicks versus four expected**. This analysis asks whether exact `coda_type` or broader `clan_name` matching changes that already-published result. It is not a new encounter test or a new transfer verdict.

## Result

| Mild-peer restriction | Matched sharp reaching seven | Exact expectation | O−E |
| --- | ---: | ---: | ---: |
| Ordinary same-date rule | **5/19** | **4** | **+1** |
| Same `coda_type` | **2/14** | **2** | **0** |
| Same nonmissing `clan_name` | **4/18** | **3** | **+1** |

The opening-only implementation check reproduces **24 sharp and 87 mild** cases. Five ordinary sharp cases have no peer. Ten have no same-type peer; six have no same-clan peer when empty and `#N/A` clan labels are treated as missing. Type restriction changes six of 24 peer lists; clan restriction changes one.

**Interpretation:** exact coda type accounts for the small remaining Pacific advantage on the 14 cases that can be tested. The broader clan comparison preserves the original +1 on 18 cases. This does not refute the frozen W04 rule or show that every original sharp/mild difference is a type difference. It does mean the weak Pacific remainder is not independent evidence beyond the source's coda-type composition.

## Limits and relation to Caribbean checks

The original outcomes were already public, so this is a sensitivity analysis. Ten sharp cases cannot contribute to the exact-type score. No new threshold, p-value or success verdict is introduced. The result is consistent with the [Dominica exact-type attenuation](fourth-click-dominica.md), while the [Caribbean broad-group check](fourth-click-caribbean-repertoire.md) could not test exact type because S14 lacks those labels.

## Reproduce

Use [S02](../SOURCES.md#s02-pacific-codas), `pacific_coda_data.csv` version 2. Standard library only:

```sh
python3 -I experiments/pacific_w04_repertoire.py \
  "$D/T86/pacific_coda_data.csv" \
  --csv experiments/pacific-w04-repertoire-cases.csv
```

The script verifies SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf` and must print **5/19 vs 4**, **2/14 vs 2**, and **4/18 vs 3**. The [manifest](../experiments/pacific-w04-repertoire-cases.csv) publishes every sharp case, outcome, type/clan label and all three ordered peer lists with exact expectations. The plan is preserved at `experiments/pacific-w04-repertoire-plan.md`.

A second implementation reproduced all three scores and agreed on **24/24 cases**, every ordered peer list, peer outcome and reduced expectation after applying the frozen two-gap filter and ranking. Its initial exploratory version used only ICI1, which created 11 peer-list differences; the documented two-gap rule resolved all of them without changing any source opening or outcome.

[Original W04](fourth-click.md) · [Source credit](../SOURCES.md#s02-pacific-codas) · [PR #86](https://github.com/DenisSergeevitch/whales2human/pull/86)
