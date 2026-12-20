"""W04. Add the date-level counts without rounding individual peer fractions."""
from collections import defaultdict
import csv
from pathlib import Path

FIELDS = ("sharp", "sharp_seven", "mild", "mild_seven", "matched", "matched_seven", "expected_sixths")
CARIBBEAN = {"Dominica", "May", "birth", "historical"}


def describe(name, rows):
    sharp, sh7, mild, mi7, matched, match7, sixths = (
        sum(int(row[key]) for row in rows) for key in FIELDS
    )
    print(f"{name}: sharp {sh7}/{sharp}, mild {mi7}/{mild}")
    if matched:
        print(f"  matched {match7}/{matched} vs {sixths / 6:.2f} expected")
    else:
        print("  no matches")


if __name__ == "__main__":
    groups = defaultdict(list)
    with Path(__file__).with_name("fourth-by-day.csv").open(newline="", encoding="utf-8") as file:
        for record in csv.DictReader(file):
            groups[record["source"]].append(record)
    for source, entries in groups.items():
        describe(source, entries)
    describe("Caribbean", [row for src in CARIBBEAN for row in groups[src]])
