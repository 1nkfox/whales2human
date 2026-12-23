"""Offline replay on private inputs. Run in a clean copy of the study repository."""

import argparse
import csv
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cohorts import manifest, checked, P
from check_summary import check, rows, compare
import numpy
import scipy

HERE = Path(__file__).resolve().parent


def inputs(root):
    expected = manifest("wearer-join.sha256")
    for key in (
        "join-opening-match.sha256",
        "may-audio.sha256",
        "third-pulse-views.sha256",
        "stereo-caller-label.sha256",
    ):
        for k, v in manifest(key).items():
            if (
                k.startswith("S07/")
                or k.startswith("S04/")
                and (
                    k.endswith(".xls")
                    or k in manifest("may-audio.sha256")
                    or k in ("S04/sw140b_Coda_19.flac", "S04/sw140b_Coda_21.flac")
                )
            ):
                if k in expected and expected[k] != v:
                    raise ValueError("Manifest conflict")
                expected[k] = v
    for k, v in manifest("translator/sensors.sha256").items():
        if not any(t in k for t in ("_078c", "_091a", "_133a")):
            expected["S06/" + k] = v
    expected["deployments.csv"] = (
        "a0b497060102af95b64392ffe0b38e2e4267d6804df58b6800853fcb45f6a4ee"
    )
    expected["faults.csv"] = (
        "0b0c6ab2e719f3957e5e0a24b25b65e72a3348939e396ac2d912b62111963585"
    )
    for name, h in expected.items():
        checked(root / name, h)
    return expected


def walk(obj, selector):
    for k in selector.split("/"):
        obj = obj[int(k)] if isinstance(obj, list) else obj[k]
    return obj


def verify(res):
    known = json.loads((HERE / "expected.json").read_text())
    for field, value in known.items():
        x = walk(res, field)
        if isinstance(value, float):
            if not math.isclose(x, value, abs_tol=1e-7, rel_tol=0):
                raise ValueError((field, x, value))
        elif x != value:
            raise ValueError((field, x, value))
    return len(known)


def safe_results(report):
    # Do not package actual times, offsets per mark, waveforms or individual choices.
    r = json.loads(json.dumps(report))
    r["views"]["stereo"].pop("cases", None)
    for v in r["trains"]["views"].values():
        if "records" in v:
            rows = v.pop("records")
            v["candidates"] = [
                {
                    k: x
                    for k, x in z.items()
                    if k not in ("misses", "offset_ms", "unmasked")
                }
                for z in rows
                if z.get("queue")
            ]
    for e in r["dense"].values():
        e.pop("frames", None)
        e.pop("hidden_one_at_a_time", None)
    for e in r["permutation"].values():
        e["sensitivity"] = {k: v["hits"] for k, v in e["sensitivity"].items()}
    return r


def export_tables(r, tmp, out):
    """Regenerate the public tables in the output only and check them against the release."""
    with (tmp / "dates.csv").open("x", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "date",
                "source",
                "sets",
                "joins",
                "ready",
                "early",
                "expected",
                "cap_early",
                "ticks",
                "starts",
                "exposed",
                "hits",
                "brier_gain",
                "log_gain",
            ]
        )
        for name, model in (("S19A", "common"), ("S04", "may")):
            matched = r["frontier"][name]["adjusted"]["third"]["date"]
            grid = r["clock"]["20"][model]["by_date"]
            assert set(matched) == set(grid)
            for day in sorted(matched):
                m, g = matched[day], grid[day]
                w.writerow(
                    [
                        day,
                        name,
                        m["n"],
                        m["joins"],
                        m["ready"],
                        m["early"],
                        m["expected"],
                        m["cap_E"],
                        g["n"],
                        g["events"],
                        g["E"],
                        g["E_hits"],
                        g["brier"],
                        g["nats"],
                    ]
                )
    check(tmp)
    for name in ("dates.csv", "influence.csv", "readings.csv"):
        for actual, expected in zip(
            rows(tmp, name), rows(HERE / "results", name), strict=True
        ):
            assert actual.keys() == expected.keys()
            for key, value in expected.items():
                if key in ("date", "record", "roles", "source"):
                    assert actual[key] == value
                else:
                    compare(float(actual[key]), float(value))
        shutil.copyfile(tmp / name, out / name)


def review_checks(root, results):
    """Cross-check the short route and the second fit on the same primary labels."""
    from primary import scores

    short = scores(root)

    def check_pair(a, b):
        for key in ("n", "events", "brier", "nats"):
            compare(a[key], b[key])

    for cue, panels in short.items():
        for name, a in panels.items():
            b = results["clock"][cue][name]
            for v, w in ((a, b), (a["ready_vs_history"], b["ready_vs_history"])):
                check_pair(v, w)
                assert set(v["by_date"]) == set(w["by_date"])
                for day, entry in v["by_date"].items():
                    check_pair(entry, w["by_date"][day])
    for day, d in results["independent"]["grid"]["bootstrap"].items():
        for metric, other in d.items():
            ref = results["influence"][day]["bootstrap"][metric]
            assert ref["nonpositive"] == other["nonpositive"]
            for bound in ("low", "high"):
                assert abs(ref[bound] - other[bound]) < 1e-8
    alt = scores(root, forward=True)["20"]
    results["forward-only"] = {
        day: {k: entry[k] for k in ("n", "events", "brier", "nats")}
        for day, entry in alt["may"]["by_date"].items()
    }


def run(root, out, alt, lean):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if out.is_relative_to(root) or out.is_relative_to(P.parent):
        raise ValueError("Use an empty path outside the checkout and input root")
    env = dict(
        os.environ,
        OPENBLAS_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="1",
        MKL_NUM_THREADS="1",
        NUMEXPR_NUM_THREADS="1",
    )
    before = inputs(root)
    out.mkdir(exist_ok=False, parents=True)
    receipt = {
        "python": platform.python_version(),
        "numpy": numpy.__version__,
        "scipy": scipy.__version__,
        "input_digests": before,
        "steps": [],
    }

    def step(label, cmd, cwd=None):
        print(label, flush=True)
        r = subprocess.run(
            cmd, env=env, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
        )
        if r.returncode:
            print(r.stdout.decode(errors="replace")[-2200:], file=sys.stderr)
            raise RuntimeError(f"{label} failed")
        receipt["steps"].append(label)
        return r.stdout

    with TemporaryDirectory() as temp:
        tmp = Path(temp)
        receipt["ffmpeg"] = (
            step("decoder", ["ffmpeg", "-version"]).decode().splitlines()[0]
        )
        receipt["audit_stack"] = (
            step(
                "audit-env",
                [
                    alt,
                    "-IB",
                    "-c",
                    "import numpy,scipy,xlrd,soundfile,platform;print(platform.python_version(),numpy.__version__,scipy.__version__,xlrd.__version__,soundfile.__version__)",
                ],
            )
            .decode()
            .strip()
        )
        controls = step("self-check", [alt, "-IB", HERE / "test_controls.py", "-v"])
        (out / "controls.txt").write_bytes(re.sub(rb" in [0-9.]+s\n", b"\n", controls))
        for name in (
            "evaluate",
            "stress",
            "joint",
            "acoustics",
            "wavecheck",
            "views",
            "other_mic",
            "dense",
            "clock",
            "trains",
            "permutation",
            "pressure",
            "independent",
            "overlap",
            "pool",
            "omissions",
            "continuous",
            "budget",
            "sharp",
            "certificate",
            "roles",
        ):
            py = (
                alt
                if name
                in (
                    "independent",
                    "overlap",
                    "pool",
                    "continuous",
                    "certificate",
                    "roles",
                )
                else sys.executable
            )
            step(name, [py, "-IB", HERE / (name + ".py"), root, tmp])
        if lean:
            env.update(PATH=str(lean) + os.pathsep + env["PATH"], LEAN_PATH=str(tmp))
            ver = (
                step("lean-version", [lean / "lean", "--version"], tmp).decode().strip()
            )
            if "version 4.33.1" not in ver:
                raise ValueError("Expected Lean 4.33.1")
            receipt["lean"] = ver
            for k in ("Arrival", "CheckArrival"):
                shutil.copyfile(HERE / (k + ".lean"), tmp / (k + ".lean"))
            step(
                "formal",
                [lean / "lean", "-j1", "-o", "Arrival.olean", "Arrival.lean"],
                tmp,
            )
            (out / "kernel.txt").write_bytes(
                step("kernel", [lean / "leanchecker", "-v", "Arrival"], tmp)
            )
            ax = step("signatures", [lean / "lean", "-j1", "CheckArrival.lean"], tmp)
            assert (
                ax.count(b"depends on axioms: [propext, Classical.choice, Quot.sound]")
                == 21
            )
            assert b"sorryAx" not in ax
            (out / "axioms.txt").write_bytes(ax)
        r = {f.stem: json.loads(f.read_text()) for f in sorted(tmp.glob("*.json"))}
        review_checks(root, r)
        receipt["steps"].append("review-checks")
        receipt["fixed_fields"] = verify(r)
        export_tables(r, tmp, out)
        for k, v in safe_results(r).items():
            (out / (k + ".json")).write_text(
                json.dumps(v, indent=2, sort_keys=True, allow_nan=False) + "\n"
            )
    if before != inputs(root):
        raise ValueError("input drift")
    receipt["outputs"] = {
        f.name: sha256(f.read_bytes()).hexdigest() for f in sorted(out.iterdir())
    }
    (out / "receipt.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    )
    print(
        "PASS",
        len(before),
        "files",
        len(receipt["steps"]),
        "steps",
        receipt["fixed_fields"],
        "checks",
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("data", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--audit-python", type=Path, required=True)
    cli.add_argument("--lean-bin", type=Path)
    opt = cli.parse_args()
    run(
        opt.data.resolve(),
        opt.output.resolve(),
        opt.audit_python.absolute(),
        opt.lean_bin.resolve() if opt.lean_bin else None,
    )
