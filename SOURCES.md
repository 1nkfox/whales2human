# Sources and researcher credits

This is the ledger for the work published here. The original researchers collected or released the data. The predictions, selection rules, comparisons and mistakes in this repository belong to the reanalysis. A source credit implies no endorsement.

**Every PR updates the [use log](#use-log)**, including replications, negative findings, corrections and documentation changes. Cite the source IDs in the experiment log and link to individual entries in the report. When citing a result elsewhere, cite the original data team and paper alongside the relevant version of this project.

## Use log

| Date | Owner and PR | Work | Sources and use |
| --- | --- | --- | --- |
| 2026-12-20 | @DenisSergeevitch · launch | [W01](discoveries/closing.md), [F03](theories/failed/one-click-left.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter) · Inter-click intervals for the ending rules |
| 2026-12-20 | @DenisSergeevitch · launch | [W02](discoveries/dive.md), [F02](theories/failed/descent-command.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Roles, onset times, depth and pitch |
| 2026-12-20 | @DenisSergeevitch · launch | [F04](theories/failed/dive-state.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Archived development and holdout comparison of coda type with dive state |
| 2026-12-20 | @DenisSergeevitch · launch | [W03](discoveries/paired-starts.md) | [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings) · Paired starts, May audio reassignment |
| 2026-12-20 | @DenisSergeevitch · launch | [W04](discoveries/fourth-click.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter), [S07](#s07-wham-clips) · Openings, lengths and an overlapping call correction |
| 2026-12-20 | @DenisSergeevitch · launch | [F01](theories/failed/rapid-invitation.md) | [S08](#s08-hawaiian-array), [S09](#s09-whalesonic), [S10](#s10-crow-study) · Field audio and methodological inspiration |
| 2026-12-20 | @DenisSergeevitch · launch | [Current theories](theories/current/) and [README](README.md) | S01–S10 as linked above, [S11](#s11-cover) for artwork |
| 2026-12-20 | @DenisSergeevitch · direct maintainer update | [Agent instructions and cover](LOG.md#contributions) | [S11](#s11-cover) · Restored the illustration for high-density displays. [S12](#s12-autoresearch) · Adapted the research loop for agents. No new whale data. |
| 2026-12-20 | @vicistomin · [#54](https://github.com/DenisSergeevitch/whales2human/pull/54) | [T-54 input checks](experiments/README.md#check-input-versions) | Verified all 44 launch files from [S01](#s01-dominica-dialogues)–[S06](#s06-depth-and-posture). Replayed W01/F03 and W02, checked [S02](#s02-pacific-codas) and [S03](#s03-galapagos-codas) date fields and reran W03/W04 summaries. Documented [overlap](#which-recordings-overlap) from existing credits and reports. No new recordings or relabelling. |

For a new entry use the date, owner, linked PR number, experiment ID, linked source IDs and exact use. Record new inputs, reuse and corrected credit explicitly. For a change that uses no research source, state what changed and write “No new data or external material.” A proposal distinguishes planned sources from those already used.

## Which recordings overlap

Use the [version checks](experiments/README.md#check-input-versions) to identify files. Use the field encounter, timestamps and source history to decide which observations belong together. This table describes the launch release. Consult the [use log](#use-log) for subsequent analyses.

| Sources | Launch files in the manifest | What to keep together |
| --- | ---: | --- |
| [S01](#s01-dominica-dialogues) and [S06](#s06-depth-and-posture) | 2 CSVs and 12 tag files | Aligned dialogue and sensor measurements describe the same events. Keep all views of a date together. The 12 W02 tag files cover the [seven development dates](experiments/README.md#which-recordings-count). The six later dates were already scored in [F04](theories/failed/dive-state.md). |
| [S02](#s02-pacific-codas) and [S03](#s03-galapagos-codas) | 1 CSV each | Both include Galápagos recordings. Their recorded years are disjoint in these releases (1978–2017 vs 2023). This does not establish different individuals. See the date exceptions below. |
| [S04](#s04-may-recordings) | 27 workbooks | Two dates, 20 and 23 May 2018. Keep tags and excerpts from each date together. The [worksheet list](experiments/README.md#other-recordings) omits three overlapping views. The [W03](discoveries/paired-starts.md) reassignment of sw140b 27 uses the same recording. |
| [S05](#s05-birth-encounter) | 1 CSV | All 17 segments on 8 July 2023 represent one encounter. |
| [S07](#s07-wham-clips) | No audio | [W04](discoveries/fourth-click.md#how-the-conclusion-could-change) used clip `1301.wav` to reconstruct S01 dialogue row 110. Keep both versions of this call in the same split. |
| [S08](#s08-hawaiian-array) and [S09](#s09-whalesonic) | No audio | Group S08 channels and minutes by field encounter. Multiple S09 buoys received the same event in the [Norway example](theories/failed/rapid-invitation.md#norway). |

[S10](#s10-crow-study), [S11](#s11-cover) and [S12](#s12-autoresearch) credit the inspiration, illustration and workflow. They supply no whale observations.

**Pacific date exceptions.** Counting the header as row 1 in [S02 version 2](#s02-pacific-codas), rows 21927–21962 have only `1992` in `date`. Row 19264 has `date=1986-06-03` and `year=1987`. None of these 37 rows met the [W01 opening rule](discoveries/closing.md#try-it-by-ear-or-by-hand). Preserve the source values. For new date-based splits, explain how you handle these uncertainties before scoring.

## S01 Dominica dialogues

**Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas**, with Project CETI and the Dominica Sperm Whale Project. [Contextual and combinatorial structure in sperm whale vocalisations](https://doi.org/10.1038/s41467-024-47221-8), *Nature Communications* (2024). [Versioned repository](https://github.com/Project-CETI/sw-combinatoriality/tree/7228c8eed2cc27ddd23b74c51aeccec9d762389e).

- [sperm-whale-dialogues.csv](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) supplies timing, deployment and local role labels. SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
- [DominicaCodas.csv](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv) supplies the older 2005–2012 subset in W04. SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`.
- The paper carries CC BY 4.0. We found no standalone license in this code repository at that revision. We link to its files and do not bundle them. The replay scripts use the seven development dates in [the methods](experiments/README.md#which-recordings-count). F04 preserves the original one-time score on six later dates.

## S02 Pacific codas

**Taylor A. Hersh, Shane Gero, Luke Rendell, Maurício Cantor, Lindy Weilgart and colleagues**, including the Pacific field and archive teams credited in [Evidence from sperm whale clans of symbolic marking in non-human cultures](https://doi.org/10.1073/pnas.2201692119), *PNAS* (2022). See the [complete author and contributor list](https://pmc.ncbi.nlm.nih.gov/articles/PMC9478646/).

[OSF project](https://osf.io/ae6pd/) · [Pacific table, version 2](https://osf.io/download/9hwmj/?version=2) · [Data dictionary and correction](https://osf.io/download/2jhd4/). We use the intervals for all eligible rows in `pacific_coda_data.csv`, including longer sequences outside the paper's main classification. SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. The archive's November 2022 correction concerns duration. We sum the intervals ourselves. No separate dataset license was apparent in the project metadata. Retrieve from OSF.

## S03 Galapagos codas

**Gašper Beguš**, depositor of [Spectral properties of sperm whale coda vowels off Galápagos Islands, Ecuador](https://osf.io/xbaur/) (2026). [CSV](https://osf.io/download/tgn2u/) named `codasp.galapagos.20260423.csv`. We use dates and intervals only, independently of the vowel categories. SHA-256 `7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d`. No separate dataset license was apparent in the project metadata. Retrieve from OSF. The archive is separate from S02, which itself contains some Galápagos recordings.

## S04 May recordings

**Guy Gubnitsky, Yaly Mevorach, Shane Gero, David F. Gruber and Roee Diamant**. [Automatic detection and annotation of eastern Caribbean sperm whale codas](https://doi.org/10.1038/s41598-025-97009-z), *Scientific Reports* (2025). [Annotation worksheets](https://drive.google.com/drive/folders/18QCPA8cVxPD4j2qKmZoVAfSkJGHuSi5K) and [audio](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE).

May 20 and 23, 2018. [Input inventory](experiments/README.md#other-recordings) identifies the first worksheet of each selected file. W03 uses an acoustic reassessment of `sw140b_Coda_27`. We preserve the distinction between the recording and its original labels. Use the source terms for the public folders. No audio or spreadsheets are included here.

## S05 Birth encounter

**Yaniv Aluma, Zethra Baron, Ricardo Barrett, Courtney Baumgartner, Gašper Beguš and colleagues**, Project CETI, the Dominica Sperm Whale Project and the University of Haifa annotation team. [Description of a collaborative sperm whale birth and shifts in coda vocal styles during key events](https://doi.org/10.1038/s41598-025-27438-3), *Scientific Reports*. [Full credits and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022504/).

The [Haifa annotation CSV](https://drive.google.com/file/d/15y5Yt0IKtH9wzFNWkyzNdDUnhp-a62Kn/view) corresponds to the first supplementary workbook. The 17 segments represent one encounter on 8 July 2023. SHA-256 `a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7`. The paper has a CC BY-NC-ND 4.0 notice. We link to the source files and report aggregate calculations.

## S06 Depth and posture

**Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen**. [The active space of sperm whale codas](https://doi.org/10.1242/jeb.246442), *Journal of Experimental Biology* (2024). [Mendeley Data, version 2](https://doi.org/10.17632/msvscjgtfp.2), 6 February 2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We aligned 10 Hz pressure and orientation measurements with S01. We filtered depth, estimated earlier descent speed and coded future shallow visits. [Dive decisions](experiments/dive-events.csv) are our derived classifications. No original sensor traces are included. The [replay instructions](experiments/README.md#dive-forecasts) identify the files and processing.

## S07 WhAM clips

**Orr Paradise, Pranav Muralikrishnan, Liangyuan Chen, Hugo Flores García, Bryan Pardo, Roee Diamant, David F. Gruber, Shane Gero and Shafi Goldwasser**. [WhAM](https://arxiv.org/abs/2512.02206), NeurIPS 2025. Audio collected by the [Dominica Sperm Whale Project](https://www.thespermwhaleproject.org/). [DSWP dataset](https://huggingface.co/datasets/orrp/DSWP), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). W04 uses our reassignment of a quieter, overlapping series in stereo clip `1301.wav`. No sound is redistributed.

## S08 Hawaiian array

**NOAA Pacific Islands Fisheries Science Center**. [Hawaiian Islands Cetacean and Ecosystem Assessment Survey 2017, towed array data](https://doi.org/10.25921/e12p-gj65), edited and annotated for the 2022 DCLDE workshop in Oʻahu. [Dataset, citation and detection records](https://www.soest.hawaii.edu/ore/dclde/dataset/). F01 uses six-channel recordings from field encounters 121, 196, 264 and 266. [Sample times](theories/failed/rapid-invitation.md#hawaii). Follow the archive's attribution and reuse guidance. We report counts only.

## S09 WhaleSonic

**Jörg Rychen, Arvid Berg, Jerome Cohen, Isabel Driscoll, Alexander Eckerle, Valeria Falletta, Olga Filatova, Lena Gies, Pascale Hatt, Adrian Hiss, Franziska Krimmer, Corinna Lorenz, Joseph Mine, Charlotte Mommsen, Florian Schmidt, Rik Ubaghs, Kaja Wierucka and Richard Hahnloser**. [WhaleSonic, hydrophone array recordings of cetaceans in northern Norway, 2023–2024](https://doi.org/10.3929/ethz-b-000722140), ETH Zurich (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). F01 compares relative arrivals measured from the 2 January 2024 18:18:30 UTC excerpt. The time differences and interpretation are ours.

## S10 Crow study

**Maddie Cusimano, Benjamin Hoffman, Carlos Guzón-García and colleagues**. [Repertoire-behavior mapping reveals signal functions in cooperatively breeding crows](https://sciety.org/articles/activity/10.64898/2026.04.02.715916), [preprint](https://doi.org/10.64898/2026.04.02.715916) (2026). The inspiration for F01 was pairing a vocal signal with an independently measured action. We designed the whale-specific rhythm test. No crow data, figures or code were used.

## S11 Cover

The maintainer supplied the original 2688 × 1376 illustration. We used OpenAI image generation to redraw the lettering and instrument display for clarity. The [updated cover](assets/sperm-whale-coda-2x.webp) is a lossless 1752 × 897 WebP displayed at up to 876 pixels wide. Its traces and labels are illustrative and play no role in the analysis.

## S12 Autoresearch

Udit Goenka, [Autoresearch v2.2.2](https://github.com/uditgoenka/autoresearch/tree/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch) (2026), [MIT license and copyright notice](.agents/skills/autoresearch/LICENSE). The [bundled skill](.agents/skills/autoresearch/SKILL.md) adapts the [Classic loop](https://github.com/uditgoenka/autoresearch/blob/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch/autoresearch.md) for whale communication research. It derives the study design from the repository, records failed predictions, checks independent encounters and prepares a single contribution. Only the research workflow is included. This is a method credit.

## Adding credit

Keep source IDs stable. Add the researchers or data stewards, title, year, persistent link, recording or table identifiers, revision or checksum, license or unresolved terms, and what you changed or measured. Link to the full author list when shortening it. Give separate credit for field collection, annotation, code and later reuse where appropriate. Log a correction in a new PR if attribution changes. The [project MIT license](LICENSE) applies to original project work and grants no new permission over third-party material.
