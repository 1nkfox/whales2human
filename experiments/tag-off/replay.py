"""Runs a program again with six records cut at the moment the tag came off the whale.

Usage: python3 -I experiments/tag-off/replay.py [--uncut] PROGRAM.py ARGUMENTS OF THE PROGRAM

Six tags of S06 came off in the middle of a dive and floated up from 140 to 600 m over 10 to 40 minutes. The depth looks
like a whale on its way up. The moments (s) are those of T-298. Tag records and rows of S19A after them are left out.
The program itself is not changed.
"""
import pathlib
import re
import runpy
import sys

import pandas as pd
import scipy.io

OFF = {"106a": 30625, "114b": 23360, "119a": 33440, "061b": 26800, "078a": 35570, "085a": 34230}
loadmat, read_csv = scipy.io.loadmat, pd.read_csv


def load(path, *a, variable_names=None, **k):
    key = re.search(r"_(\d+[a-z])prh", pathlib.Path(path).name)
    m = loadmat(path, *a, variable_names=None if variable_names is None else [*variable_names, "fs"], **k)
    if key and key[1] in OFF:
        n = int(OFF[key[1]] * float(m["fs"].squeeze()))
        for x, v in m.items():
            if hasattr(v, "shape") and max(v.shape, default=0) > n:
                m[x] = v[:n] if v.shape[0] > n else v[:, :n]
    return m


def table(*a, **k):
    d = read_csv(*a, **k)
    if {"Tag", "TsTo"} <= set(d.columns):
        d = d[~(d.TsTo >= d.Tag.str[2:].map(OFF))].reset_index(drop=True)
    return d


cut = sys.argv[1] != "--uncut"
sys.argv = sys.argv[1 if cut else 2:]
if cut:
    scipy.io.loadmat, pd.read_csv = load, table
sys.path.insert(0, str(pathlib.Path(sys.argv[0]).parent))
runpy.run_path(sys.argv[0], run_name="__main__")
