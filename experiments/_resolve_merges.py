"""Resolve merge conflicts by keeping origin/main and re-adding each PR's records."""
from __future__ import annotations

import subprocess
from pathlib import Path

ROOTS = {
    "184": Path(r"C:\Users\USER\AppData\Local\Temp\w2h-184"),
    "201": Path(r"C:\Users\USER\AppData\Local\Temp\w2h-201"),
    "224": Path(r"C:\Users\USER\AppData\Local\Temp\w2h-224"),
    "239": Path(r"C:\Users\USER\AppData\Local\Temp\w2h-239"),
    "463": Path(r"C:\Users\USER\Documents\whales2human"),
}

MARKERS = {
    "184": "## W01 long codas",
    "201": "## Galapagos cross-era",
    "224": "## W02 agreement",
    "239": "## T01 deeper endpoint",
    "463": "## W01 closing cue and the next start",
}

REVIEWS = {
    "184": (
        "*Reviewed 2026-12-23 in [#184](https://github.com/DenisSergeevitch/whales2human/pull/184). "
        "The [length split](discoveries/closing-ceiling.md) of the W01 matched rows uses the final "
        "annotated length, which is unknown at forecast time: Pacific ≤11-click forecasts give "
        "105/105 vs 89.83 and ≥12-click forecasts 18/24 vs 15.33. Grouped by trigger click, which "
        "is known at forecast time, Pacific forecasts at clicks 9–11 give 109/112 vs 95.83 and at "
        "click 12 or later 14/17 vs 9.33. The restricted Pacific long-coda estimate is inconclusive. "
        "Dominica development rows give 3/3 vs 2.67 at clicks 9–11 and 49/51 vs 30.00 at click 12 "
        "or later. Birth rows give 1/2 vs 0.00 and 71/74 vs 42.17. Annotation effects and a regional "
        "difference remain open. Launch counts unchanged.*"
    ),
    "201": (
        "*Reviewed 2026-12-23 in [#201](https://github.com/DenisSergeevitch/whales2human/pull/201). "
        "No discovery changed. The [Galápagos length summaries](discoveries/galapagos-cross-era.md) "
        "report 5,008/10,959 S02 GAL and 480/687 S03 codas with ≤5 clicks, plus W01 ≤11-click pools "
        "122/164 and 13/18. 306 S02 GAL codas have no clan label. The exploratory comparison stays "
        "out of the discovery list.*"
    ),
    "224": (
        "*Reviewed 2026-12-23 in [#224](https://github.com/DenisSergeevitch/whales2human/pull/224). "
        "No discovery changed. The [W02 recount](discoveries/dive-redundancy.md) adds the joint "
        "table of the already published 40/45 agreement and the same two-date disagreements. The "
        "script label was chosen after those outcomes were seen, so it tests nothing.*"
    ),
    "239": (
        "*Reviewed 2026-12-23 in [#239](https://github.com/DenisSergeevitch/whales2human/pull/239). "
        "No discovery changed. The [60 s crossing check](discoveries/t01-deeper-endpoint.md) finds "
        "0 of 37 windows reach 30 m within 60 s (max 27.2 m). Four later reaches are one shared "
        "sw061b crossing at +135.0, +114.6, +87.3 and +66.0 s after click five. 32 of the 37 windows "
        "are among the screened openings of [#2](theories/current/one-minute-departure.md). The "
        "original T01 onset question stays open; [#14](theories/current/paired-descent.md) already "
        "scored an onset rule.*"
    ),
    "463": (
        "*Reviewed 2026-12-23 in [#463](https://github.com/DenisSergeevitch/whales2human/pull/463). "
        "No discovery changed. The [W01 closing-cue listener test](theories/failed/w01-listener-start.md) "
        "found that adding the trigger raised date-averaged next-start error on the scored development "
        "dates. A later case audit left that failure in place. The planned secondary Brier score uses "
        "a leave-one-date-out rate model: pooled error 0.36117 to 0.37562, equal-date 0.31900 to "
        "0.31603. W01 remains an ending forecast.*"
    ),
}

OPEN_ROWS = {
    "184": "| T-184 | [W01 length split](discoveries/closing-ceiling.md) | Independent encounters with blind annotation and continuous post-ending coverage; annotation effects and any regional difference remain open | @Serouce · [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) |",
    "201": "| T-201 | [Galápagos length summaries](discoveries/galapagos-cross-era.md) | An explicit time comparison with sampling and annotation uncertainty | @Serouce · [PR #201](https://github.com/DenisSergeevitch/whales2human/pull/201) |",
    "224": "| T-224 | [W02 agreement](discoveries/dive-redundancy.md) | Date-grouped comparisons on new encounters with both histories | @Serouce · [PR #224](https://github.com/DenisSergeevitch/whales2human/pull/224) |",
    "239": "| T-239 | [T01 60 s crossing](discoveries/t01-deeper-endpoint.md) | Score a specified descent-onset rule, or seek new paired tags with shallow departures on multiple dates | @Serouce · [PR #239](https://github.com/DenisSergeevitch/whales2human/pull/239) |",
    "463": "| T-463 | [W01 closing cue and the next start](theories/failed/w01-listener-start.md) | Retired on the S01 development dates. A new test needs identified callers and dates that still have eligible calls after disputed views are removed. | @Serouce · [#463](https://github.com/DenisSergeevitch/whales2human/pull/463) |",
}

RESULT_ROWS = {
    "184": "| 2026-12-23 | [T-184](discoveries/closing-ceiling.md) | @Serouce | [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) | Does the W01 ending cue survive on codas long enough to fail (≥12 clicks)? | Length split uses the outcome: Pacific ≤11-click 105/105 vs 89.83, ≥12-click 18/24 vs 15.33. Trigger-click split: Pacific 9–11 109/112 vs 95.83, 12+ 14/17 vs 9.33. Restricted Pacific long 18/22 vs 13.33, inconclusive. Dominica 9–11 3/3 vs 2.67 and 12+ 49/51 vs 30.00. Birth 9–11 1/2 vs 0.00 and 12+ 71/74 vs 42.17. | Descriptive splits. Restricted Pacific estimate inconclusive. Seek independent blind-annotated encounters with post-ending coverage. | [S01](SOURCES.md#s01-dominica-dialogues), [S02](SOURCES.md#s02-pacific-codas), [S05](SOURCES.md#s05-birth-encounter) |",
    "201": "| 2026-12-23 | [T-201](discoveries/galapagos-cross-era.md) | @Serouce | [PR #201](https://github.com/DenisSergeevitch/whales2human/pull/201) | How do S02 GAL and S03 Galápagos coda lengths compare? | ≤5 clicks: S02 GAL 5,008/10,959; S03 480/687 (69.87%), above every listed clan (max RI 67.70%). 306 S02 GAL codas have no clan label, 126 of them ≤5 clicks. W01 ≤11 pool 122/164 and 13/18. Gate 3 date-bootstrap intervals restored. | Exploratory sample summaries. No discovery changed. Seek an explicit time comparison with sampling and annotation uncertainty. | [S02](SOURCES.md#s02-pacific-codas), [S03](SOURCES.md#s03-galapagos-codas) |",
    "224": "| 2026-12-23 | [T-224](discoveries/dive-redundancy.md) | @Serouce | [PR #224](https://github.com/DenisSergeevitch/whales2human/pull/224) | How often do the W02 fast-opening and prior-descent forecasts agree? | Recount of W02: agree on 40/45. Disagreements: 2 March fast wins 1 loses 2; 31 March wins 1 loses 1. Joint table added. Script label chosen after the outcomes were seen. | No discovery changed. Descriptive recount. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |",
    "239": "| 2026-12-23 | [T-239](discoveries/t01-deeper-endpoint.md) | @Serouce | [PR #239](https://github.com/DenisSergeevitch/whales2human/pull/239) | On the F05 shallow-listener windows, does depth cross 30 m within 60 s of click five? | 37 windows, 0 crossings within 60 s, max depth 27.2 m. Four later reaches are one sw061b crossing at file second 17404.6. 32/37 windows overlap [#2](theories/current/one-minute-departure.md); five come from 078a. Adds the F05 sample, the 078a view and 120 s / 300 s depths. | Zero for the stricter endpoint. Original onset question left open; [#14](theories/current/paired-descent.md) already scored an onset rule. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |",
    "463": "| 2026-12-23 | [T-463](theories/failed/w01-listener-start.md) | @Serouce | [#463](https://github.com/DenisSergeevitch/whales2human/pull/463) | At the W01 trigger click, does another annotated voice start sooner than after comparable untriggered calls? | 34 scored triggers and 233 peers on five dates. Equal-date log10 MAE gain −0.00556; coefficient positive in 5/5 folds; shuffle p 0.937. Matched peer-minus-trigger −0.24576. Bound −0.00384. Secondary Brier, leave-one-date-out rate model: pooled 0.36117 to 0.37562, equal-date 0.31900 to 0.31603. | Failed. W01 unchanged. | [S01](SOURCES.md#s01-dominica-dialogues) |",
}

SOURCE_ROWS = {
    "184": "| 2026-12-23 | @Serouce · [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) | [T-184](discoveries/closing-ceiling.md) | Reuse [S02](#s02-pacific-codas) Pacific v2 intervals, [S01](#s01-dominica-dialogues) dialogue development dates and [S05](#s05-birth-encounter) Haifa annotations from [W01](discoveries/closing.md). Split each launch matched advantage by final length and by trigger click, and score a ≥12-click restricted pool with the unchanged W01 rule and launch matching. SHA-256 checked; no new data, no source rows republished. |",
    "201": "| 2026-12-23 | @Serouce · [PR #201](https://github.com/DenisSergeevitch/whales2human/pull/201) | [T-201](discoveries/galapagos-cross-era.md) | Reuse [S02](#s02-pacific-codas) GAL rows (1978–2014) and [S03](#s03-galapagos-codas) 2023 rows. Length summaries, three marginal ranges and the unchanged W01 rule. SHA-256 checked; no new data, no source rows republished. |",
    "224": "| 2026-12-23 | @Serouce · [PR #224](https://github.com/DenisSergeevitch/whales2human/pull/224) | [T-224](discoveries/dive-redundancy.md) | Reuse the published derived [dive-events.csv](experiments/dive-events.csv) from [W02](discoveries/dive.md), originally [S01](#s01-dominica-dialogues) and [S06](#s06-depth-and-posture). Count agreement and the five discordant events by date. No new data. |",
    "239": "| 2026-12-23 | @Serouce · [PR #239](https://github.com/DenisSergeevitch/whales2human/pull/239) | [T-239](discoveries/t01-deeper-endpoint.md) | Reuse [S01](#s01-dominica-dialogues) dialogue roles and starts with [S06](#s06-depth-and-posture) v2 pressure on the seven F05 primary tags. Reuse F05 processing unchanged and score a 30 m crossing within 60 s. SHA-256 checked; no new data, no sensor traces redistributed. |",
    "463": "| 2026-12-23 | @Serouce · [#463](https://github.com/DenisSergeevitch/whales2human/pull/463) | [T-463](theories/failed/w01-listener-start.md) | Reuse the pinned [S01](#s01-dominica-dialogues) dialogue CSV on the seven development dates. SHA-256 checked; no new data, no source rows republished. |",
}

INDEX_ROWS = {
    "184": "| [W01 length split](closing-ceiling.md) | How the W01 matched rows split by final length and by trigger click | Qualification (T-184), reanalysis | Outcome-based length split, trigger-click table, restricted long-coda test, independent recount |",
    "201": "| [Galápagos length summaries](galapagos-cross-era.md) | How S02 GAL and S03 coda lengths compare | Exploratory (T-201), reanalysis | Length summaries, unlabeled-clan count, W01 ≤11-click pools |",
    "224": "| [W02 agreement](dive-redundancy.md) | Recount of the published W02 agreement | Recount (T-224), reanalysis | Joint table added to the published 40/45 agreement and two date contrasts |",
    "239": "| [T01 60 s crossing](t01-deeper-endpoint.md) | Whether a shallow listener crosses 30 m within 60 s of a non-focal coda | Evidence gap (T-239), reanalysis | 37 windows, 0 crossings within 60 s, overlap with #2 |",
}


def run(cwd: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=cwd, text=True, encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def insert_after_intro(text: str, entry: str) -> str:
    needle = "See the [experiment log](LOG.md) for the comparisons, contributors and next steps.\n\n"
    if needle not in text:
        raise SystemExit("DISCOVERY_REVIEWS intro not found")
    if entry in text:
        return text
    return text.replace(needle, needle + entry + "\n\n", 1)


def insert_open_row(text: str, row: str) -> str:
    marker = "Before a PR merges, the draft PR is the live ownership record."
    if row in text:
        return text
    if marker not in text:
        raise SystemExit("LOG open-track marker not found")
    return text.replace(marker, row + "\n\n" + marker, 1)


def append_result(text: str, row: str) -> str:
    if row in text:
        return text
    if not text.endswith("\n"):
        text += "\n"
    return text + row + "\n"


def insert_source_row(text: str, row: str) -> str:
    header = "| Date | Owner and PR | Work | Sources and use |\n| --- | --- | --- | --- |\n"
    if row in text:
        return text
    if header not in text:
        raise SystemExit("SOURCES use-log header not found")
    return text.replace(header, header + row + "\n", 1)


def insert_index_row(text: str, row: str) -> str:
    marker = "\nSome findings predict recorded structure."
    if row in text:
        return text
    if marker not in text:
        raise SystemExit("discoveries README marker not found")
    return text.replace(marker, "\n" + row + marker, 1)


def append_experiment_section(main_text: str, head_text: str, marker: str) -> str:
    i = head_text.find(marker)
    if i < 0:
        raise SystemExit(f"HEAD experiments section missing: {marker}")
    section = head_text[i:].rstrip() + "\n"
    if marker in main_text:
        return main_text
    if not main_text.endswith("\n"):
        main_text += "\n"
    return main_text + "\n" + section


def resolve(pr: str) -> None:
    root = ROOTS[pr]
    conflicted = run(root, "diff", "--name-only", "--diff-filter=U").splitlines()
    head_experiments = run(root, "show", "HEAD:experiments/README.md")
    for name in conflicted:
        run(root, "checkout", "--theirs", "--", name)
        run(root, "add", "--", name)
    reviews = (root / "DISCOVERY_REVIEWS.md").read_text(encoding="utf-8")
    write(root / "DISCOVERY_REVIEWS.md", insert_after_intro(reviews, REVIEWS[pr]))
    log = (root / "LOG.md").read_text(encoding="utf-8")
    log = insert_open_row(log, OPEN_ROWS[pr])
    log = append_result(log, RESULT_ROWS[pr])
    write(root / "LOG.md", log)
    sources = (root / "SOURCES.md").read_text(encoding="utf-8")
    write(root / "SOURCES.md", insert_source_row(sources, SOURCE_ROWS[pr]))
    experiments = (root / "experiments" / "README.md").read_text(encoding="utf-8")
    write(
        root / "experiments" / "README.md",
        append_experiment_section(experiments, head_experiments, MARKERS[pr]),
    )
    if pr in INDEX_ROWS:
        index = (root / "discoveries" / "README.md").read_text(encoding="utf-8")
        write(root / "discoveries" / "README.md", insert_index_row(index, INDEX_ROWS[pr]))
    leftover = run(root, "diff", "--name-only", "--diff-filter=U").strip()
    print(pr, "resolved", "leftover:", leftover or "none")


if __name__ == "__main__":
    for pr in ROOTS:
        resolve(pr)
