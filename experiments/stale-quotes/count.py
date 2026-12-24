"""Counts of marks.csv, and a check that the 300 are the ones the plan draws.

python3 -I experiments/stale-quotes/count.py
"""
import collections
import csv
import math
import pathlib

here = pathlib.Path(__file__).parent


def table(name):
    return list(csv.DictReader(open(here / name, encoding="utf8", newline="")))


marks = table("marks.csv")
drawn, pairs = [], set()
for r in table("incoming.csv"):                                             # sorted by identifier
    if (r["from"], r["to"]) not in pairs and len(drawn) < 300:
        pairs.add((r["from"], r["to"]))
        drawn.append(r["id"])
assert drawn == [r["id"] for r in marks if r["part"] == "2"], "not the planned draw"
print("part 2 is the planned draw of", len(drawn), "from", len({r["from"] for r in marks if r["part"] == "2"}), "pages about", len({r["to"] for r in marks if r["part"] == "2"}))
assert [r["id"] for r in table("never.csv")] == [r["id"] for r in marks if r["part"] == "4"], "part 4 is not complete"
for part in "1234":
    rows = [r for r in marks if r["part"] == part]
    print("part", part, len(rows), dict(collections.Counter(r["mark"] for r in rows)))


def wilson(k, n, z=1.96):
    p = k / n
    m, h = (p + z * z / 2 / n) / (1 + z * z / n), z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return f"{k} of {n} = {100 * p:.1f}% ({100 * (m - h):.1f} to {100 * (m + h):.1f})"


two = [r["mark"] for r in marks if r["part"] == "2"]
print("stale, all:", wilson(two.count("stale"), 300))
print("stale, among those that state a result:", wilson(two.count("stale"), 300 - two.count("no result")))
places = {(r["from"], r["line"], r["to"]) for r in marks if r["mark"] == "stale"}
print("different stale places in the four parts:", len(places))
