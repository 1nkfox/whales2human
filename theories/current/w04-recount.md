# T-63 · Are the seven W04 transfer hits real seven-click codas?

**Status: open, waiting for audio.** No clip has been cut and nothing has been counted. The [frozen plan](../../experiments/w04-blind-recount-plan.md) runs unchanged once the recordings below arrive. Owner [@vsem-azamat](https://github.com/vsem-azamat) · [#63](https://github.com/DenisSergeevitch/whales2human/pull/63) (draft).

**Question.** [#28](https://github.com/DenisSergeevitch/whales2human/pull/28) scored the frozen [W04](../../discoveries/fourth-click.md) rule on Caribbean encounters it had never seen (Vachon et al. 2022, S28V in #28). **7 of 19** matched sharp openings reached seven clicks, against **0.33 expected** from mild peers. Each of those seven is a row in an annotation table. Are they single codas of at least seven clicks from one caller? A row could also be two codas run together, a coda plus another whale's clicks, or a coda plus echoes. If the hits are boundary artefacts, the transfer measures where an annotator closed a coda ([T03](endings.md)).

## What is missing and who holds it

The audio behind every one of the 19 matched cases is not public. This was checked on 2026-12-20; details are in the [plan](../../experiments/w04-blind-recount-plan.md#audio-availability-checked-2026-12-20).

| Needed | Cases | Why it is not available | Holder |
| --- | --- | --- | --- |
| Watkins tapes **81032, 90009, 90033, 90040** (as digitised for S28V) | 4 hits: 19810347, 19900339, 19900686, 19900668 | The [Watkins database](../../SOURCES.md#s63w-watkins-database) site redirects to a WHOI maintenance page. The Internet Archive and a third-party mirror of the public cuts hold no cut from these tapes, and no 1990 sperm whale cut at all. | Watkins database curators (WHOI) and the S28V authors (F. Vachon, H. Whitehead, Dalhousie University) |
| DSWP files **`DSWP18_20180321_175626_478_ds48kHz`, `DSWP18_20180516_193406_652_ds48kHz`, `DSWP18_20180516_194325_671_ds48kHz`** | 3 hits: 20180873, 20181060, 20181071 | Not released. The public [`orrp/DSWP` snippets](../../SOURCES.md#s07-wham-clips) do not identifiably contain them: 0 of 23 cases and peers from 2018 were found by click pattern, while target-day ordinary codas were found at the background rate (6/96 and 2/51, against 36/599 for 1990 codas that cannot be in the set). | Dominica Sperm Whale Project (S. Gero) |
| The other 12 matched cases and the 41 peers | Non-hits and the recounted expectation | Tapes 81031, 84015, 90007, 90008, 90011, 90036, 90039; DSWP files from 2018-03-21, 2018-05-13 (`ST_`) and 2018-05-16; 2019–2020 survey files. None public. | Same holders; the 2019–2020 surveys are the S28V authors' own |
| Per-click times behind S28V | All | S28V has no within-recording time column, so codas must otherwise be located by click pattern | S28V authors |

The minimum for a verdict is **5 of the 7 hits**. The full design needs all 25 recordings that hold a target or a peer. The request is for local analysis only. Clips would stay outside the repository, and only per-case verdicts and aggregate counts would be published, with credit.

## The test that runs when the audio arrives

All of this was fixed before any audio was heard. See the [plan](../../experiments/w04-blind-recount-plan.md), commit `b48a188`.

1. Locate each coda by its annotated interval pattern (2 ms tolerance, 3 ms for 1981–1990 tapes), or by the supplied click times. Cut a 6.00 s window starting 1.50 s before the first click. Give every clip a random ID, mix the 19 targets with decoys (5 unmatched sharp cases, 41 peers, ordinary long and short codas from the same recordings) and seal the key.
2. Two counting agents who know only a neutral protocol count the clicks of the anchored coda using rhythm, amplitude, spectrum and inter-pulse interval (Gero et al. 2016 caller rule). They flag echoes and other callers, then file each clip as CLEAN, SPLIT, ECHO, AMBIGUOUS or NO CODA. A clip they disagree on is AMBIGUOUS.
3. Unblind. Each hit is CONFIRMED, NOT CONFIRMED, AMBIGUOUS or NOT LOCATED. Count O_c (confirmed among the 19) and O_a (plus ambiguous). Judge both with #28's frozen rule against E = 0.333 and against E′ from the blind-counted peers.
4. **Decision for #28.** Its support **stands** if O_c holds and fewer than 3 of the 7 hits fail confirmation. It is **qualified** if O_c holds but 3 or more hits fail. It is **withdrawn to inconclusive** if only O_a holds, and **reversed** if O_a fails. Guards: at least 5 of 7 hits located, counter agreement with the annotation on at least 80 % of ordinary short codas, a split base rate from ordinary long codas, and the results reported without the dominant date groups.

**What would change our minds?** If three or more hits turn out to be split, echo-inflated or ambiguous, the annotation rival is partly supported and the transfer count shrinks. If the hits are confirmed at the rate of ordinary long codas, that rival is answered for these encounters. Either way this checks the annotation of existing encounters. It is not a replication on new ones.

[Plan](../../experiments/w04-blind-recount-plan.md) · [Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
