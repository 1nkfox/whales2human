"""Post-score remeasurement of line 1092. Positive lag means channel j is later."""
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.signal import butter, correlate, resample_poly, sosfiltfilt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import extract

FS = 16000
OS = 32
PAIRS = list(combinations(range(4), 2))
BAND = butter(3, [1800, 7200], "bandpass", fs=FS, output="sos")


def delays(x, t, half):
    """Zero phase, symmetric window, correlation on an oversampled time grid."""
    at = round(t * FS)
    cut = sosfiltfilt(BAND, x[:, at-640:at+640].astype(float), axis=1)
    z = resample_poly(cut[:, 640-half:640+half+1], OS, 1, axis=1)
    z = z[:, :2*half*OS+1] * np.hanning(2*half*OS+1)
    z /= np.linalg.norm(z, axis=1)[:, None]
    grid = np.arange(-9*OS, 9*OS+1)
    tau, rivals = [], []
    for i, j in PAIRS:
        cc = correlate(z[j], z[i], method="fft")[len(z[i])-1 + grid]
        k = cc.argmax()
        tau.append(grid[k] / OS)
        rival = cc[np.abs(grid - grid[k]) >= OS].max()
        rivals.append(rival / cc[k])
    return np.array(tau), max(rivals)


def reconstruct(tau, cal):
    # Same geometry as lander.py. Fit all six lags by least squares.
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    design = np.array([v[i] - v[j] for i, j in PAIRS]) * .589 * FS / (2*np.sqrt(2)*1500)
    u = np.linalg.lstsq(design, tau, rcond=None)[0]
    residual = np.sqrt(np.mean((tau - design @ u)**2))
    direction = cal["T"] @ u
    axis = cal["up"]
    a = np.cross(axis, [1, 0, 0] if abs(axis[0]) < .9 else [0, 1, 0])
    b = np.cross(axis, a)
    az = np.degrees(np.arctan2(direction @ b, direction @ a))
    return (az + 177 + 180) % 360 - 180, residual, np.linalg.norm(direction)


def analyze(root):
    files, targets = extract.inputs(root)
    case, = [r for r in extract.rows(HERE / "cases.csv") if int(r["lag"]) > 0 and r["prior"] == "1"]
    line, name = case["line"], case["recording"]
    if line != "1092" or targets[name] != "2024":
        raise ValueError("unexpected case")
    cal = extract.calibration(root)["2024"]
    x = extract.sound(files[name])
    times = [float(r["t"]) for r in extract.rows(root / "witnesses.csv") if r["line"] == line]
    if len(times) != 4:
        raise ValueError("expected one quartet")
    with np.load(root / "arrivals" / (name + ".npz"), allow_pickle=False) as data:
        peaks = data["strong"]
    offset = (peaks[:, 1] + 177 + 180) % 360 - 180
    b = peaks[np.abs(offset) < 6, 0]
    groups = {"early": times, "onset": b[(b >= 255) & (b < 260)]}
    for start in range(260, 375, 5):
        same = peaks[(offset > 0) & (offset < 6) &
                     (peaks[:, 0] >= start) & (peaks[:, 0] < start+5), 0]
        if len(same) >= 2:
            groups["later"] = same
            print("first later bin on early side", start)
            break
    print("line", line, name, "six lags in 16 kHz samples, channel order 12 13 14 23 24 34")
    for half in (32, 24, 48):
        print("window half-width (samples)", half)
        for label, group in groups.items():
            offsets, residuals, norms, competitors, readings = [], [], [], [], []
            for t in group:
                lag, rival = delays(x, t, half)
                angle, err, length = reconstruct(lag, cal)
                readings.append(lag)
                offsets.append(angle)
                residuals.append(err)
                norms.append(length)
                competitors.append(rival)
                if half == 32:
                    print(f"{label:5s} {t:9.4f}", " ".join(f"{v:+.3f}" for v in lag),
                          f"az offset {angle:+.2f} rms {err:.3f} norm {length:.3f} rival {rival:.3f}")
            print(f"{label} n={len(group)} offset {min(offsets):+.2f}..{max(offsets):+.2f} "
                  f"median {np.median(offsets):+.2f} max rms {max(residuals):.3f} "
                  f"norm {min(norms):.3f}..{max(norms):.3f} max rival {max(competitors):.3f}")
            print("  median lags", " ".join(f"{v:+.3f}" for v in np.median(readings, axis=0)))


if __name__ == "__main__":
    analyze(Path(sys.argv[1]))
