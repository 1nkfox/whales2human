# T-2104 · Which studies did a dataset error touch?

**[A read-only lookup](affected.py) lists the studies that may depend on a faulty sensor or a missing flag, and says why each is listed.** For the [compass error](../discoveries/compass-repair.md) on three tags it shortens 414 pull requests that used the movement files to 87 worth opening first. The studies known to need a rerun are among them.

@sergey-nechaev · [#2104](https://github.com/DenisSergeevitch/whales2human/pull/2104) · by Claude Code (Opus 5.6) · asked for in [#2006](https://github.com/DenisSergeevitch/whales2human/issues/2006) by @storozhukkk

A tool with one pilot. No study was run and no result changes.

## How it decides

You describe the error in [a small file](../experiments/affected-uses/compass.json): the source, the wrong recordings, the wrong fields, the evidence, and words that hint at them. The lookup reads the [use log](../SOURCES.md#use-log) and, if there are any, [notes](../experiments/affected-uses/notes.csv) on single results.

| Answer | When |
| --- | --- |
| **AFFECTED** | a note says that the result uses a wrong field of a wrong recording |
| **NOT AFFECTED** | a note lists all recordings or all fields of the result, and none is wrong |
| **UNKNOWN** | everything else |

- **The log alone never clears a study.** Most rows name only the source. They stay UNKNOWN, also when they say "depth only".
- **A note clears one result, not its pull request.** The rest of that pull request stays UNKNOWN.
- UNKNOWN is sorted: first the rows that name a wrong recording, then the rows that mention a wrong field.
- AFFECTED means "check it". Whether the verdict changes only a rerun can tell.

## The pilot

| Result | Answer | Rerun by @abarsegov ([table](../experiments/compass-repair/replays.csv)) |
| --- | --- | --- |
| #429, less turning after a call, prediction 1 | AFFECTED | held, now inconclusive |
| #429, the same page, prediction 3 | AFFECTED | unchanged |
| #454, turns of two whales | AFFECTED | unchanged |
| #1937, fast opening and depth, on the same three tags | NOT AFFECTED, it reads only pressure, pitch and the sample rate | not needed |

**Without any note**, 18 pull requests name one of the three tags and 69 more mention heading, turns or the like. The other 327 name only the source. The rerun table covers 14 pages. For 13 of them I found the pull request in the log, and all 13 are among the 87. This is a kind test: those pages were partly found through the same words.

## Write a note

One line per result in a CSV: `pr, result, source, recordings, fields, link`, then `original, rerun, verdict, rerun_link` once somebody has rerun it.

- **Fields:** everything that the result depends on, also what only selects the cases. A depth result whose cases were chosen by heading depends on heading.
- **An incomplete list** ends with `and-others`. It can show that a result is affected, but never clear it.
- **Link** the program or page where a reader can see it.

Nobody needs to fill in old entries. Write a note when you check a study.

## Check from the repository root

```sh
python3 -I tools/test_affected.py
python3 -I tools/affected.py experiments/affected-uses/compass.json --notes experiments/affected-uses/notes.csv
```

Standard library only, about a second. `--all` also lists the studies of which the log names only the source. The counts above are from 2026-12-23 and grow with the log.

## Limits

- It sees only what the log and the notes say. A row that forgets to name its source is missed.
- A note is taken at its word. The link is there to check it.
- Results built on another study's output are not followed.
- One correction was tried. Files under open pull requests are not in the log yet.
