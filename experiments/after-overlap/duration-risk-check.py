"""Independent fixed-offset fit and date-jackknife check of duration-risk rows."""
import argparse
import csv
import hashlib
import math
from pathlib import Path

EXPECTED = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
T975 = {1:12.7062, 11:2.200985, 12:2.178813, 13:2.160369}


def fit(rows):
    """Solve the two-parameter fixed-offset score equations by damped Newton."""
    a = b = 0.0
    for _ in range(100):
        ga = gb = aa = ab = bb = 0.0
        for y, x, off in rows:
            z = max(-700, min(700, off+a+b*x))
            p = 1/(1+math.exp(-z))
            v = p*(1-p)
            ga += y-p; gb += (y-p)*x
            aa += v; ab += v*x; bb += v*x*x
        det = aa*bb-ab*ab
        if det < 1e-13:
            raise ValueError("singular design")
        da = (bb*ga-ab*gb)/det
        db = (aa*gb-ab*ga)/det
        da, db = max(-2,min(2,da)), max(-2,min(2,db))
        a += da; b += db
        if abs(da)+abs(db) < 1e-11:
            return b
    raise ValueError("fit did not converge")


def main(src, casefile):
    raw = (Path(src)/"retag.csv").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == EXPECTED
    with Path(casefile).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    scored = [r for r in rows if r["status"].startswith("scored:")]
    assert len(rows) == len({(r["date"],r["tag"],r["REC"],r["source_line"]) for r in rows})
    base = [(int(r["status"][-1]), float(r["join_order"]),
             math.log(float(r["p_nonwearer"])/(1-float(r["p_nonwearer"])))) for r in scored]
    slope = fit(base)
    dates = sorted({r["date"] for r in scored})
    loo = []
    for d in dates:
        col = "p_drop_"+d
        subset = [r for r in scored if r["date"] != d]
        vals = [(int(r["status"][-1]), float(r["join_order"]),
                 math.log(float(r[col])/(1-float(r[col])))) for r in subset]
        loo.append(fit(vals))
    mean = sum(loo)/len(loo)
    se = math.sqrt((len(loo)-1)/len(loo)*sum((x-mean)**2 for x in loo))
    t = T975.get(len(loo)-1, 2.2)
    print(f"independent scored={len(scored)} censored={len(rows)-len(scored)} dates={len(dates)}")
    print(f"rho_end={slope:+.6f} jack95=[{slope-t*se:+.6f},{slope+t*se:+.6f}]")
    print("date_slopes="+" ".join(f"{d}:{v:+.6f}" for d,v in zip(dates, loo)))


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("input_dir"); ap.add_argument("case_csv")
    a=ap.parse_args(); main(a.input_dir,a.case_csv)
