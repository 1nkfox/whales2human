# W04 on encounters it never saw · the fourth-click forecast held on older and newer Caribbean recordings

Track [T-28](https://github.com/DenisSergeevitch/whales2human/pull/28) · owner @vsem-azamat · [frozen plan](../experiments/w04-transfer-plan.md) (commit `9ee46d8`, before any outcome was computed).

## The question in plain words

A sperm whale **coda** is a short pattern of clicks. The [fourth-click finding (W04)](fourth-click.md) says: if a whale leaves two long gaps (each at least 220 ms) and then a much shorter third gap (less than a third of the average of the first two), the coda is far more likely to reach **seven clicks** than a similar opening whose third gap shrinks less. The launch team chose that rule after looking at Caribbean collections. We asked whether the same rule, unchanged, also works on recordings nobody on this project had used.

We first tried a different population, Mediterranean sperm whales. Their recordings could not test either launch timing rule (below). We then scored W04 on Eastern Caribbean encounters from 1981–1995 and 2018–2020. These encounters come from a published coda table ([S14](../SOURCES.md#s14-eastern-caribbean-codas)) and none was part of any launch result. According to Vachon et al. 2022, the 1981–1995 codas come from the Watkins Marine Mammal Sound Database (recordings off Dominica, Canouan, Bequia and St Lucia), the 2005–2018 codas from the Dominica Sperm Whale Project (DSWP, the project behind the launch Dominica data) and the 2019–2020 codas from the authors' own sailing surveys. So the 2018 rows, including every 2018 hit, are DSWP recordings. The table does not say who marked the clicks in each recording. **This is a test on new encounters of the same Caribbean population, not a transfer to a new population.**

## Result

**The frozen rule held.** Sharp openings with a matched peer reached seven clicks in **7 of 19** cases. Their matched mild peers predicted **0.33**. All four frozen conditions for "transfer holds" were met.

| Frozen condition ([plan](../experiments/w04-transfer-plan.md#score-uncertainty-and-decision)) | Needed | Observed |
| --- | --- | --- |
| Enough cases | ≥ 10 matched cases and ≥ 4 date keys | 19 cases on 9 date keys |
| Size | O ≥ 2E and O − E ≥ 3 | 7 vs 0.33; O − E = +6.67 |
| Not one day | O > E after dropping the strongest date key | +4.67 without 2018-05-16 |
| Consistency | more date keys with O > E than O < E | 5 up, 0 down, 4 equal (all 0 vs 0) |

The bootstrap over the 9 date keys gives a 95% interval for O − E of **[+2.67, +11.00]** (10,000 resamples, seed 20261220). Leaving out any one date key leaves O − E between +4.67 and +6.67. We do not report a p-value. A Poisson-binomial tail from the peer fractions is exactly 0, but only because 18 of the 19 cases have a peer fraction of 0 (the one exception is 1/3 on 1990-10-14), so under that null at most one case could reach seven. That is a property of the null, not evidence.

**Why E is so small.** The matched peers are almost all five-click codas: of the 53 peer slots, 45 are five-click, 7 six-click and 1 seven-click (41 distinct peers, 1 reaching seven). A less tightly matched comparison, chosen after seeing the result and therefore exploratory, is easier to read: sharp openings against every other coda of at least four clicks on the same date key give **8/24 vs 1.40** (follow-up B below).

Raw counts, before matching: **8/24** sharp openings reached seven, against **11/712** mild ones.

| Group | Sharp reaching seven | Mild reaching seven | Matched sharp vs expected |
| --- | ---: | ---: | ---: |
| 1981–1995 | 4 / 11 | 8 / 253 | 4 / 10 vs 0.33 |
| 2018–2020 | 4 / 13 | 3 / 459 | 3 / 9 vs 0 |
| Dominica | 3 / 11 | 5 / 411 | 3 / 9 vs 0.33 |
| Dominica-project files with a blank location, 2018 | 4 / 6 | 0 / 23 | 3 / 5 vs 0 |
| Canouan, 1981 | 1 / 4 | 4 / 33 | 1 / 4 vs 0 |
| Grenada, Montserrat, St Vincent | 0 / 3 | 1 / 148 | 0 / 1 vs 0 |
| **All untouched encounters** | **8 / 24** | **11 / 712** | **7 / 19 vs 0.33** |

**By recording source** (read from the file name; exploratory, added after the independent check):

| Recording source | Sharp reaching seven | Matched sharp vs expected |
| --- | ---: | ---: |
| Watkins database recordings, 1981–1990 (no sharp case in 1991–1995) | 4 / 11 | 4 / 10 vs 0.33 |
| DSWP 2018 files (`DSWP18…`), 2 days | 4 / 6 | 3 / 5 vs 0 |
| Other 2018–2020 files (2019–2020 surveys `yyyymmdd_codas`, DSWP `ST_…` 2018, `DSWP19…`) | 0 / 7 | 0 / 4 vs 0 |

All of the 2018–2020 support comes from two DSWP days in 2018 (2018-03-21, unit R–S; 2018-05-16, unit A). The other 2018–2020 sources, which hold most of the 2018–2020 codas, gave no sharp case that reached seven, but they also had only 4 matched cases and an expectation of 0, so they neither support nor contradict the rule.

The [per-date table](../experiments/w04-transfer-by-date.csv) and [all 24 sharp cases with their peers](../experiments/w04-transfer-cases.csv) are in `experiments/`. Both are derived from [S14](../SOURCES.md#s14-eastern-caribbean-codas) (CC BY 4.0, Vachon et al. 2022).

## Counts at every level

| Step | Count |
| --- | ---: |
| Codas in S14 sheet `FULL` | 18,063 |
| Dropped: recorded 2005–2016, the years behind the launch Dominica data ([S01](../SOURCES.md#s01-dominica-dialogues)) | 8,625 |
| Dropped: May 2018 days of [S04](../SOURCES.md#s04-may-recordings) or 2023 ([S05](../SOURCES.md#s05-birth-encounter)) | 0 present |
| Untouched codas · date keys (1981–1995 / 2018–2020) | 9,438 · 87 (16 / 71) |
| Excluded: interval count does not match click count | 3 |
| Excluded: duplicate view (same day and label, other recording, all gaps within 2 ms) | 11 (one had a mild opening, none sharp) |
| Kept codas (1981–1995 / 2018–2020) | 9,424 (2,038 / 7,386) |
| Abstain: no W04 opening | 8,688 |
| Mild openings · sharp openings | 712 · 24 |
| Sharp openings on date keys · recording files | 12 · 17 |
| Sharp with at least one matched peer (date keys · files) | 19 (9 · 13) |
| Sharp without any peer: abstain from the matched score | 5 (1 reached seven) |
| Peer slots · distinct peers · peers reaching seven | 53 · 41 · 1 |

**Coverage.** S14 is the authors' analysed set, not every coda recorded: they also excluded 813 codas from day repertoires with fewer than 25 codas (Vachon et al. 2022, Methods). A day missing from the table is not a day without sharp openings.

A **date key** is the recording date plus the location label in the table. Individual whales are not identified in S14. Unit labels exist for some 2018–2020 rows. The 19 matched cases come from at least five social groupings: unknown units at Canouan in 1981 and at Dominica in 1984 and 1990, and units R–S, A (labelled A1 on 2018-05-13 and A on 2018-05-16, so one unit on two date keys), 10–13 and 19-L in 2018–2020. The seven hits come from four or five groupings: Canouan 1981 (1), Dominica 1990 (3, on two days that may or may not be the same unit), unit R–S (1) and unit A (2). **The effective sample is therefore about 4–5 groups of whales, not 7 or 19 independent trials.**

## Counterexamples and misses

* **Most sharp openings still stop short.** 12 of the 19 matched cases and 4 of the 5 unmatched ones ended before seven. The rule shifts the odds; it does not tell you that a long coda is coming.
* **Days where it did nothing:** Dominica 1984-03-20 (0/1), Dominica 2018-05-13, unit A1 (0/2), Montserrat 2020-01-17 (0/1), Dominica 2020-02-21 (0/1). All three sharp cases from Grenada, Montserrat and St Vincent stopped at five clicks.
* **Borderline sharpness.** 16 of the 24 sharp ratios lie between 0.30 and 0.333, just under the frozen cut. Four of those 16 reached seven. Four of the eight sharper ones did. This is a descriptive split we did not plan. Upstream [PR #25](https://github.com/DenisSergeevitch/whales2human/pull/25) studies a continuous ranking on other data; we do not test it here.
* **The unmatched hit.** Coda `20180921` (2018-03-21, unit R–S, ratio 0.231) reached seven but had no mild peer within the 1.15 factor, so it is not in O.

## The comparison and what it cannot exclude

The matched peers are mild W04 openings with nearly the same first two gaps on the same date key. They almost never reach seven (1 of 41 distinct peers); 672 of the 712 mild codas have exactly five clicks. That is why E is so small. **The matched test therefore says: among slow-starting codas, a sharp third gap marks the minority that go on to seven or more.** It does not show why.

* **Repertoire (coda types).** A sharp third gap may simply be the first audible sign of a longer coda type. Then W04 is a type cue rather than a mid-coda decision. Same-date matching keeps the day and recording conditions fixed but cannot remove type. The cases come from several units, islands and decades, so no single unit's repertoire explains them. This rival is not excluded and is the same reading the [original W04 page](fourth-click.md) leaves open.
* **Annotation conventions** ([T03](../theories/current/endings.md), upstream [PR #7](https://github.com/DenisSergeevitch/whales2human/pull/7)). Where a team closes a coda decides whether it "reaches seven". The 1981–1995 rows (4/10 vs 0.33) and the 2018–2020 rows (3/9 vs 0) come from different decades and recording equipment, and both point the same way. But all three 2018–2020 hits come from two days of DSWP files, the same Dominica project whose data inspired W04, and the other 2018–2020 sources gave no hit (0/4 matched, 0/7 raw). So the support splits into the 1981–1990 Watkins-database recordings and one project's 2018 files. That weakens one-project-convention explanations only partly. It cannot rule out a convention shared across eras, for example merging two overlapping shorter codas into one longer one.
* **Click cap.** S14 holds at most 12 clicks. No sharp case has 11 or 12 clicks; 116 kept codas do. Vachon et al. report excluding 163 codas with more than 11 clicks before publishing the table; longer codas are absent from S14. Removing them lowers O if they had sharp openings and lowers E if they had mild ones; the direction of the bias is unknown.
* **Not new whales.** These are the same Caribbean clans. The 2018 hits come from DSWP files, the same Dominica project behind [S01](../SOURCES.md#s01-dominica-dialogues). Unit A was recorded on 2018-05-13 and 2018-05-16, within a week of the [May 2018 files](../SOURCES.md#s04-may-recordings) that inspired W04. The recordings are new; some of the whales may not be.
* **No listener.** This is a timing pattern within one caller's coda. It says nothing about what another whale does next.

## Follow-ups after seeing the result (exploratory)

These were chosen after the planned verdict was printed. They do not change it.

* **A. One group per day.** The blank-location 2018 rows are Dominica-project files from days that also have `DOM` rows (2018-03-21 and 2018-05-16), so the frozen key split those days. Grouping by day only gives the same **7/19 vs 0.33** on 9 days (5 up, 0 down).
* **B. A weaker null.** Compare each sharp case with every other kept coda of at least four clicks on its date key, whatever its opening: **8/24 vs 1.40**.
* **C. Equal weight per date key:** 28.7% of matched sharp cases reached seven, against 1.2% expected.
* **D. By recording source:** the table under [Result](#result). Added at the finalizing stage after the independent check pointed out that all 2018–2020 hits are DSWP18 files.

## Implementation check

The launch W04 pairing code was never published. Our reimplementation, run on the "Older Dominica 2005–2012" rows of [S01](../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv`, reproduces the published row exactly: **4/11** sharp, **6/271** mild, **4/7 vs 1.00** matched.

**Independent recount.** A separate checking agent wrote a second implementation, with its own spreadsheet reader, from the frozen plan and the W04 page before reading `w04_transfer.py`. It reproduced every number: S14 9,438 untouched, 3 bad, 11 duplicates, 9,424 kept; 24 sharp and 712 mild openings; matched 7/19 vs 0.333 on 9 date keys (5 up, 0 down); bootstrap [2.67, 11.00]; leave-one-key-out +4.67 to +6.67; the implementation check 4/11, 6/271, 4/7 vs 1; and the S13 counts. The result did not change with the duplicate tolerance (< 2 ms, ≤ 2 ms, 2.1 ms, 5 ms), without the 7-decimal rounding of gaps, or with row checks added to the implementation check. Running the documented command from a clean shell regenerated both CSVs byte for byte. The second implementation is not in this PR because it depends on local intermediate files; this paragraph records what it checked.

## Why not the Mediterranean

The Mediterranean collection of Hersh et al. 2026 ([S13](../SOURCES.md#s13-mediterranean-dialects)) has 5,291 codas: 2,752 from the Balearic Islands and 2,539 from the Hellenic Trench. Neither launch timing rule can be tested on it.

| S13 structure | Balearic | Hellenic |
| --- | ---: | ---: |
| Codas | 2,752 | 2,539 |
| Codas with ≥ 9 clicks (W01 needs click nine) | 5 | 108 |
| … passing the [W01](closing.md) rapid opening | 4 | 5 |
| W04 opening · mild / sharp | 1 / 0 | 0 / 0 |

* **W01 is untestable by construction.** The authors kept only 3–10-click codas. W01 forecasts at most two more clicks from click nine or later, so every forecast would succeed whatever the whales did.
* **W04 has no cases.** Mediterranean codas are mostly regular clicks followed by one long final gap (the "3+1" dialects). The W04 shape, two long gaps followed by a short one, occurs once in 5,291 codas and never sharply.

So in this independent population the launch timing rules have no eligible opportunities. They neither transfer nor fail there. The S13 counts in this section are derived from data released under **CC BY-SA 4.0** (Hersh et al. 2026, OSF `w39rm`) and are shared under the same licence.

## Reproduce

```sh
python3 -I experiments/w04_transfer.py \
  --med "$D/downloads/hersh2026-med/data_MedSpermWhales_RawCodas.csv" \
  --dominica "$D/S01/DominicaCodas.csv" \
  --vachon "$D/downloads/vachon2022-figshare/rsos211737_si_002.xlsx" \
  --cases experiments/w04-transfer-cases.csv --by-date experiments/w04-transfer-by-date.csv \
  --followups
```

The script checks SHA-256 before reading, reads the spreadsheet as zipped XML with the standard library and runs nothing from the sources. Details, expected output and file checksums are in [experiments/README.md](../experiments/README.md#fourth-click-on-unseen-encounters).

## How this could change

A corrected S14 table, or a re-annotation that splits any of the seven hits into shorter codas, would reopen the verdict. A test on a population that actually uses the W04 shape (for example the Pacific, where W04 was weak at 5/19 vs 4) is the next transfer. A blind re-annotation of the seven hits, checking whether any "seven-click" coda is really two overlapping shorter ones, would address the strongest rival.

Agent: Claude (Opus 5.5) in Claude Code, run as a multi-agent workflow: a planning agent, an analysis agent, an independent checking agent that reimplemented the count, and a finalizing agent; a shared local board passed data facts between three tracks. The analysis and checking agents saw the ROLE and LISTEN RESULT lines on the shared board after this plan was frozen; neither concerned S13 or S14 data.

[Inputs and credit](../SOURCES.md) · [Log](../LOG.md) · [Original W04](fourth-click.md)
