"""Validate contribution records and render read-only Markdown views on stdout."""

import argparse
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {
    "pr",
    "owner",
    "date",
    "track",
    "report",
    "question",
    "comparison",
    "forecast",
    "support",
    "replication",
    "sources",
    "use",
    "next",
}
STATUS = {
    "forecast": {"improved", "failed", "inconclusive", "untested", "not applicable"},
    "support": {"adequate", "insufficient", "unknown", "not applicable"},
    "replication": {
        "development",
        "same encounters",
        "independent encounters",
        "unknown",
        "not applicable",
    },
}


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError(f"Duplicate key {k}")
        result[k] = v
    return result


def validate(record, path, known):
    if not isinstance(record, dict) or set(record) != FIELDS:
        raise ValueError("Check required fields in records/144.json")
    pr = record["pr"]
    if type(pr) != int or pr <= 0 or path.name != f"{pr}.json":
        raise ValueError("Use the positive PR number as filename")
    for k in FIELDS - {"pr", "sources"}:
        value = record[k]
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError(f"Expected one nonempty line in {k}")
    date.fromisoformat(record["date"])
    if not re.fullmatch(r"@[a-zA-Z0-9-]+", record["owner"]):
        raise ValueError("Check owner handle")
    report = record["report"]
    target = (ROOT / report).resolve()
    if not (
        re.fullmatch(r"[a-zA-Z0-9_./-]+\.md", report)
        and not Path(report).is_absolute()
        and ".." not in Path(report).parts
        and target.is_relative_to(ROOT)
        and target.is_file()
    ):
        raise ValueError(f"Missing or invalid report {report}")
    for key, allowed in STATUS.items():
        if record[key] not in allowed:
            raise ValueError(f"Unknown {key}")
    ids = record["sources"]
    if (
        not isinstance(ids, list)
        or not all(isinstance(s, str) and s in known for s in ids)
        or len(set(ids)) != len(ids)
    ):
        raise ValueError("Expected distinct existing source IDs")
    if (not ids) != (record["use"] == "No new data or external material."):
        raise ValueError("Specify existing sources and use, or declare no material")


def read(folder):
    headings = re.findall(
        r"^## (S[0-9]+[A-Z]*) ", (ROOT / "SOURCES.md").read_text(), re.MULTILINE
    )
    if len(set(headings)) != len(headings):
        raise ValueError("Repeated source heading")
    records = []
    for path in sorted(folder.glob("*.json")):
        try:
            record = json.loads(path.read_text(), object_pairs_hook=unique)
            validate(record, path, set(headings))
        except ValueError as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
        records.append(record)
    if not records:
        raise ValueError("No contribution cards")
    return sorted(records, key=lambda r: (r["date"], r["pr"]))


def escape(text):
    return re.sub(r"([\\|`*_\[\]~])", r"\\\1", html.escape(text))


def render(records):
    for title, keys in (
        ("Discovery reviews", ["question"]),
        (
            "Experiment log",
            ["question", "comparison", "forecast", "support", "replication", "next"],
        ),
        ("Source uses", ["sources", "use"]),
    ):
        print(f"## {title}\n")
        print("| Date | PR | Owner | Track | " + " | ".join(keys) + " |")
        print("| --- " * (4 + len(keys)) + "|")
        for r in records:
            pr = r["pr"]
            row = [
                r["date"],
                f"[#{pr}](https://github.com/DenisSergeevitch/whales2human/pull/{pr})",
                r["owner"],
                f"[{escape(r['track'])}]({r['report']})",
            ]
            row.extend(
                ", ".join(r[k]) if k == "sources" else escape(r[k]) for k in keys
            )
            if title == "Discovery reviews":
                row[-1] = "No discovery changed. " + row[-1]
            print("| " + " | ".join(row) + " |")
        print()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--records", type=Path, default=ROOT / "records")
    args = p.parse_args()
    try:
        render(read(args.records))
    except ValueError as exc:
        p.error(str(exc))
