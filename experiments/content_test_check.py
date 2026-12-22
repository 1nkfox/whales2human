"""Second count of the whale score of T-1533, sharing no code with content_test.py.

Everything is held in plain lists, the fit is a stacked least-squares problem, and
the turned labels come from another random generator. Requires numpy and xlrd.
Usage: content_test_check.py DATA [--turns 4999]
"""
import argparse
import collections
import csv
import pathlib
import random

import numpy as np
import xlrd


def read_2014(path):
    calls = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row["Focal"] not in ("0.0", "1.0"):
                continue
            clicks = int(float(row["nClicks"]))
            gaps = [float(row[f"ICI{i}"]) for i in range(1, 41)][:clicks - 1]
            if clicks >= 3 and len(gaps) == clicks - 1 and all(x > 0 for x in gaps):
                calls.append(dict(tag=row["Tag"], rec=row["REC"], wearer=row["Focal"] == "1.0", gaps=gaps,
                                  start=float(row["TsTo"]), end=float(row["TsTo"]) + sum(gaps), kind=row["guy_coda_type"]))
    return calls


def read_2018(folder, known):
    pool = collections.defaultdict(list)
    for c in known:
        pool[c["kind"], len(c["gaps"])].append(c["gaps"])
    centre = {k: [sum(x) / len(v) for x in zip(*v)] for k, v in pool.items() if len(v) >= 5}
    calls = []
    for path in sorted(pathlib.Path(folder).glob("*.xls")):
        sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
        for i in range(1, sheet.nrows):
            row = sheet.row_values(i)
            t = [x for x in row[4:] if type(x) is float]
            if row[1] not in (0.0, 1.0) or len(t) < 3 or any(b <= a for a, b in zip(t, t[1:])):
                continue
            gaps = [b - a for a, b in zip(t, t[1:])]
            far = {k[0]: sum((a - b) ** 2 for a, b in zip(v, gaps)) for k, v in centre.items() if k[1] == len(gaps)}
            calls.append(dict(tag=path.stem[:6], rec=path.stem, wearer=row[1] == 1.0, gaps=gaps, start=t[0], end=t[-1],
                              kind=min(far, key=far.get) if far else f"{len(t)} clicks"))
    return calls


def drop_double(calls):
    def twin(c):
        return any(o["wearer"] and o["tag"] != c["tag"] and o["tag"][:5] == c["tag"][:5]
                   and len(o["gaps"]) == len(c["gaps"])
                   and all(abs(x - y) <= 0.002 for x, y in zip(o["gaps"], c["gaps"])) for o in calls)
    return [c for c in calls if not (c["wearer"] and twin(c))]


def pairs_in(calls):
    """For each recording, each side: B's call, the call heard, and what came before."""
    recs = collections.defaultdict(lambda: {True: [], False: []})
    for c in calls:
        recs[c["tag"], c["rec"]][c["wearer"]].append(c)
    out = []
    for key in sorted(recs):
        for side in (True, False):
            mine = sorted(recs[key][side], key=lambda c: c["end"])
            theirs = sorted(recs[key][not side], key=lambda c: c["end"])
            for n in range(1, len(mine)):
                before, now = mine[n - 1], mine[n]
                if not 0 < now["start"] - before["end"] <= 30:
                    continue
                heard = [i for i, c in enumerate(theirs) if before["end"] < c["end"] < now["start"]]
                if heard:
                    out.append(dict(tag=key[0], rec=key[1], side=side, now=now, before=before,
                                    two=mine[n - 2] if n > 1 else None, heard=heard[-1], theirs=theirs,
                                    old=theirs[heard[0] - 1] if heard[0] else None))
    return out


def analyse(name, calls, turns, seed):
    pairs = pairs_in(calls)
    if name == "S19A":                                    # one tag per date: most pairs
        count = collections.Counter(p["tag"] for p in pairs)
        keep = {max(sorted(t for t in count if t[:5] == d), key=lambda t: count[t]) for d in {t[:5] for t in count}}
        pairs = [p for p in pairs if p["tag"] in keep]
    used = {(p["tag"], p["rec"]) for p in pairs}
    # symbols are counted over whole recordings, wearer first, in time order
    order = sorted((c for c in calls if (c["tag"], c["rec"]) in used), key=lambda c: (c["tag"], c["rec"], not c["wearer"], c["end"]))
    ranked = collections.Counter(c["kind"] for c in order).most_common()
    code = {k: i for i, (k, _) in enumerate(ranked[:9])}
    print(name, "pairs", len(pairs), "recordings", len(used), "| ninth and tenth symbol:", ranked[8:10])
    big = collections.Counter(p["tag"][:5] for p in pairs).most_common(1)[0][0]
    for title, part, table in ((name, pairs, code), (name + " without " + big, [p for p in pairs if p["tag"][:5] != big], None)):
        if table is None:
            rest = [c for c in order if c["tag"][:5] != big]
            table = {k: i for i, (k, _) in enumerate(collections.Counter(c["kind"] for c in rest).most_common(9))}
        score(title, part, table, turns, seed)


def score(title, pairs, code, turns, seed):
    sym = lambda c: code.get(c["kind"], 9)
    groups = sorted({(p["tag"][:5], p["side"]) for p in pairs})
    rows, target = [], []
    for p in pairs:
        row = [0.0] * (32 + len(groups))
        for slot, c in enumerate((p["before"], p["two"], p["old"])):
            if c is not None:
                row[10 * slot + sym(c)] = 1.0
        row[30] = np.log(p["now"]["start"] - p["before"]["end"] + 0.05)
        row[31] = np.log(p["now"]["start"] - p["theirs"][p["heard"]]["end"] + 0.05)
        row[32 + groups.index((p["tag"][:5], p["side"]))] = 1.0
        rows.append(row)
        target.append([float(sym(p["now"]) == j) for j in range(10)])
    X, Y, n = np.array(rows), np.array(target), len(pairs)
    coef = np.linalg.lstsq(np.vstack([X, np.eye(X.shape[1])]), np.vstack([Y, np.zeros((X.shape[1], 10))]), rcond=None)[0]
    left = Y - X @ coef
    left -= left.mean(axis=0)
    q = Y.mean(axis=0) + 1 / n

    # two directions to leave out of each row, as an orthonormal basis
    planes = []
    for i in range(10):
        after = sum((Y[k] for k, p in enumerate(pairs) if sym(p["before"]) == i), np.zeros(10)) + q
        a = (np.eye(10)[i] - q) / np.sqrt(q)
        b = (after / after.sum() - q) / np.sqrt(q)
        planes.append(np.linalg.svd(np.array([a, b]), full_matrices=False)[2])

    def statistic(heard):
        total = 0.0
        for i in range(10):
            at = [k for k, h in enumerate(heard) if h == i]
            z = left[at].sum(axis=0) / np.sqrt(n * q * (len(at) / n + 1 / n))
            total += z @ z - ((planes[i] @ z) ** 2).sum()
        return total

    rng, blocks, where = random.Random(seed), [], []
    first = {}
    for p in pairs:
        key = p["tag"], p["rec"], p["side"]
        m = len(p["theirs"])
        last = max(m // 8, 1) - 1
        b = min(p["heard"] // 8, last)
        if (key, b) not in first:
            first[key, b] = len(blocks)
            blocks.append([sym(c) for c in p["theirs"][8 * b: m if b == last else 8 * b + 8]])
        where.append((first[key, b], p["heard"] - 8 * b))
    real = statistic([blocks[b][i] for b, i in where])
    high = 0
    for _ in range(turns):
        off = [rng.randrange(len(b)) for b in blocks]
        high += statistic([blocks[b][(i + off[b]) % len(blocks[b])] for b, i in where]) >= real - 1e-9
    print("  %s: pairs %d, statistic %.3f, p %.4f (%d turns)" % (title, n, real, (1 + high) / (turns + 1), turns))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("data", type=pathlib.Path)
    ap.add_argument("--turns", type=int, default=4999)
    o = ap.parse_args()
    old = read_2014(o.data / "S19A" / "s19a.csv")
    analyse("S19A", drop_double(old), o.turns, 7)
    may = drop_double(read_2018(o.data / "S04", old))
    skip = {"sw140b_Coda_19", "sw140b_Coda_21", "sw140b_Coda_26", "sw140b_Coda_27", "sw143a_Coda_8"}
    analyse("S04", [c for c in may if c["rec"] not in skip], o.turns, 7)
