"""Find and undo a wrong sign on one magnetometer axis in three S06 files.

  repair.py check DATA            dip of every file, and the best of 48 axis changes
  repair.py write DATA OUT [mag|acc]   copies of the 27 files, three of them repaired
DATA holds the 27 sw*prh*.mat files of Jacobs et al. v2. Needs NumPy and SciPy.
"""
import sys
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


def write(files, out, axis):
    out.mkdir(parents=True, exist_ok=True)
    for f in files:
        d = {k: v for k, v in loadmat(f).items() if not k.startswith("__")}
        if f.name[:9] in BROKEN:
            C, miss = conversion(d)
            old = [d[k].ravel().copy() for k in ("pitch", "roll", "head")]
            again = angles(d["Aw"], d["Mw"])
            same = max(np.nanpercentile(abs(np.angle(np.exp(1j * (u - v)))), 99.9) for u, v in zip(old, again))
            d["Mw"] = np.einsum("nij,nj->ni", C, d["M"] * [-1, 1, 1])
            if axis == "mag":
                d["M"] = d["M"] * [-1, 1, 1]
            else:
                # The authors fitted C to make pitch and roll look right. With a wrong sign in A
                # that fit can only succeed for the whale's mirror image, so exchange left and right.
                d["A"] = d["A"] * [-1, 1, 1]
                d["Aw"], d["Mw"] = d["Aw"] * [1, -1, 1], d["Mw"] * [1, -1, 1]
            new = angles(d["Aw"], d["Mw"])
            for k, v in zip(("pitch", "roll", "head"), new):
                d[k] = v.reshape(d[k].shape)
            turned = np.degrees(abs(np.angle(np.exp(1j * (new[2] - old[2])))))[d["p"].ravel() > 50]
            print(f.name[:9], f"conversion misses {np.nanmax(miss):.1e}, published angles reproduced to {same:.1e} rad, "
                  f"heading moved by a median {np.nanmedian(turned):.0f} degrees, over 90 in {np.nanmean(turned > 90):.0%}")
        savemat(out / f.name, d)


if __name__ == "__main__":
    data = sorted(Path(sys.argv[2]).glob("sw*prh*.mat"))
    if sys.argv[1] == "check":
        check(data)
    else:
        write(data, Path(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "mag")
