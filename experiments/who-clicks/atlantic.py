"""atlantic.py

A first look in another ocean, at click trains and pulse spacings measured by others (T-1857). Does the voice find a whale again there? The rule is in plan.md."""
import csv
import random
from collections import defaultdict
from datetime import date
from itertools import product
from math import acos, cos, degrees, radians, sin
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
AGAIN, AWAY, DIFFER = 5, 10, .1                                                        # degrees, degrees, ms
random.seed(20231217)
rows = lambda name: csv.DictReader(open(HERE / name))
gap = lambda a, b: round(abs(a - b), 6)


def turn(a, b):
    """Angle between the directions of two trains"""
    (x, h), (y, k) = ((radians(float(r["azimuth_deg"])), radians(float(r["elevation_deg"]))) for r in (a, b))
    return degrees(acos(max(-1, min(1, sin(h) * sin(k) + cos(h) * cos(k) * cos(x - y)))))


meet, last, first = {}, ("", date.min), None                                                  # days of one place at most two days apart are one encounter
for place, day in sorted({(r["site"], date.fromisoformat(r["date"])) for r in rows("adeon-trains/dates.csv")}):
    first = first if place == last[0] and (day - last[1]).days <= 2 else day
    meet[place, day], last = f"{place} {first}", (place, day)

voice = {(r["file"], r["train"]): float(r["spacing_ms"]) for r in rows("adeon-spacing/spacing.csv") if r["train"] and r["spacing_ms"]}
heard = defaultdict(list)
for r in rows("adeon-trains/trains.csv"):
    if r["echo"] == "no" and (r["file"], r["train"]) in voice:
        r["voice"], r["from"], r["to"] = voice[r["file"], r["train"]], float(r["start_s"]), float(r["end_s"])
        heard[r["file"]].append(r)

cases = []
for file, k in heard.items():
    d = file.split(".")[1]
    when = meet[k[0]["recorder"][:3], date(int(d[:4]), int(d[4:6]), int(d[6:8]))]
    for i in k:
        for j in k:
            if i is not j and i["from"] < j["to"] and j["from"] < i["to"] and turn(i, j) >= AWAY:
                for m in k:
                    if m is not j and m["from"] > i["to"] and turn(m, i) <= AGAIN and turn(m, j) >= AWAY:
                        nearer = [gap(float(m[c]), float(i[c])) < gap(float(m[c]), float(j[c])) for c in ("voice", "interval_s", "level_db")]
                        cases.append((when, gap(i["voice"], j["voice"]) >= DIFFER, (file, i["train"], m["train"]), m["from"] - i["to"], *nearer))


def tell(title, some, col):
    by = defaultdict(list)
    for c in some:
        by[c[0]].append(c[col])
    if not by:
        return print(f"{title}: no case")
    n, right = len(some), sum(c[col] for c in some)
    draw = sorted(sum(map(sum, x)) / sum(map(len, x)) for _ in range(10000) for x in [random.choices(list(by.values()), k=len(by))])
    swap = [sum(len(x) - sum(x) if s else sum(x) for s, x in zip(z, by.values())) >= right for z in product((0, 1), repeat=len(by))]
    print(f"{title}: right in {right} of {n}, {right / n:.0%} ({draw[250]:.0%} to {draw[9749]:.0%}), {len(by)} encounters; as good in {sum(swap) / len(swap):.3f} of all swaps")
    return by


apart = [c for c in cases if c[1]]
late = sorted(c[3] for c in cases)
print(f"{sum(map(len, heard.values()))} trains with a voice, {len(cases)} cases in {len({c[0] for c in cases})} encounters, {len(apart)} with voices .1 ms or more apart; "
      f"heard again after {late[0]:.0f} to {late[-1]:.0f} s, half within {late[len(late) // 2]:.0f} s")
by = tell("voice", apart, 4)
tell("pace", apart, 5)
tell("loudness", apart, 6)
tell("closer voices, voice", [c for c in cases if not c[1]], 4)
once = {}
for c in apart:
    once.setdefault(c[2], []).append(c[4])
print(f"each pair of an earlier and a later train once: {sum(sum(x) / len(x) for x in once.values()) / len(once):.0%} of {len(once)}")
print("voice by encounter:", ", ".join(f"{k} {sum(x)}/{len(x)}" for k, x in by.items()))
