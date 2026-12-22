"""Find and undo a wrong sign on one magnetometer axis in three S06 files.

  repair.py check DATA            dip of every file, and the best of 48 axis changes
  repair.py write DATA OUT [mag|acc]   three repaired files, links to the other 24
  repair.py patch DATA OUT COPY        put the checksums of the repaired files into a copy of experiments/
DATA holds the 27 sw*prh*.mat files of Jacobs et al. v2. Needs NumPy and SciPy.
"""
import sys
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path

import numpy as np
from scipy.io import loadmat, savemat

BROKEN = ("sw14_106b", "sw14_114b", "sw14_119b")


def unit(x):
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def frame(a, m):
    x = unit(a)
    y = unit(np.cross(x, unit(m)))
    return np.stack([x, y, np.cross(x, y)], -1)


def conversion(d):
    """The rotation from tag to whale that the authors applied, sample by sample."""
    C = np.einsum("nij,nkj->nik", frame(d["Aw"], d["Mw"]), frame(d["A"], d["M"]))
    miss = [np.linalg.norm(np.einsum("nij,nj->ni", C, d[a]) - d[b], axis=1) / np.linalg.norm(d[b], axis=1)
            for a, b in (("A", "Aw"), ("M", "Mw"))]
    return C, np.maximum(*miss)


def angles(Aw, Mw):
    """Pitch, roll and heading by the formula that reproduces the published ones."""
    pitch = np.arcsin(np.clip(unit(Aw)[:, 0], -1, 1))
    roll = np.arctan2(Aw[:, 1], Aw[:, 2])
    cp, sp, cr, sr = np.cos(pitch), np.sin(pitch), np.cos(roll), np.sin(roll)
    x = Mw[:, 0] * cp - Mw[:, 1] * sr * sp - Mw[:, 2] * cr * sp
    y = Mw[:, 1] * cr - Mw[:, 2] * sr
    return pitch, roll, np.arctan2(-y, x)


def dip(a, m):
    return np.degrees(np.arcsin(np.clip(np.sum(unit(a) * unit(m), axis=1), -1, 1)))


def spread(x):
    lo, mid, hi = np.percentile(x, [25, 50, 75])
    return mid, hi - lo


def steady(d):
    """Samples below 50 m with little acceleration beyond gravity."""
    g = np.linalg.norm(d["A"], axis=1)
    ok = np.isfinite(d["A"]).all(1) & np.isfinite(d["M"]).all(1) & (d["p"].ravel() > 50)
    return ok & (abs(g - np.median(g[ok])) < .05 * np.median(g[ok]))


def check(files):
    changes = [(o, s) for o in permutations(range(3)) for s in product((1, -1), repeat=3)]
    print("file       field spread %  dip (middle half)   best of 48 changes: dip (middle half)   runner-up")
    for f in files:
        d = loadmat(f)
        k = steady(d)
        a, m = d["A"][k][::5], d["M"][k][::5]
        now = spread(dip(a, m))
        size = np.linalg.norm(m, axis=1)
        tried = sorted((spread(dip(a, m[:, o] * s))[1], spread(dip(a, m[:, o] * s))[0], o, s) for o, s in changes)
        # Turning all three signs only turns the sign of the dip, so list one of each such pair.
        tried = [t for t in tried if t[1] < 0]
        b, r = tried[:2]
        print(f"{f.name[:9]}  {100 * (np.subtract(*np.percentile(size, [75, 25])) / np.median(size)):6.1f}        "
              f"{now[0]:6.1f} ({now[1]:4.1f})      axes {b[2]} signs {b[3]}: {b[1]:6.1f} ({b[0]:4.1f})   ({r[0]:4.1f})")


def repair(d, axis="mag"):
    """Turn the first magnetometer axis and compute Mw and heading again. With axis "acc" blame the accelerometer instead."""
    C, miss = conversion(d)
    old = [d[k].ravel().copy() for k in ("pitch", "roll", "head")]
    same = max(np.nanpercentile(abs(np.angle(np.exp(1j * (u - v)))), 99.9) for u, v in zip(old, angles(d["Aw"], d["Mw"])))
    d["Mw"] = np.einsum("nij,nj->ni", C, d["M"] * [-1, 1, 1])
    if axis == "mag":
        d["M"] = d["M"] * [-1, 1, 1]
    else:
        # The authors fitted C to make pitch and roll look right. With a wrong sign in A
        # that fit can only succeed for the whale's mirror image, so exchange left and right.
        d["A"] = d["A"] * [-1, 1, 1]
        d["Aw"], d["Mw"] = d["Aw"] * [1, -1, 1], d["Mw"] * [1, -1, 1]
    for k, v in zip(("pitch", "roll", "head"), angles(d["Aw"], d["Mw"])):
        d[k] = v.reshape(d[k].shape)
    return old[2], np.nanmax(miss), same


def write(files, out, axis):
    """Repaired copies of the three files and links to the others, so that OUT can stand in for DATA"""
    out.mkdir(parents=True, exist_ok=True)
    for f in files:
        new = out / f.name
        new.unlink(missing_ok=True)
        if f.name[:9] not in BROKEN:
            new.symlink_to(f.resolve())
            continue
        d = {k: v for k, v in loadmat(f).items() if not k.startswith("__")}
        head, miss, same = repair(d, axis)
        savemat(new, d)
        deep = (d["p"].ravel() > 50) & (abs(d["pitch"].ravel()) < np.radians(60))
        turned = np.degrees(abs(np.angle(np.exp(1j * (d["head"].ravel() - head)))))[deep]
        print(f.name[:9], f"conversion misses {miss:.0e}, published angles reproduced to {same:.0e} rad, "
              f"heading moved by a median {np.nanmedian(turned):.0f} degrees, over 90 in {np.nanmean(turned > 90):.0%}")


def patch(files, scripts):
    """Give a COPY of the experiments folder the checksums of the repaired files, so that its programs accept them"""
    pairs = {sha256(old.read_bytes()).hexdigest(): sha256(new.read_bytes()).hexdigest() for old, new in files}
    n = 0
    for f in scripts.rglob("*"):
        if f.suffix in (".py", ".sha256", ".tsv", ".json", ".txt", ".csv") and f.is_file():
            text = f.read_bytes()
            new = text
            for a, b in pairs.items():
                new = new.replace(a.encode(), b.encode())
            if new != text:
                f.write_bytes(new)
                n += 1
    print(f"{n} files with checksums changed in {scripts}")


if __name__ == "__main__":
    data = sorted(Path(sys.argv[2]).glob("sw*prh*.mat"))
    if sys.argv[1] == "check":
        check(data)
    elif sys.argv[1] == "write":
        write(data, Path(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "mag")
    else:
        patch([(f, Path(sys.argv[3]) / f.name) for f in data if f.name[:9] in BROKEN], Path(sys.argv[4]))
