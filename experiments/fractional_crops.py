"""T-126. Search a millisecond grid for peak alignment, without behavior labels."""
import argparse
from pathlib import Path
from runpy import run_path

import numpy as np
import soundfile as sf
import xlrd
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, sosfilt

# Use the released checksums, TOA reader and source-day split from #126.
original = run_path(str(Path(__file__).with_name("coda_sonar.py")))
checked = original["checked"]
S, MS, FS = 10**9, 10**6, 96000
STEP = FS // 1000
RADIUS = STEP * 2
OFFSETS = np.arange(-5, 6) * STEP * 50


def load_audio(root, name):
    audio, fs = sf.read(checked(root, f"Remote/{name}.WAV"))
    assert fs == FS and audio.ndim == 1
    bands = butter(4, [2000, 20000], btype="bandpass", fs=fs, output="sos")
    signal = np.abs(sosfilt(bands, audio))
    peaks = maximum_filter1d(signal, size=2*RADIUS+1)
    # Lookup for any eligible mark. A tie with even one rival loses.
    win = np.zeros(len(audio), dtype=bool)
    a, b = 252*STEP, len(audio)-252*STEP+1
    win[a:b] = True
    for delta in OFFSETS[OFFSETS != 0]:
        win[a:b] &= peaks[a:b] > peaks[a+delta:b+delta]
    return signal, peaks, win


def summarize(signal, peaks, mid, parity, crop, labels=None):
    """Direct check of candidate heights and of contact between closed windows."""
    levels = peaks[mid[:, None]+OFFSETS]
    first = levels == levels.max(axis=1, keepdims=True)
    first[first.sum(axis=1) != 1] = False
    odd = parity == 1
    delta = np.abs(mid[odd, None]-mid[~odd])
    # Differences of two rival offsets range from -500 to +500 ms in 50 ms steps.
    nearest = np.minimum(np.rint(delta/(50*STEP)), 10).astype(int) * 50*STEP
    clean = odd.copy()
    clean[odd] = (np.abs(delta-nearest) > 2*RADIUS).all(axis=1)

    def tally(mask):
        counts = first[mask].sum(axis=0)
        n, h, rival = int(mask.sum()), counts[5], np.delete(counts, 5).max()
        return f"{h}/{n}", rival, n >= 10 and 2*h >= n and h > rival

    even, _, _ = tally(~odd)
    test, rival, passed = tally(odd)
    disjoint, other, guard = tally(clean)
    passed = passed and 2*first[~odd, 5].sum() >= (~odd).sum()
    if labels is not None:
        for (t, row, _), p, o, w, g in zip(labels, mid, odd, first, clean):
            peak = p-RADIUS + signal[p-RADIUS:p+RADIUS+1].argmax()
            lag = (w.argmax()-5)*50 if w.any() else "tie"
            print("mark", row, t//S, crop, "odd" if o else "even", peak, lag, int(g))
        for side, mask in (("even", ~odd), ("odd", odd), ("disjoint", clean)):
            ids = np.flatnonzero(mask & first[:, 5])
            pos = {p-RADIUS + signal[p-RADIUS:p+RADIUS+1].argmax() for p in mid[ids]}
            print("distinct", side, len(ids), len(pos), len({labels[i][0]//S for i in ids}))
    return bool(passed), bool(guard), (even, test, rival, disjoint, other)


def search(kind, key, rows, audio, details):
    signal, peaks, win = audio
    ts = np.array([r[0] for r in rows])
    parity = ts//S % 2
    at = np.rint(ts*FS/S).astype(int)
    # Crop bounds are inclusive in ms, from 0.252 <= t-crop < length-0.252.
    lo = np.maximum(0, ((ts+252*MS)*FS-len(win)*S)//(MS*FS)+1)
    hi = (ts-252*MS)//MS
    size = int(ts.max()//MS+1)
    cover = np.zeros((2, size+1), dtype=np.int32)
    np.add.at(cover, (parity, lo), 1)
    np.add.at(cover, (parity, hi+1), -1)
    n, m = np.cumsum(cover[:, :-1], axis=1)
    grid = np.flatnonzero((n >= 10) & (m >= 10))
    if not len(grid):
        print(kind, key, "unsupported")
        return False, False, None

    def hits(side):
        total = np.zeros(size, dtype=np.int32)
        for a, b, p in zip(lo[side], hi[side], at[side]):
            # Each further millisecond moves the mark 96 samples earlier.
            if b >= a:
                total[a:b+1] += win[p-b*STEP:p-a*STEP+1:STEP][::-1]
        return total

    fit = hits(parity == 0)
    def choose(candidates):
        count = n[candidates]
        score = (fit[candidates]-count/11)/np.sqrt(count)
        return candidates[score == score.max()]

    best = choose(grid)
    crop = int(best[0])
    whole = grid[grid % 1000 == 0]
    integer = int(choose(whole)[0]) if len(whole) else None
    # Only now look up odd wins. The ceiling must never replace the pick.
    test = hits(parity == 1)
    half = grid[(2*fit[grid] >= n[grid]) & (2*test[grid] >= m[grid])]

    def assess(d, verbose=False):
        take = (lo <= d) & (d <= hi)
        mid = at[take]-d*STEP
        labels = [rows[j] for j in np.flatnonzero(take)] if verbose else None
        result = summarize(signal, peaks, mid, parity[take], d, labels)
        assert result[2][:2] == (f"{fit[d]}/{n[d]}", f"{test[d]}/{m[d]}")
        return result

    if kind == "match" and integer is not None:
        print("whole", key, len(whole), integer, *assess(integer)[2][:3])
    passed, guard, counts = assess(crop, details and kind == "match")
    ceiling = [int(d) for d in half if assess(d)[0]]
    print(kind, key, "marks", len(ts), "eligible", len(grid), "crop", crop,
          "ties", len(best), best[-1], "wins", *counts, "pass", int(passed),
          "guard", int(guard), "half", len(half), "ceiling", len(ceiling),
          "first/last", *([ceiling[0], ceiling[-1]] if ceiling else []))
    return passed, guard and best[-1]-crop <= 4, crop


def main(root, details):
    data = {}
    for split in ("dev", "reserve"):
        for (day, name, sheet), marks in original["first_clicks"](root, split).items():
            data[name] = day, sheet, sorted(marks)
    matches, rivals, recovered = {}, set(), []
    for name, (day, sheet, rows) in sorted(data.items()):
        audio = load_audio(root, name)
        key = f"{name[-3:]}/{day}/{sheet}"
        matches[name] = search("match", key, rows, audio, details)
        for other, (date, _, marks) in sorted(data.items()):
            if other == name:
                continue
            cell = f"{name[-3:]}/{day}<-{other[-3:]}/{date}"
            if search("wrong", cell, marks, audio, False)[0]:
                rivals.update((name, other))
        xls = xlrd.open_workbook(str(checked(root, f"Remote/{name}.xls"))).sheet_by_index(0)
        planted = sorted((round(t*S)+31371*MS, i+1, j) for i in range(xls.nrows)
                         for j, t in enumerate(xls.row_values(i)) if t != "")
        ok, _, shift = search("plant", key, planted, audio, False)
        if ok and abs(shift-31371) <= 2:
            recovered.append(name)
        del audio
    ok, _, d = matches["CETI23-225"]
    control = ok and abs(d-20000) <= 2
    new = [k for k, (passed, clear, shift) in matches.items() if k != "CETI23-225"
           and passed and clear and 2 < shift % 1000 < 998 and k not in rivals]
    print("control", control, "planted", len(recovered), "new", len(new), *new)
    for day in sorted({v[0] for v in data.values()}):
        left = [k for k in matches if k != "CETI23-225" and data[k][0] != day]
        print("omit", day, len(set(left) & set(new)), len(left))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    main(args.root, args.details)
