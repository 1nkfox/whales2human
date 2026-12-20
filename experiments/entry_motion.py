"""T-37. Forecast short-term motion of a tag wearer at its own marked start."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate
from pathlib import Path

import numpy as np
from scipy.io import loadmat

S = 1_000_000_000
EXTRA = "dswp-2014-2016-retagged-maor-2025.csv"
SENSOR = "S06/sw16_103aprh10.mat"
# One chosen deployment per date, with launch release flags in seconds.
TAGS = {"106a": ("14", 30655), "114b": ("14", 23390), "119b": ("14", 31620),
        "061b": ("15", 26830), "078a": ("15", 35600), "085a": ("15", 34260),
        "090b": ("15", 32485), "103a": ("16", None)}


def verified(root, name):
    manifest = Path(__file__).with_name("inputs.sha256")
    hashes = {f: sha for sha, f in (r.split() for r in manifest.read_text().splitlines())}
    hashes[EXTRA] = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
    hashes[SENSOR] = "5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d"
    f = root/name
    if hashlib.sha256(f.read_bytes()).hexdigest() != hashes[name]:
        raise ValueError(f"Check release of {name}")
    return f


def ns(t):
    return round(float(t)*S)


def calls(root):
    data = defaultdict(list)
    for name in ("S01/sperm-whale-dialogues.csv", EXTRA):
        with verified(root, name).open(newline="") as stream:
            for i, r in enumerate(csv.DictReader(stream), 2):
                new = name == EXTRA
                tag = r["Tag"][2:] if new else r["REC"][2:6]
                if tag not in TAGS or new != (tag == "103a"):
                    continue
                focal = float(r["Focal"] if new else r["Whale"]) == 1
                gaps = [ns(r[f"ICI{k}"]) for k in range(1, int(float(r["nClicks"])))]
                if any(g <= 0 for g in gaps):
                    raise ValueError(f"Check gaps in {name} row {i}")
                seq = list(accumulate(gaps, initial=ns(r["TsTo"])))
                data[tag].append((seq[0], i, r["REC"], focal, seq))
    return data


@dataclass
class Entry:
    tag: str
    rec: str
    row: int
    prior: int
    age: float
    context: tuple
    motion: dict


def select(root, tag, series):
    year, release = TAGS[tag]
    file = verified(root, f"S06/sw{year}_{tag}prh10.mat")
    d = loadmat(file, variable_names=["fs", "p", "pitch", "A"], squeeze_me=True)
    if d["fs"] != 10 or d["A"].shape != (len(d["p"]), 3):
        raise ValueError(tag)
    x = np.column_stack((d["p"], d["pitch"], d["A"]))
    if release:
        x = x[:10*(release-30)]
    marks = defaultdict(list)
    recs = defaultdict(list)
    for t, i, rec, focal, seq in series:
        marks[rec].extend((z, i) for z in seq)
        recs[rec].append((t, i, focal))

    def motion(k):
        if k < 100 or k+22 >= len(x) or not np.isfinite(x[k-100:k+23]).all():
            return None

        def movement(start, end):
            delta = np.diff(x[k+start:k+end+1, 2:], axis=0)
            return np.log(max(1e-6, np.sqrt(np.mean(np.sum(delta**2, axis=1)))))

        depth, pitch = x[k, :2]
        return (movement(1, 21), movement(-20, 0), movement(-40, -20),
                movement(-100, -40), depth, depth-x[k-20, 0], pitch, pitch-x[k-20, 1])

    rows = []
    count = Counter(series=len(series), clicks=sum(map(len, marks.values())), recs=len(recs))
    next_ok = 0
    for t, i, rec, focal, _ in sorted(series):
        if not focal:
            continue
        count["B"] += 1

        def conflict(onset, index):
            return any(j != index and z <= t and abs(z-onset) <= 2_000_000
                       for z, j in marks[rec])

        history = [(z, j, b) for z, j, b in recs[rec] if t-10*S <= z < t]
        a = [(z, j) for z, j, b in history if not b and z >= t-4*S]
        b = [z for z, _, is_b in history if is_b]
        k = t//(S//10)
        if not a:
            count["no A"] += 1
        elif conflict(t, i) or any(conflict(z, j) for z, j in a):
            count["conflict"] += 1
        elif motion(k) is None:
            count["coverage"] += 1
        elif t < next_ok:
            count["overlap"] += 1
        else:
            next_ok = t+2_200_000_000
            u, prior = max(a)
            context = (len(a), sum(z >= t-4*S for z in b),
                       (t-max(b))/S if b else 10)
            windows = {s: motion(k+s) for s in (0, -61, -10, 10)}
            rows.append(Entry(tag, rec, i, prior, (t-u)/S, context, windows))
            count["fresh" if t-u <= S else "older"] += 1
    print(tag, dict(count))
    return rows


def predict(x, y, train, test):
    mu, sd = x[train].mean(0), x[train].std(0)
    z = (x-mu)/np.where(sd > 0, sd, 1)
    a = z[train]
    intercept = y[train].mean()
    w = np.linalg.solve(a.T@a+10*np.eye(a.shape[1]), a.T@(y[train]-intercept))
    return intercept+z[test]@w, w[-1]


def evaluate(entries, offset, details):
    events = [r for r in entries if r.motion[offset] is not None]
    tags = np.array([r.tag for r in events])
    fresh = np.array([float(r.age <= 1) for r in events])
    records = defaultdict(list)
    for i, r in enumerate(events):
        records[r.tag, r.rec].append(i)
    print("offset", offset, "events", len(events), "recordings", len(records),
          "mixed recordings", sum(len(set(fresh[g])) > 1 for g in records.values()))
    y, *features = np.array([r.motion[offset]+r.context for r in events]).T
    x = np.column_stack(features)
    dev = tags != "103a"
    folds = [(tag, dev & (tags != tag), tags == tag) for tag in TAGS if tag in tags]
    baseline = np.empty(len(y))
    for _, train, test in folds:
        baseline[test], _ = predict(x, y, train, test)
    base_loss = (baseline-y)**2

    def compare(labels, verbose=False):
        updated = np.empty(len(y))
        full = np.column_stack((x, labels))
        results = []
        for tag, train, test in folds:
            updated[test], beta = predict(full, y, train, test)
            b = base_loss[test].mean()
            u = np.mean((updated[test]-y[test])**2)
            results.append([b, u])
            if verbose:
                print(tag, test.sum(), "fresh", int(labels[test].sum()), "beta", round(beta, 5),
                      "MSE", f"{b:.7f} {u:.7f}", "wins",
                      int(sum((updated[test]-y[test])**2 < base_loss[test])))
        if verbose and details and offset == 0:
            for r, actual, old, new in zip(events, y, baseline, updated):
                print("trial", r.tag, r.rec, r.row, r.prior, r.age,
                      f"{actual:.9f} {old:.9f} {new:.9f} {(old-actual)**2-(new-actual)**2:+.9f}")
        return np.array(results)

    if not folds or folds[-1][0] != "103a":
        raise ValueError("No transfer support")
    scores = compare(fresh, True)
    avg = np.stack((scores[:-1].mean(0), scores[-1]))
    savings = avg[:, 0]-avg[:, 1]
    print("development / transfer", avg, "saved", savings, "relative", savings/avg[:, 0])
    if offset == 0:
        g = scores[:-1, 0]-scores[:-1, 1]
        print("omit one test date", (g.sum()-g)/(len(g)-1))
        rng = np.random.default_rng(36)
        extreme = np.zeros(2, dtype=int)
        groups = [v for v in records.values() if len(set(fresh[v])) > 1]
        for _ in range(999):
            labels = fresh.copy()
            for group in groups:
                labels[group] = np.roll(fresh[group], rng.integers(len(group)))
            other = compare(labels)
            gains = other[:, 0]-other[:, 1]
            extreme += np.array([gains[:-1].mean(), gains[-1]]) >= savings-1e-12
        print("rotation tails", (1+extreme)/1000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    data = calls(args.root)
    entries = [r for tag in TAGS for r in select(args.root, tag, data[tag])]
    for offset in (0, -61, -10, 10):
        evaluate(entries, offset, args.details)
