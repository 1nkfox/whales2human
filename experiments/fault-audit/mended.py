"""Run a program of this repository with the sensor faults of #1927 taken out of the S06 depth.

  python3 mended.py run PROGRAM [arguments]       run it once, depth mended
  python3 mended.py compare PROGRAM [arguments]   run it raw and mended, print the lines that differ
  python3 mended.py table INPUTS [part of a name] compare every command of commands.csv again

Start it in the root of the repository. Only scipy.io.loadmat is changed, and only `p` of the `prh` files."""
import csv, difflib, os, re, runpy, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve()


def faults(p, fs):
    """First and last sample of every fault, by the rule of #1927."""
    import numpy as np
    from scipy.ndimage import median_filter
    missing = ~np.isfinite(p)
    q = np.where(missing, 0, p)
    out = missing | (q < -5) | (q > 2000)
    out |= np.abs(q - median_filter(q, int(5 * fs) | 1, mode="reflect")) > 5
    k = round(fs)
    fast = np.flatnonzero(np.abs(q[k:] - q[:-k]) > 10)
    cover = np.zeros(len(p) + 1, int)
    np.add.at(cover, fast, 1)
    np.add.at(cover, fast + k + 1, -1)
    i = np.flatnonzero(out | (np.cumsum(cover)[:-1] > 0))
    if not len(i):
        return []
    cut = np.flatnonzero(np.diff(i) >= 10 * fs)
    return list(zip(i[np.r_[0, cut + 1]].tolist(), i[np.r_[cut, len(i) - 1]].tolist()))


def mend(p, fs):
    """A straight line in place of each fault, one second wider on both sides."""
    import numpy as np
    p, good, wide = p.astype(float).copy(), np.ones(len(p), bool), round(fs)
    for a, b in faults(p, fs):
        good[max(0, a - wide):b + wide + 1] = False
    i = np.arange(len(p))
    p[~good] = np.interp(i[~good], i[good], p[good])
    return p


def patch():
    import numpy as np
    import scipy.io
    real = scipy.io.loadmat

    def loadmat(file, *args, **options):
        found = real(file, *args, **options)
        if "p" in found and "prh" in Path(str(getattr(file, "name", file))).name:
            fs = found["fs"] if "fs" in found else real(file, variable_names=["fs"])["fs"]
            found["p"] = mend(np.ravel(found["p"]), float(np.ravel(fs)[0])).reshape(np.shape(found["p"]))
        return found
    scipy.io.loadmat = scipy.io.matlab.loadmat = loadmat


def once(mode, command, limit=1500):
    """Printed lines and exit code. Output files are not compared here."""
    with tempfile.TemporaryDirectory() as o:
        command = [x.replace("$O", o) for x in command]
        r = subprocess.run([sys.executable, "-I", "-B", str(HERE), mode, *command], capture_output=True, text=True, timeout=limit,
                           env=dict(os.environ, TMPDIR=o, OMP_NUM_THREADS="1", MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1"))
        if r.returncode and mode == "raw":
            print((r.stderr.strip().splitlines() or [""])[-1], file=sys.stderr)
        return r.stdout.replace(o, "$O").splitlines(), r.returncode


def compare(command):
    return once("raw", command), once("run", command)


def table(inputs, part=""):
    rows = [r for r in csv.DictReader(open(HERE.with_name("commands.csv"))) if r["result"] in ("same", "differs") and part in r["program"]]

    def one(r):
        try:
            a, b = compare([r["program"], *r["arguments"].replace("$D", inputs).split()])
        except subprocess.TimeoutExpired:
            return r, "time"
        if not a[0] and a[1]:
            return r, "error"
        return r, "differs" if a != b else "same"
    agree = 0
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        for r, now in pool.map(one, rows):
            agree += now == r["result"]
            if now != r["result"]:
                print(r["id"], r["program"], "table:", r["result"], "now:", now, flush=True)
    print(f"{agree} of {len(rows)} commands give the result of the table")


if __name__ == "__main__":
    mode, rest = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if mode in ("raw", "run") and rest:
        if mode == "run":
            patch()
        sys.argv = rest
        sys.path.insert(0, str(Path(rest[0]).resolve().parent))
        runpy.run_path(rest[0], run_name="__main__")
    elif mode == "compare" and rest:
        (a, x), (b, y) = compare(rest)
        d = [l for l in difflib.unified_diff(a, b, "raw", "mended", n=0, lineterm="") if not l.startswith("@@")]
        print("\n".join(d) if d or x != y else "same output", f"\nexit codes {x} and {y}")
    elif mode == "table" and rest:
        table(*rest)
    else:
        print(__doc__)
