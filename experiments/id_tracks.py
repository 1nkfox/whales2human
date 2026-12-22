"""Offline cross-recorder event proposals. Never assigns an animal."""
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np
import soundfile as sf
import xlrd
from scipy.ndimage import maximum_filter1d
from scipy.signal import find_peaks

MS = 60
FILES = {
    "a15.xls": "15784ddca7b91745fc18204481eb48410d364f66e43b768788277e747941fc4d",
    "a16.xls": "2706d776de13d96da97ee740bcd3835fe5beb38d862cb53ce70e3f7814e99c09",
    "b19.xls": "899236241eaf8ebbba5df1648f170f94a2526aa5f1d841ba1b4874f18fd08aa6",
    "b21.xls": "c46ecc57ed14c8db3d431ca5daae0f24ffbe02e5961b6ce598ac75f64a693905",
    "b19.flac": "9066371a27f38d9aceedba0a9815ae30a6c04ac57f4dcf89d163ae49fe1817c1",
    "b21.flac": "8ce8a330d56a47679daf59c1a81f8d82de29700bc5ab2c5b61084bb8bf7d4802",
}


def verify(root):
    paths = {}
    for key, digest in FILES.items():
        path = root / f"sw140{key[0]}_Coda_{key[1:]}"
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected version of {path.name}")
        paths[key] = path
    return paths


def marks(path):
    sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
    rows = {}
    for i in range(1, sheet.nrows):
        row = sheet.row_values(i)
        n = int(row[0])
        times = np.rint(np.array(row[4:4+n], float) * MS * 1000).astype(int)
        if len(times) == n and n >= 4 and np.all(np.diff(times) > 0):
            rows[i+1] = times
        else:
            print("excluded", path.name, i+1)
    return rows


def triples(prefix, audio, reverse):
    x, rate = sf.read(audio)
    if rate != MS * 1000 or x.ndim != 1:
        raise ValueError("Expected mono 60 kHz")
    x = abs(x)
    rms = np.sqrt(np.mean(x*x))
    if not rms:
        raise ValueError("Silent clip")
    local = maximum_filter1d(x, 2*MS+1)
    peaks, _ = find_peaks(x, height=4*rms)
    out = {}
    for row, (a, b, c) in prefix.items():
        middle = c-b if reverse else b-a
        start = peaks[(peaks >= MS) & (peaks+c-a+MS < len(x))]
        levels = np.array([x[start], local[start+middle], local[start+c-a]])
        strength = levels.min(axis=0) / rms
        ok = (strength >= 4) & (levels.max(axis=0) < .999)
        out[row] = start[ok]-a, strength[ok]
    return out


def select(candidates):
    solo, joint = {}, {}
    for row, (delay, strength) in candidates.items():
        if not len(delay):
            continue
        best = strength.argmax()
        solo[row] = strength[best], delay[best]
        votes = np.zeros(len(delay), int)
        for other, (offsets, _) in candidates.items():
            if row != other:
                left = offsets.searchsorted(delay-15*MS)
                right = offsets.searchsorted(delay+15*MS, side="right")
                votes += right > left
        ranked = np.where(votes >= 2, strength, 0)
        best = ranked.argmax()
        rival = ranked[abs(delay-delay[best]) > 2*MS].max(initial=0)
        if ranked[best] > 0 and ranked[best] >= 1.25*rival:
            joint[row] = ranked[best], delay[best]
    top = sorted(solo, key=lambda i: -solo[i][0])[:len(joint)]
    return {"solo": solo, "matched": {i: solo[i] for i in top}, "joint": joint}


def score(methods, source, target):
    for method, calls in methods.items():
        hits = 0
        for row, (strength, delay) in calls.items():
            translated = source[row]+delay
            links = [j for j, t in target.items() if len(t) == len(translated)
                     and np.max(abs(t-translated)) <= 2*MS]
            hits += len(links) == 1
            print(method, row, int(delay), round(float(strength), 2), links)
        print("summary", method, hits, len(calls), len(source),
              "abstain", sorted(source.keys()-calls.keys()))


def main(root):
    paths = verify(root)
    locked = []
    for a, b, other in [("a15", "b19", "b21"), ("a16", "b21", "b19")]:
        source = marks(paths[a+".xls"])
        prefix = {i: t[:3].copy() for i, t in source.items()}
        for arm, clip in [("real", b), ("reverse", b), ("swap", other)]:
            candidates = triples(prefix, paths[clip+".flac"], arm == "reverse")
            locked.append((arm, a, clip, select(candidates), source))
    for arm, a, clip, methods, source in locked:
        print(arm, a, clip)
        score(methods, source, marks(paths[clip+".xls"]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
