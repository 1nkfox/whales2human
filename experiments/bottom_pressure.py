"""T02 #70. Received pressure and irregular sonar returns at three bottom recorders."""
import argparse
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from statistics import median

import numpy as np
from scipy import ndimage, signal
import soundfile as sf

RATE = 50000
MS = RATE//1000
START = {"2023-12-29": 0, "2023-12-18": 240, "2023-12-19": 300,
         "2023-12-22": 300, "2024-01-04": 180}
DB = 10**(6/20)


@dataclass
class Peak:
    t: int
    rms: float
    ratio: float


def peaks(path, digest, start):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"Check release of {path.name}")
    sos = signal.butter(4, (4000, 20000), "bandpass", fs=4*RATE, output="sos")
    n = 600-start
    y = np.empty((3, n*RATE))
    state = np.zeros((len(sos), 3, 2))
    with sf.SoundFile(path) as f:
        if f.samplerate != 4*RATE or len(f) != 600*f.samplerate or f.channels != 7:
            raise ValueError(path.name)
        f.seek(start*f.samplerate)
        for j, x in enumerate(f.blocks(blocksize=f.samplerate, dtype="float32")):
            z, state = signal.sosfilt(sos, x[:, :3].T, zi=state)
            y[:, j*RATE:(j+1)*RATE] = z[:, ::4]
    channels = []
    step = RATE//10
    for s in y:
        r = np.sqrt(np.maximum(0, ndimage.uniform_filter1d(s*s, 25)))
        noise = [np.median(r[i:i+RATE]) for i in range(0, len(r)-RATE, step)]
        maxima = np.flatnonzero(ndimage.maximum_filter1d(r, 50*MS+1) == r)
        items = []
        for j in map(int, maxima):
            if 11*step <= j < len(r)-step:
                bg = noise[(j-RATE-13)//step]
                if r[j] >= 2.8*bg > 0:
                    items.append(Peak(j+start*RATE, float(r[j]), float(r[j]/bg)))
        channels.append(items)
    return channels


@dataclass
class Triple:
    t: int
    x: int
    y: int
    level: tuple
    weak: bool

    @property
    def times(self):
        return self.t, self.t+self.x, self.t+self.y


def tracks(channels, count):
    """Match only to past delays. Never use a forecast to pick the next pulse."""
    ref, second, third = channels
    xp, yp = [p.t for p in second], [p.t for p in third]
    active, paths = {}, {}
    occupied = [set(), set()]
    for p in ref:
        t = p.t
        active = {k: v for k, v in active.items() if t-v[-1].t <= 2*RATE}
        triples = []
        for u in second[bisect_left(xp, t-221*MS):bisect_right(xp, t+221*MS)]:
            if u.t in occupied[0]:
                continue
            for v in third[bisect_left(yp, t-200*MS):bisect_right(yp, t+200*MS)]:
                if v.t in occupied[1] or abs(v.t-u.t) > 207*MS:
                    continue
                triples.append(Triple(t, u.t-t, v.t-t, (p.rms, u.rms, v.rms),
                                      min(p.ratio, u.ratio, v.ratio) < 5))
        if not triples:
            count["no triple"] += 1
            continue
        count["candidates"] += len(triples)
        matches = [(len(path), k, q) for k, path in active.items() for q in triples
                   if abs(q.x-path[-1].x) <= 3*MS and abs(q.y-path[-1].y) <= 3*MS]
        winner = None
        if matches:
            longest = max(n for n, _, _ in matches)
            best = [(k, q) for n, k, q in matches if n == longest]
            if len(best) == 1:
                winner, new = best[0]
            else:
                count["ties"] += 1
            for _, k, _ in matches:
                if k != winner:
                    active.pop(k, None)
        if winner is None:
            for q in triples:
                key = len(paths)
                active[key] = paths[key] = [q]
        else:
            active[winner].append(new)
            for q in active[winner][-2:]:
                occupied[0].add(q.t+q.x)
                occupied[1].add(q.t+q.y)
            # Other hypotheses using those same observations cannot mature.
            for k, seq in list(active.items()):
                if k != winner and len(seq) == 1:
                    q = seq[0]
                    if (q.t == active[winner][0].t or q.t+q.x in occupied[0]
                            or q.t+q.y in occupied[1]):
                        del active[k]
            count["extensions"] += 1
            yield t, winner, active
    count["confirmed paths"] = sum(len(v) >= 2 for v in paths.values())


def period(s):
    if len(s) < 4:
        return None
    gaps = [b.t-a.t for a, b in pairwise(s[-4:])]
    m = median(gaps)
    if min(gaps) >= 350*MS and max(gaps) <= 1500*MS and all(20*abs(g-m) <= 3*m for g in gaps):
        return m


def distinct(a, b):
    for p in a:
        for q in b:
            if max(abs(p.x-q.x), abs(p.y-q.y)) < 12*MS:
                return False
            if any(i == j for i, j in zip(p.times, q.times)):
                return False
    offsets = sorted(p.t-q.t for p in a for q in b)
    return all(v-u > 8*MS for u, v in zip(offsets, offsets[2:]))


def rises(s):
    if len(s) < 4:
        return 0
    return sum(last >= DB*median([a, b, c]) for a, b, c, last in
               zip(*(q.level for q in s[-4:])))


@dataclass
class Forecast:
    day: str
    aid: int
    bid: int
    a: Triple
    b: Triple
    m: int
    ra: int
    rb: int
    before: int
    base: float
    status: str = "missing"
    gap: int = 0


def issue(channels, day, count):
    reference = [p.t for p in channels[0]]
    pending, rows = {}, []
    for t, k, active in tracks(channels, count):
        b = active[k]
        if k in pending:
            r = pending.pop(k)
            r.gap = t-r.b.t
            if r.gap <= 250*MS:
                r.status = "early"
            elif not all(j > i for i, j in zip(r.a.times, b[-1].times)):
                r.status = "order"
            else:
                r.status = "verified"
        if t >= 600*RATE-2500*MS:
            count["edge"] += 1
            continue
        m = period(b)
        if m is None:
            count["no regular B"] += 1
            continue
        choices = [(s[-1].t, j) for j, s in active.items()
                   if b[-2].t < s[-1].t < t and period(s)
                   and distinct(s[-4:], b[-4:])]
        if not choices:
            count["no separate A"] += 1
            continue
        _, j = max(choices)
        a = active[j]
        busy = bisect_left(reference, t)-bisect_left(reference, t-2*RATE) >= 6
        uneven = any(20*abs(v.t-u.t-m) > m for u, v in pairwise(b[-4:]))
        base = .1*(1+busy+uneven+b[-1].weak)
        r = Forecast(day, j, k, a[-1], b[-1], m, rises(a), rises(b), rises(a[:-1]), base)
        rows.append(r)
        pending[k] = r
    count.update(r.status for r in rows)
    return rows


def summarize(rows, rng, dev_rate):
    cases = [r for r in rows if r.status == "verified"]
    print("issued", len(rows), "rises", sum(r.ra >= 2 for r in rows), "verified", len(cases))
    if not cases:
        return None
    gap = np.array([r.gap for r in cases])
    m = np.array([r.m for r in cases])
    y = (abs(gap-m)*10 > m).astype(float)
    base = np.array([r.base for r in cases])
    cue = np.array([r.ra >= 2 for r in cases])
    brier = (base-y)**2

    def saving(c):
        return brier-(base+.1*c-y)**2

    g = saving(cue)
    print("breaks/total ordinary,rise",
          [(int(y[cue == v].sum()), int(sum(cue == v))) for v in (False, True)])
    preds = [base, base+.1*cue, base+.1*np.array([r.rb >= 2 for r in cases]),
             base+.1*np.array([r.before >= 2 for r in cases])]
    print("Brier base, A, B, prior A", [round(float(np.mean((p-y)**2)), 7) for p in preds])
    if dev_rate is not None:
        print("constant development Brier", np.mean((y-dev_rate)**2))
    print("break rate", y.mean(), "paths A/B", len(set(r.aid for r in cases)),
          len(set(r.bid for r in cases)))
    groups = defaultdict(list)
    for i, r in enumerate(cases):
        groups[r.b.t//(60*RATE)].append(i)
    print("mixed minutes", sum(len(set(cue[v])) == 2 for v in groups.values()))
    shifts = np.tile(cue, (999, 1))
    for v in groups.values():
        idx = np.arange(len(v))-rng.integers(len(v), size=(999, 1))
        shifts[:, v] = cue[v][idx % len(v)]
    null = saving(shifts).mean(1)
    keep = (10*gap < 18*m) | (10*gap > 22*m)
    strict = saving(np.array([r.ra == 3 for r in cases]))
    print("gain", g.mean(), "unanimous", strict.mean(), "exclude doubled", sum(keep),
          g[keep].mean() if any(keep) else "NA")
    return g.mean(), null, y.mean()


def main(root, transfer, details):
    manifest = Path(__file__).with_name("bottom-pressure.sha256")
    inputs = {n[:10]: (root/n, digest) for digest, n in
              (s.split() for s in manifest.read_text().splitlines())}
    rng = np.random.default_rng(68)
    rate, held = None, []
    for i, (day, start) in enumerate(START.items()):
        if i and not transfer:
            break
        c = peaks(*inputs[day], start)
        count = Counter()
        rows = issue(c, day, count)
        print(day, "peaks", list(map(len, c)), dict(count), flush=True)
        if details:
            for r in rows:
                print("trial", day, r.aid, r.bid, *r.a.times, *r.b.times, r.m,
                      r.ra, r.rb, r.before, round(r.base, 2), r.status, r.gap)
        result = summarize(rows, rng, rate)
        if result is None:
            continue
        if not i:
            rate = result[2]
        else:
            held.append(result)
    if transfer:
        if not held:
            print("transfer undefined")
            return
        g, null, _ = zip(*held)
        print("transfer dates", len(g), "gain", np.mean(g), "rotation tail",
              (1+sum(np.mean(null, axis=0) >= np.mean(g)-1e-12))/1000)
        if len(g) > 1:
            print("omit one date", (sum(g)-np.array(g))/(len(g)-1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--transfer", action="store_true")
    args = parser.parse_args()
    main(args.root, args.transfer, args.details)
