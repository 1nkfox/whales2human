"""Availability check for the W04 blind recount (#63): are the 2018 case codas in orrp/DSWP?

Plan: experiments/w04-blind-recount-plan.md. This script answers one structural
question and counts nothing about the cases' click numbers: does a click pattern
annotated in S28V (Vachon et al. 2022) appear in any of the 1,501 Hugging Face
`orrp/DSWP` snippets? It reports found/not found counts only.

A coda is "found" in a snippet if detected click peaks reproduce every one of its
annotated gaps within TOL seconds, chaining from one peak. Peaks: channel 1,
2-20 kHz band-pass, Hilbert envelope smoothed over 1 ms, peaks above
max(median + 6 MAD, 0.15 x max), at least 15 ms apart.

  --vachon    S28V rsos211737_si_002.xlsx (sheet FULL), read as zipped XML
  --dominica  S01 DominicaCodas.csv (positive control: codas known to be DSWP)
  --hf        directory with the 1,501 orrp/DSWP wav files (revision a2e5d6dd)
  --cases     #28 experiments/w04-transfer-cases.csv at commit
              421478dcbdbd654063467a243d5aa24dbabfb4f0
              (PR #28), SHA-256
              71aa89c761d3f69995dafb7bbffcacdb37212b0186289ee23790bb9ee556ac60

Needs numpy and scipy. Run with python3 -I. Takes about 4 minutes.
"""
import argparse
import csv
import random
import re
import wave
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.signal import butter, find_peaks, hilbert, sosfiltfilt

TOL = 0.0015
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def xlsx_rows(path, sheet):
    with zipfile.ZipFile(path) as z:
        strings = ["".join(t.text or "" for t in si.iter(NS + "t"))
                   for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si")]
        targets = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        name = next(targets[s.get(REL)] for s in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet")
                    if s.get("name") == sheet)
        header = None
        with z.open("xl/" + name.lstrip("/").removeprefix("xl/")) as stream:
            for _, el in ET.iterparse(stream):
                if el.tag != NS + "row":
                    continue
                row = {}
                for c in el.iter(NS + "c"):
                    v = c.find(NS + "v")
                    if v is None:
                        continue
                    col = 0
                    for ch in re.match(r"[A-Z]+", c.get("r")).group(0):
                        col = col * 26 + ord(ch) - 64
                    row[col - 1] = strings[int(v.text)] if c.get("t") == "s" else v.text
                el.clear()
                if header is None:
                    header = [row.get(i) for i in range(max(row) + 1)]
                    continue
                yield {h: row.get(i) for i, h in enumerate(header)}


def clicks(path):
    w = wave.open(str(path))
    sr, nc = w.getframerate(), w.getnchannels()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float).reshape(-1, nc)[:, 0]
    sos = butter(4, [2000, min(20000, sr / 2 * 0.9)], btype="band", fs=sr, output="sos")
    e = np.abs(hilbert(sosfiltfilt(sos, x)))
    k = int(sr * 0.001)
    e = np.convolve(e, np.ones(k) / k, "same")
    med = np.median(e)
    mad = np.median(np.abs(e - med)) + 1e-9
    pk, _ = find_peaks(e, height=max(med + 6 * mad, 0.15 * e.max()), distance=int(sr * 0.015))
    return pk / sr


def present(t, gaps):
    if len(t) < len(gaps) + 1:
        return False
    ok, cur = np.ones(len(t), bool), t.copy()
    for g in gaps:
        tgt = cur + g
        j = np.clip(np.searchsorted(t, tgt), 1, len(t) - 1)
        near = np.where(np.abs(t[j] - tgt) < np.abs(t[j - 1] - tgt), t[j], t[j - 1])
        ok &= np.abs(near - tgt) <= TOL
        cur = near
    return bool(ok.any())


def search(snippets, codas):
    """codas: list of (id, group, gaps). Returns the set of ids found in any snippet."""
    found = set()
    for t in snippets:
        for cid, _, gaps in codas:
            if cid not in found and present(t, gaps):
                found.add(cid)
    return found


def report(label, codas, found):
    tot = Counter(g for _, g, _ in codas)
    hit = Counter(g for c, g, _ in codas if c in found)
    print(f"{label}: {len(found)}/{len(codas)} found")
    for g in sorted(tot):
        print(f"  {g}: {hit[g]}/{tot[g]}")


def main():
    ap = argparse.ArgumentParser()
    for a in ("--vachon", "--dominica", "--hf", "--cases"):
        ap.add_argument(a, type=Path, required=True)
    args = ap.parse_args()

    files = sorted(args.hf.glob("*.wav"), key=lambda p: int(p.stem))
    print(f"orrp/DSWP snippets: {len(files)}")
    snippets = [clicks(p) for p in files]

    with args.cases.open(newline="") as f:
        cases = list(csv.DictReader(f))
    sharp = {c["coda"] for c in cases}
    case_2018 = {c["coda"] for c in cases if c["date"].startswith("2018")}
    case_2018 |= {p for c in cases if c["date"].startswith("2018") for p in c["peer_codas"].split()}

    ordinary, targets = [], []
    days_ord = {"1990-04-02", "1990-10-14", "2018-03-21", "2018-05-16"}
    for r in xlsx_rows(args.vachon, "FULL"):
        n = int(float(r["NumClicks"]))
        day = f"{int(r['Year']):04d}-{int(r['Month']):02d}-{int(r['Day']):02d}"
        gaps = [float(r[f"ICI{i}"]) for i in range(1, n)]
        if r["coda#"] in case_2018:
            targets.append((r["coda#"], day, gaps))
        elif n in (5, 6) and r["coda#"] not in sharp and day in days_ord:
            ordinary.append((r["coda#"], day, gaps))

    control = []
    with args.dominica.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            n = int(r["nClicks"])
            if n in (5, 6):
                control.append((r["codaNUM2018"], re.split(r"[/-]", r["Date"])[2],
                                [float(r[f"ICI{i}"]) for i in range(1, n)]))
    control = random.Random(1).sample(control, 1200)

    report("Positive control, S01 DominicaCodas 5-6-click codas (sample of 1,200, seed 1), by year",
           control, search(snippets, control))
    report("S28V 5-6-click codas other than the 24 sharp cases, by day (1990 = background)",
           ordinary, search(snippets, ordinary))
    report("S28V 2018 sharp cases of #28 and their peers, by day", targets, search(snippets, targets))


if __name__ == "__main__":
    main()
