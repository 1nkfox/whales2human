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
| 2026-12-20 | [@vsem-azamat](https://github.com/vsem-azamat) · [#27](https://github.com/DenisSergeevitch/whales2human/pull/27) | [T-27](theories/current/role-from-voice.md) | [S01](#s01-dominica-dialogues) reused · `DominicaCodas.csv` at the same revision and SHA-256: `Date`, `CodaType`, `Unit` and `IDN` of the 2005–2010 and 2014–2016 rows for whale-level rarefied type counts (R20, R10), plus `nClicks` and `ICI1`–`ICI9` to flag 2014–2016 codas credited to two tag wearers. No rows are republished. [S15](#s15-gero-thesis), [S16](#s16-konrad-thesis) new · age class, sex and unit facts for 22 `IDN` values, fixed in the plan before scoring and cited by page and table. [S17](#s17-calf-repertoires) new · the published result this test reproduces on the same whales; no data from it were used. |

For a new entry use the date, owner, linked PR number, experiment ID, linked source IDs and exact use. Record new inputs, reuse and corrected credit explicitly. For a change that uses no research source, state what changed and write “No new data or external material.” A proposal distinguishes planned sources from those already used.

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

## S15 Gero thesis

**Shane Gero**. *On the dynamics of social relationships and vocal communication between individuals and social units of sperm whales*. PhD thesis, Department of Biology, Dalhousie University, Halifax (December 2012). [DalSpace handle 10222/15852](https://dal.scholaris.ca/handle/10222/15852). Field data from the [Dominica Sperm Whale Project](https://www.thespermwhaleproject.org/).

T-27 uses facts from the unit accounts on pp. 23–28 and 79–86: the name, social unit, sex and age class of the identified whales in units A, F, J, S and U, including which whales were calves or juveniles in 2005–2010 and which calves were born when. These facts are the `LABELS` table in [`role_from_voice.py`](experiments/role_from_voice.py), 22 numbers with name, unit and an immature or adult label. The thesis is copyright Shane Gero and distributed under the DalSpace non-exclusive distribution licence, with no open licence. We cite facts by page and do not reproduce its tables, figures or text.

## S16 Konrad thesis

**Christine M. Konrad**. *Kinship in sperm whale society: effects on association, alloparental care and vocalizations*. MSc thesis, Dalhousie University, Halifax (December 2017). [DalSpace handle 10222/73515](https://dal.scholaris.ca/handle/10222/73515).

T-27 uses facts that confirm the life stage and sex of Scar (5727) and Canopener (6058) and the mother–calf pairs of unit F: Table 3.1 (calves and their genetically determined mothers, p. 58), the section 3.4 discussion of allocare (about p. 70), which calls Canopener a juvenile female and Scar a juvenile male, and Table 4.5 (p. 89), which lists Scar as a male with mother Pinchy. The thesis is copyright Christine M. Konrad and distributed under the DalSpace non-exclusive distribution licence, with no open licence. We cite facts by table and do not reproduce the table.

## S17 Calf repertoires

**Shane Gero, Hal Whitehead and Luke Rendell**. [Individual, unit and vocal clan level identity cues in sperm whale codas](https://doi.org/10.1098/rsos.150372), *Royal Society Open Science* 3(1): 150372 (2016). Open access under CC BY 4.0.

T-27 reproduces this paper's reported contrast on the same 2005–2010 Dominica whales: calves and juveniles used more coda types than adults (mean 8.6 against 4.9) and all calves used `4R1`. We used only the published direction, means and wording to frame the test and compare results. No data or figures from the paper were used. Our coda attributions come from [S01](#s01-dominica-dialogues), which may differ from the classification used in 2016.

S13 and S14 are reserved for the Mediterranean sources added in [#28](https://github.com/DenisSergeevitch/whales2human/pull/28).

## Adding credit

Keep source IDs stable. Add the researchers or data stewards, title, year, persistent link, recording or table identifiers, revision or checksum, license or unresolved terms, and what you changed or measured. Link to the full author list when shortening it. Give separate credit for field collection, annotation, code and later reuse where appropriate. Log a correction in a new PR if attribution changes. The [project MIT license](LICENSE) applies to original project work and grants no new permission over third-party material.
