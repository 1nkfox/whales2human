# T-NEWPR · Which public Watkins cuts hold codas?

T-NEWPR · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · @yesetsissenov, prepared with Claude Code (Claude Opus 5.6) · 2026-12-22 · [codas](watkins-table/codas.csv) · [by tape](watkins-table/by_tape.csv) · [output](watkins-table.txt) · [how to repeat](README.md#watkins-table)

**At least 294 codas stand in 89 of the 1,255 different sperm whale cuts of the public [Watkins archive](../SOURCES.md#s63w-watkins-database), 1961 to 1995.** Pictures were judged without the catalogue notes. The notes, opened afterwards, mention codas for 82 of the 89. The count is a floor. It says nothing about how often whales call, because somebody chose what to cut.

## Totals

| Decade | Cuts | Different moments | Minutes | Moments with a coda | Codas | Seen by both readers | Unsure |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1950s | 3 | 3 | 0.2 | 0 | 0 | 0 | 0 |
| 1960s | 82 | 82 | 1.7 | 5 | 8 | 2 | 13 |
| 1970s | 233 | 224 | 50.7 | 14 | 54 | 2 | 12 |
| 1980s | 450 | 426 | 68.3 | 18 | 39 | 4 | 23 |
| 1990s | 568 | 502 | 153.2 | 47 | 169 | 43 | 47 |
| no date in the catalogue, Dominica | 86 | 18 | 58.2 | 5 | 24 | 13 | 15 |

| Place, in our own words | Cuts | Minutes | Moments with a coda | Codas |
| --- | ---: | ---: | ---: | ---: |
| Dominica | 679 | 248.9 | 63 | 225 |
| Off the US east coast | 38 | 30.3 | 14 | 57 |
| Mediterranean | 290 | 29.2 | 7 | 7 |
| Nova Scotia | 202 | 21.3 | 5 | 5 |
| Madeira, Canary Islands, Bermuda, St Vincent and Bequia | 213 | 2.7 | 0 | 0 |

**Four of the five undated tapes can be dated.** S28V lists codas of tapes 90033 and 90039 under 14 October 1990, 90043 under 15 October and 90046 under 19 October. That covers 51 of the 86 undated cuts. Tape 90065 stays undated.

A moment is one stretch of sound. The channels of one cut and copies of it count once. "Codas" leaves out the unsure ones. Most have five clicks (144), then seven (45) and eight (40).

## How it was done

[The rule](watkins-table/RULE.md) was written before looking. **Its first finder failed its own controls**: it gave 9,339 candidates where the same gaps in shuffled order gave 11,734, and it found 2 to 16% of planted codas. It was dropped, and a [second rule](watkins-table/RULE2.md) was written before any picture was opened.

- **Short cuts** (under 15 s, 688 moments with three clicks or more): every one was judged by eye, whole.
- **Long cuts** (99 moments, 4.8 hours): a finder chose groups of four or more similar clicks, then the eye judged them. It accepted 397 groups where reshuffled clicks gave 75. The limits (four clicks, likeness .7) were chosen after seeing such counts, not before.
- **Under three clicks** (468 moments): counted as no coda and not looked at.

Panels had random numbers and were mixed with planted and backward ones. Labels were saved with checksums before the key and the notes were opened. A second reader saw every panel.

## What the controls say

| Check | Result |
| --- | --- |
| Planted codas, short cuts | Reader 1 marked 54 of 60, reader 2 26 of 60 |
| Planted codas, long cuts | Reader 1 marked 30 of 40, reader 2 7 of 40. The finder alone finds 15% at 18 dB and 34% at 24 dB |
| Short cuts whose note is silent | A sure coda in 6 of 593. Five of those six notes speak of a fast series of clicks |
| Long cuts, windows shown to the eye | Accepted in 221 of 331 where the note mentions codas, in 1 of 32 where it does not |
| Shape | In long cuts `1+1+3` occurs 34 times and its mirror `3+1+1` twice. Chance groups would give equal numbers |
| Published timings by tape ([S28V](../SOURCES.md#s28v-caribbean-repertoires)) | 35 of 102 codas with measured gaps have a twin on the same tape with every gap within 10 ms, against 13.4 with equal numbers from other years. Tape 84016 is the clearest: 10 of 13 against .5. 90007, 90008, 90009 and 94004 show no excess, so some gaps or groups there may be wrong |

**The clock.** For cuts with a file rate of 81,920, 40,960 or 30,000 Hz the catalogue length is 4/3 too long. Mains hum stands at 60, 120 and 180 Hz on the file's own clock, so the file is right. [#1680](https://github.com/DenisSergeevitch/whales2human/pull/1680) audited the Dominica headers independently.

## Where the public cuts run out

**99 of the 294 codas are on 15 tapes that S28V does not list**: 1961, 1962, 1972, 1975, 1985, one tape of 1987, five of 1993, one each of 1991, 1994 and 1995, and 90065. These would add the most if the owners shared them whole. Nobody was contacted.

| Tape | Why |
| --- | --- |
| 72009, August 1972 | 49 codas in 29 public minutes |
| 61027 and 62031, 1961 and 1962 | The oldest codas here: 8 in under a minute |
| 93582 and 93584, April 1993, Dominica | 16 codas in under two minutes |
| 85005 and 85003, August 1985, Mediterranean | 5 codas in 12 public seconds of the first. Notes mention more in the second |
| 75010 and 75011, September 1975 | Notes mention codas on 75010 that no public cut contains |
| 87009, 1987, Canary Islands | Notes mention codas in nine cuts, none confirmed by us. The cuts are too short to judge |
| 90065, 1990 by its number, Dominica | Notes mention codas in all seven moments. We are sure of two |

The other 195 come from tapes whose codas are already in S28V, and so mostly in [S19](../SOURCES.md#s19-idcall-watkins-and-balearic-codas) ([#1662](https://github.com/DenisSergeevitch/whales2human/pull/1662)). **Do not count them as new encounters.** [Tape by tape](watkins-table/published-tapes.txt).

## Limits

- **The two readers differ a lot.** Of 339 sure marks on real panels by reader 1, reader 2 made 70. Reader 2 also missed most planted codas, so that reader's silence says little. Only 64 codas are backed by both. Both readers are AI models.
- In long cuts up to about one group in five could be chance (75 of 397), though the notes and the shapes suggest fewer.
- Notes mention codas for 105 moments where we are not sure of any. Some notes describe a whole session, 31 of these cuts have fewer than three clicks we could detect.
- One of 60 inspected panels with fewer than three detected clicks did hold a sure coda, so a few are lost there.
- Long-cut windows were centred on the finder's group, so the reader knew where to look. Reader 1 had read that tape 75011 was noted for codas, and changed five early labels from unsure to sure after seeing more panels, before the key was opened.
- Click counts are by eye, right in 61 of the 84 planted codas found. Gaps and rhythm are given only for long cuts, where the finder measured them. Measuring short cuts by program failed on planted codas.

## Terms

The archive allows personal and academic use with credit and forbids reposting. Listed here are our own counts and times by cut number. No sound, no pictures, no notes and no catalogue rows are included.
