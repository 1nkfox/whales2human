"""Check T-837 --rows output against source with independent selection and fits."""
import argparse
import csv
import math
import runpy
from bisect import bisect_right
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, pairwise
from pathlib import Path

import numpy as np
import xlrd
from scipy.io import loadmat
from scipy.optimize import minimize
from scipy.special import expit

TRAIN = "106a 114b 119b 061b 078a 085a 090b".split()
TEST = "091b 097a 100b 103a 115b 134a".split()
END = dict(zip(TRAIN, (30655, 23390, 31620, 26830, 35600, 34260, 32485)))
MAY = ["140", "143"]
MS = 1000000
S = MS*1000


def ticks(x):
    return round(float(x)*S)


def source(root):
    # Hashes and identities checked by the generating command. Reparse from scratch.
    records = defaultdict(dict)
    wrong = set()
    with (root/"retag.csv").open(encoding="utf-8-sig", newline="") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            if r["Tag"][2:5] == "133":
                continue
            ts = [ticks(r["TsTo"])]
            for j in range(1, min(int(float(r["nClicks"])), 41)):
                ts.append(ts[-1]+ticks(r["ICI"+str(j)]))
            if len(ts) != float(r["nClicks"]):
                wrong.add((r["REC"], n))
            records[r["REC"]][n] = int(r["Whale"]) == 1, ts

    for tag, numbers in {"140a": [2, 3, 15, 16],
                         "140b": [7, 8, 11, 12, 13, 14, 19, 21, 25, 26, 27, 28, 30, 31, 33, 36, 38],
                         "143a": range(1, 10)}.items():
        for num in numbers:
            f = root/"S04"/f"sw{tag}_Coda_{num}.xls"
            sheet = xlrd.open_workbook(str(f)).sheets()[0]
            if all(z in (0, 1) for z in sheet.col_values(1)[1:]):
                for n in range(1, sheet.nrows):
                    cells = sheet.row_values(n)
                    records[f.stem][n+1] = (cells[1] == 1, [ticks(z) for z in cells[4:] if z != ""])

    by_day = defaultdict(list)
    for name, rec in records.items():
        for i, (b, ts) in rec.items():
            others = [z for j, (_, marks) in rec.items() if j != i for z in marks]
            if len(ts) < 2 or any(x >= y for x, y in pairwise(ts)):
                wrong.add((name, i))
                continue
            if any(abs(z-ts[0]) <= 2*MS for z in others):
                wrong.add((name, i))
            if b and len(ts) >= 4:
                by_day[name[:5], len(ts)].append((name, i, ts))
    for group in by_day.values():
        for (a, i, x), (b, j, y) in combinations(group, 2):
            if a[:6] != b[:6] and np.max(np.abs(np.diff(np.subtract(x, y)))) <= 2*MS:
                wrong.update([(a, i), (b, j)])
    return records, wrong


def rebuild(root, records, wrong):
    skip = {"sw140b_Coda_"+str(i) for i in (19, 21, 26, 27)} | {"sw143a_Coda_8"}
    result = {}
    for day in TRAIN+TEST+MAY:
        if day not in MAY:
            file, = (root/"S06").glob(f"sw??_{day}prh*.mat")
            sensor = loadmat(file, squeeze_me=True, variable_names=["fs", "A", "pitch", "p"])
            fs = float(sensor["fs"])
        for name, rec in records.items():
            if not name.startswith("sw"+day) or name in skip:
                continue
            a, b = [sorted((ts[0], i) for i, (v, ts) in rec.items() if v == who)
                    for who in (False, True)]
            starts = [t for t, _ in b]
            timers = sorted((2*y-x, j, i) for (x, i), (y, j) in pairwise(a)
                            if 1.5*S <= y-x <= 8*S)
            end = -math.inf
            for p, j, i in timers:
                if p < end:
                    continue
                end = t = p+500*MS
                k = bisect_right(starts, t)
                if not 0 < k < len(b) or not S <= t-starts[k-1] <= 8*S or starts[k]-t > 8*S:
                    continue
                stop, target = b[k]
                ids = [h for h, (_, ts) in rec.items() if t-16*S <= ts[0] <= t]
                if any((name, h) in wrong for h in [i, j, target]+ids):
                    continue
                limit = t-750*MS
                recent = [v for v, _ in a if limit-8*S < v <= limit]
                prev = starts[k-1]
                age = (t-prev)/S
                two = k >= 2 and starts[k-2] >= t-16*S
                period = (prev-starts[k-2])/S if two else 4.
                marks = [v for h in ids if rec[h][0] for v in rec[h][1] if v <= t]
                x = [(p-rec[j][1][0])/S, (limit-max(recent))/S, len(recent), age, age*age,
                     period, int(two), abs(period-age), (t-max(marks))/S,
                     sum(v > t-S for v in marks), k-bisect_right(starts, t-8*S)]
                if day not in MAY:
                    q = int(t*fs/S)
                    if q >= min(len(sensor["p"]), (END.get(day, math.inf)-30)*fs) or q < 2*fs:
                        continue
                    lo = q-int(2*fs)
                    depth, tilt = sensor["p"], sensor["pitch"]
                    power = sum(math.dist(u, v)**2 for u, v in pairwise(sensor["A"][lo:q+1]))
                    x.extend([math.log1p(max(0, depth[q])), tilt[q], depth[q]-depth[lo],
                              tilt[q]-tilt[lo], math.log(max(1e-6, math.sqrt(power/(q-lo))))])
                    if not np.isfinite(x).all():
                        continue
                inside = [h for v, h in a if limit < v <= t-250*MS]
                seen = [sum(z <= t for z in rec[h][1]) for h in inside]
                third = min((rec[h][1][2] for h in inside if len(rec[h][1]) >= 3), default=math.inf)
                clean = max(recent) == rec[j][1][0] and max(marks) < limit
                labels = [b[k-1][1], ",".join(map(str, inside)) or "-", target, bool(inside),
                          stop <= end+500*MS, clean, max(seen, default=0) >= 2, third <= t,
                          third+100*MS <= t, third+100*MS < stop]
                result[day, name, i, j] = x, labels, third-stop
    return result

def refit(data, group):
    training = [k for k in data if k[0] in TRAIN and k[0] != group]
    testing = [k for k in data if k[0] == group]
    n = len(training)
    features = np.asarray([data[k][0][:11 if group in MAY else 16]+[data[k][1][3]]
                           for k in training+testing])
    y = np.array([data[k][1][4] for k in training], int)
    z = features-features[:n].mean(0)
    z /= np.maximum(np.sqrt(np.mean(z[:n]**2, axis=0)), 1e-10)
    probabilities = []
    for m in (z[:, :-1], z):
        design = np.c_[m, np.ones(len(m))]

        def objective(w):
            h = design[:n] @ w
            cost = np.logaddexp(0, (1-2*y)*h).sum() + 5*(w[:-1] @ w[:-1])
            grad = design[:n].T @ (expit(h)-y) + 10*np.r_[w[:-1], 0.]
            return cost, grad

        sol = minimize(objective, np.zeros(design.shape[1]), jac=True, method="BFGS",
                       options={"gtol": 1e-9})
        assert np.max(abs(sol.jac)) < 1e-5
        probabilities.append(expit(design[n:] @ sol.x))
    return dict(zip(testing, zip(*probabilities)))


def check(root, output, audio):
    records, wrong = source(root)
    data = rebuild(root, records, wrong)
    predicted = {}
    for group in TRAIN+TEST+MAY:
        predicted.update(refit(data, group))
    error, savings, audio_cases = [], {}, []
    for line in output.read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("row "):
            continue
        _, day, name, i, j, prev, arrivals, target, x, y, base, update, gain, *checks = line.split()
        key = day, name, int(i), int(j)
        assert key not in savings
        assert data[key][1] == [int(prev), arrivals, int(target), int(x), int(y), *map(int, checks)], key
        p, q = predicted[key]
        saving = math.log(q/p if int(y) else (1-q)/(1-p))
        error.extend([abs(p-float(base)), abs(q-float(update)), abs(saving-float(gain))])
        savings[key] = saving
        if day in MAY and int(x):
            audio_cases.append((key, int(arrivals), int(target), int(y)))
    assert set(savings) == set(data) and max(error) < 1e-6
    print("Verified clocks, labels, probabilities and savings", len(data), "max error", max(error))
    with (root/"retag.csv").open(encoding="utf-8-sig", newline="") as f:
        roles = {i: r["Whale"] for i, r in enumerate(csv.DictReader(f), 2)}
    for days in (TRAIN, TEST, MAY):
        keys = [k for k in data if k[0] in days]
        hits = [k for k in keys if all(data[k][1][3:5])]
        print(days[0], "marked hits", len(hits), "before third", sum(data[k][2] > 0 for k in hits),
              "before third + 100 ms", sum(data[k][2] > -100*MS for k in hits),
              "third after B by ms", sorted(round(data[k][2]/MS, 2)
                                            for k in hits if data[k][2] > 0))
        # All n**n ordered resamples of n fixed date scores, without refitting.
        means = [np.mean([savings[k] for k in keys if k[0] == d]) for d in days]
        samples = np.zeros(1)
        for _ in days:
            samples = np.add.outer(samples, means).ravel()
        print("resampled means", np.quantile(samples/len(days), [.025, .975]))
        if days != MAY:
            flagged = [k for k in keys if data[k][1][3]]
            same = [k for k in flagged if len({roles[h] for h in
                    [*k[2:], *map(int, data[k][1][1].split(","))]}) == 1]
            print("same other role", len(same), "/", len(flagged), "hits", sum(k in hits for k in same))
        for day in days:
            trial = [k for k in keys if k[0] == day]
            clean = [k for k in trial if data[k][1][5]]
            arm = [sum(savings[k] for k in trial if data[k][1][3] == v)/len(trial) for v in (0, 1)]
            print(day, "blank, marked contributions", *map(float, arm), "clean hits by arm",
                  *[sum(data[k][1][4] for k in clean if data[k][1][3] == v) for v in (0, 1)])
            if day in MAY:
                for name in sorted({k[1] for k in trial}):
                    print("omit", name, np.mean([savings[k] for k in trial if k[1] != name]))
    if audio:
        # Reuse T-108 unchanged for the offline pulse audit only.
        earlier = runpy.run_path(str(Path(__file__).with_name("early_entry.py")))
        calls, cases, gains = {}, [], []
        for (day, name, i, j), a, b, hit in audio_cases:
            date = "20180520" if day == "140" else "20180523"
            calls[date, name] = records[name]
            cases.append(earlier["Case"](date, name, j, b, a, [], hit))
            gains.append(savings[day, name, i, j])
        earlier["audio"](root, calls, cases, gains)
        compare_audio(root, earlier, calls, cases)


def compare_audio(root, earlier, calls, cases):
    """Descriptive checks after seeing May. No waveform is used in a prediction."""
    import soundfile as sf
    from scipy import signal, ndimage

    sos = signal.butter(4, [3000, 20000], fs=60000, btype="bandpass", output="sos")

    def peak(f, t):
        k = round(60000*t/S)
        f.seek(k-1800)
        x = signal.sosfiltfilt(sos, f.read(3600))
        energy = ndimage.uniform_filter1d(x*x, 15)
        j = 1680+np.argmax(energy[1680:1921])
        if energy[j] <= 0 or energy[j] < 16*np.median(energy):
            return None
        return k+j-1800

    for c in cases:
        if not c.y:
            continue
        sheet = calls[c.day, c.rec]
        a = sheet[c.entrant][1]
        b = sheet[c.target][1]
        decoys = [earlier["Case"](c.day, c.rec, c.anchor, i, c.entrant, [], False)
                  for i, (is_b, ts) in sheet.items()
                  if is_b and i != c.target and abs(ts[0]-a[0]) >= 2*S]
        log = StringIO()
        with redirect_stdout(log):
            earlier["audio"](root, calls, decoys, np.zeros(len(decoys)))
        lines = log.getvalue().splitlines()
        assert len(lines) == len(decoys)
        with sf.SoundFile(root/"S04"/(c.rec+".flac")) as f:
            u, v = peak(f, a[2]), peak(f, b[0])
        print("audit", c.rec, c.entrant, c.target, "other passes",
              sum(z.endswith(" pass") for z in lines), "/", len(lines),
              "third minus B, ms, marks / peaks", round((a[2]-b[0])/MS, 2),
              "weak" if u is None or v is None else round((u-v)/60, 2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--audio", action="store_true")
    options = parser.parse_args()
    check(options.root, options.output, options.audio)
