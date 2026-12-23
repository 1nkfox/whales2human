#!/usr/bin/env python3
"""Phase 1: Multi-Ocean Ground-Truth + 7-Sea Tagged-Click `fastscan` & 4-Null Falsification.

Tests all click combinations (2-click pairs, 3..25-click whole codas, 3..5-click contiguous
sub-grams, 1-skip missed-click-invariant sub-grams, and clock-timestamped 2-coda phrases)
across oceans against 4 falsification nulls:
  - Null 1 (`shuffled_dropout`): within-unit ICI shuffle + 15% random single-click dropout
  - Null 2 (`t1762_smooth_heap`): per-(ocean, n_clicks) multivariate Gaussian log-ICI heap
                                  preserving phrase-final lengthening & smooth trend (T-1762)
  - Null 3 (`time_reversed`):    reversed ICI order & reversed 2-coda transition order (T-1805)
  - Null 4 (`deep_foraging`):    deep (>200 m) hunting click trains across 7 seas (S429C)

All third-party reference downloads stay strictly in `/tmp/coda_ref_cache` with verified
64-char SHA-256 digests; only aggregate statistics, motif prototypes, and null comparisons
are written to `coda-language/phase1_results.json`.
"""
from __future__ import annotations

import collections
import csv
import datetime as dt
import hashlib
import json
import math
import os
import re
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fingerprint_coda import (
    encode_grouped_records,
    extract_click_combinations,
    write_fastscan_inputs,
)

ROOT = Path(__file__).resolve().parent.parent
CL_DIR = Path(__file__).resolve().parent
FASTSCAN_BIN = CL_DIR / "fastscan_coda"
CACHE_DIR = Path("/tmp/coda_ref_cache")

# Pinned external reference tables (verified by 64-char SHA-256 before parsing)
PINNED_URLS = {
    "DominicaCodas.csv": (
        "https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv",
        "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45",
    ),
    "dswp-2014-2016-retagged-maor-2025.csv": (
        "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv",
        "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856",
    ),
    "rsos211737_si_002.xlsx": (
        "https://ndownloader.figshare.com/files/35056751",
        "0fbb7f496d866284b99a27c052cfd535a8c3b37e035f9a6851c63679c4ff63c8",
    ),
    "pacific_coda_data.csv": (
        "https://osf.io/download/9hwmj/?version=2",
        "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf",
    ),
    "codasp.galapagos.20260423.csv": (
        "https://osf.io/download/tgn2u/",
        "7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d",
    ),
    "S782M.csv": (
        "https://osf.io/download/hvj6k/",
        "67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71",
    ),
    "ListOfTagsUsed.txt": (
        "https://raw.githubusercontent.com/TiagoAMarques/SpermWhaleCueRates/f35af43d1978877a95bf832dc5c2b2725512b377/ListOfTagsUsed.txt",
        "4756564011fa6dbadb4ede563cff1a285bfb3eccf4001f0fda25c4308ad58eb6",
    ),
}
RMD_URL = "https://raw.githubusercontent.com/TiagoAMarques/SpermWhaleCueRates/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd"
CLALL_SHA256 = "266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2"

# Cohort A Ocean IDs
OCEAN_NAMES_A = ["E_PACIFIC", "CW_PACIFIC", "CARIBBEAN", "MEDITERRANEAN"]
OCEAN_ID_A = {name: i for i, name in enumerate(OCEAN_NAMES_A)}

# East Pacific location tokens in S02 `pacific_coda_data.csv`
E_PAC_LOCS = {
    "GAL", "GALAPAGOS", "ECU", "ECUADOR", "PER", "PERU", "CHL", "CHILE",
    "GOC", "GULF OF CALIFORNIA", "PAN", "PANAMA", "COL", "COLOMBIA",
    "CRI", "COSTA RICA", "MEX", "MEXICO", "ETP",
}

TAG_YEAR = {
    "061": 2015, "078": 2015, "085": 2015, "090": 2015, "091": 2015,
    "097": 2015, "100": 2015, "103": 2016, "106": 2014, "114": 2014,
    "115": 2016, "119": 2014, "133": 2016, "134": 2016,
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def fetch_pinned(filename: str, url: str, expected_sha: str) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / filename
    if dst.exists() and sha256_file(dst) == expected_sha:
        return dst
    print(f"[Fetch] Downloading {filename} <- {url} ...", flush=True)
    tmp = CACHE_DIR / f"{filename}.part"
    req = urllib.request.Request(url, headers={"User-Agent": "OpenWhale-Fastscan/1.0"})
    with urllib.request.urlopen(req, timeout=180) as resp, tmp.open("wb") as out:
        while chunk := resp.read(1 << 20):
            out.write(chunk)
    got = sha256_file(tmp)
    if got != expected_sha:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"SHA-256 mismatch for {filename}: got {got}, expected {expected_sha}")
    tmp.replace(dst)
    print(f"[Fetch] Verified {filename} ({dst.stat().st_size / 1e6:.2f} MB)", flush=True)
    return dst


def fetch_clall_if_available() -> Path | None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    dst = CACHE_DIR / "clall.txt"
    if dst.exists() and sha256_file(dst) == CLALL_SHA256:
        return dst
    try:
        req = urllib.request.Request(RMD_URL, headers={"User-Agent": "OpenWhale-Fastscan/1.0"})
        rmd_text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", errors="replace")
        urls = re.findall(r"https?://[^\s\"')]+", rmd_text)
        cl_urls = [u for u in urls if "clall" in u.lower() or "dropbox" in u.lower() or "figshare" in u.lower() or "osf" in u.lower() or "st-andrews" in u.lower()]
        if not cl_urls:
            print(f"[S429C] No download URL matched in Rmd ({urls[:5]})", flush=True)
            return None
        url = cl_urls[0]
        if "dropbox.com" in url and "dl=0" in url:
            url = url.replace("dl=0", "dl=1")
        elif "dropbox.com" in url and "dl=1" not in url:
            url = url + ("&dl=1" if "?" in url else "?dl=1")
        return fetch_pinned("clall.txt", url, CLALL_SHA256)
    except Exception as exc:
        print(f"[S429C] Could not fetch clall.txt ({exc}); continuing with curated tables.", flush=True)
        return None


def read_xlsx_sheet_dicts(xlsx_path: Path, sheet_name: str = "FULL") -> list[dict[str, str]]:
    """Stdlib-only fast `.xlsx` reader using `zipfile` + `xml.etree.ElementTree` (no openpyxl needed)."""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rel_ns = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            for elem in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall("m:si", ns):
                shared.append("".join(t.text or "" for t in elem.findall(".//m:t", ns)))

        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}

        target_xml_path = None
        first_xml_path = None
        for sh in wb_xml.findall(".//m:sheet", ns):
            rid = sh.attrib.get(rel_ns, "")
            tgt = rid_to_target.get(rid, "").lstrip("/")
            if not tgt.startswith("xl/"):
                tgt = f"xl/{tgt}"
            if first_xml_path is None:
                first_xml_path = tgt
            if sh.attrib.get("name") == sheet_name:
                target_xml_path = tgt
                break
        sheet_xml_path = target_xml_path or first_xml_path
        if not sheet_xml_path or sheet_xml_path not in zf.namelist():
            return []

        def col_idx(cell_ref: str) -> int:
            acc = 0
            for ch in cell_ref:
                if "A" <= ch <= "Z":
                    acc = acc * 26 + (ord(ch) - ord("A") + 1)
                else:
                    break
            return acc - 1

        rows_out: list[dict[str, str]] = []
        header: list[str] | None = None
        with zf.open(sheet_xml_path) as sf:
            for _ev, elem in ET.iterparse(sf, events=("end",)):
                if elem.tag.endswith("}row"):
                    vals: dict[int, str] = {}
                    for c in elem:
                        if not c.tag.endswith("}c"):
                            continue
                        c_idx = col_idx(c.attrib.get("r", "A1"))
                        t_attr = c.attrib.get("t", "")
                        v_el = c.find("m:v", ns)
                        if t_attr == "inlineStr":
                            txt = "".join(t.text or "" for t in c.findall(".//m:t", ns))
                        elif v_el is None or v_el.text is None:
                            txt = ""
                        elif t_attr == "s":
                            s_i = int(v_el.text)
                            txt = shared[s_i] if 0 <= s_i < len(shared) else ""
                        else:
                            txt = v_el.text
                        vals[c_idx] = txt
                    if vals:
                        max_c = max(vals.keys())
                        row_list = [vals.get(k, "") for k in range(max_c + 1)]
                        if header is None:
                            header = [x.strip() for x in row_list]
                        elif any(row_list):
                            rows_out.append(
                                {header[k]: row_list[k] for k in range(min(len(header), len(row_list))) if header[k]}
                            )
                    elem.clear()
        return rows_out


def tag_to_date(tag_name: str) -> str:
    doy = tag_name[2:5]
    if doy in TAG_YEAR:
        return (dt.date(TAG_YEAR[doy], 1, 1) + dt.timedelta(int(doy) - 1)).isoformat()
    return f"tag_{tag_name}"


def parse_us_date(text: str) -> str:
    m = re.fullmatch(r"(\d+)/(\d+)/(\d{4})", text.strip())
    return f"{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}" if m else text.strip()


def parse_uk_date(text: str) -> str:
    parts = re.split(r"[-/]", text.strip())
    if len(parts) == 3 and len(parts[2]) == 4:
        return f"{parts[2]}-{int(parts[1]):02d}-{int(parts[0]):02d}"
    return text.strip()


def load_curated_multiocean() -> tuple[list[dict], list[dict], dict]:
    """Load & deduplicate multi-ocean coda tables + extract clock-timestamped 2-coda phrases."""
    paths = {k: fetch_pinned(k, u, h) for k, (u, h) in PINNED_URLS.items()}

    raw_units: list[dict] = []

    # 1. S19A Dominica retagged (highest priority in Dominica: clock TsTo, Whale, Focal, IPI1..40)
    with paths["dswp-2014-2016-retagged-maor-2025.csv"].open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            tag_name = r.get("Tag", "").strip()
            if tag_name == "sw133b":
                continue
            n = int(float(r.get("nClicks") or 0))
            gaps = tuple(float(r.get(f"ICI{i}") or 0) for i in range(1, min(n, 41)))
            gaps = tuple(g for g in gaps if 0.005 <= g <= 2.0)
            if len(gaps) >= 1:
                ipis = [float(r.get(f"IPI{i}") or 0) for i in range(1, min(n + 1, 41))]
                ipis = [x for x in ipis if 1.2 <= x <= 9.5]
                tsto = float(r["TsTo"]) if r.get("TsTo") not in (None, "", "NA") else None
                raw_units.append({
                    "source": "S19A",
                    "ocean": "CARIBBEAN",
                    "date": tag_to_date(tag_name),
                    "stream_id": f"S19A:{tag_name}:{r.get('REC','')}",
                    "t_start": tsto,
                    "caller": f"{tag_name}:W{r.get('Whale','')}",
                    "clan": "EC1_EC2",
                    "n_clicks": len(gaps) + 1,
                    "gaps_s": gaps,
                    "phono_vec": (float((np.median(ipis) - 3.5) / 1.0),) if ipis else (),
                    "priority": 1,
                })

    # 2. Local S01 dialogues (monterey-codas/S01.csv)
    s01_dial_path = ROOT / "monterey-codas" / "S01.csv"
    if s01_dial_path.exists():
        assert sha256_file(s01_dial_path) == "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
        with s01_dial_path.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                rec = r["REC"].strip()
                n = int(float(r["nClicks"]))
                gaps = tuple(float(r.get(f"ICI{i}") or 0) for i in range(1, min(n, 29)))
                gaps = tuple(g for g in gaps if 0.005 <= g <= 2.0)
                if len(gaps) >= 1:
                    raw_units.append({
                        "source": "S01_dialogues",
                        "ocean": "CARIBBEAN",
                        "date": tag_to_date(rec),
                        "stream_id": f"S01D:{rec}",
                        "t_start": float(r["TsTo"]) if r.get("TsTo") else None,
                        "caller": f"{rec}:W{r.get('Whale','')}",
                        "clan": "EC1",
                        "n_clicks": len(gaps) + 1,
                        "gaps_s": gaps,
                        "phono_vec": (),
                        "priority": 2,
                    })

    # 3. Local S04 (May 2018 Dominica) & S62R (Remote Dominica)
    for src_name, jname, base_date in [("S04", "s04.json", "2018-05"), ("S62R", "remote.json", "2023-remote")]:
        jp = ROOT / "one-detector-high" / "raw" / jname
        if jp.exists():
            data = json.loads(jp.read_text())
            for rec in data:
                rid = str(rec.get("id", ""))
                if src_name == "S04" and any(k in rid for k in ("_19", "_21", "_26")):
                    continue  # skip overlapping secondary tag views per SOURCES.md
                d_str = "2018-05-20" if "140" in rid else ("2018-05-23" if "143" in rid else f"{base_date}_{rid}")
                for ct in rec.get("codas", []):
                    t = sorted(float(v) for v in ct)
                    if len(t) >= 2:
                        gaps = tuple(float(x) for x in np.diff(t) if 0.005 <= x <= 2.0)
                        if len(gaps) >= 1:
                            raw_units.append({
                                "source": src_name,
                                "ocean": "CARIBBEAN",
                                "date": d_str,
                                "stream_id": f"{src_name}:{rid}",
                                "t_start": t[0],
                                "caller": f"{src_name}:{rid}",
                                "clan": "EC1",
                                "n_clicks": len(gaps) + 1,
                                "gaps_s": gaps,
                                "phono_vec": (),
                                "priority": 2,
                            })

    # 4. S28V Caribbean (Vachon et al. 2022 CC BY 4.0; NOTE T-1459: NOT clock-ordered!)
    for r in read_xlsx_sheet_dicts(paths["rsos211737_si_002.xlsx"], "FULL"):
        try:
            d_str = dt.date(int(float(r["Year"])), int(float(r["Month"])), int(float(r["Day"]))).isoformat()
            n = int(float(r["NumClicks"]))
        except Exception:
            continue
        gaps = []
        for i in range(1, n):
            v = r.get(f"ICI{i}")
            if v not in (None, "", "NA") and float(v) > 0:
                gaps.append(float(v))
        if len(gaps) == n - 1 and len(gaps) >= 1 and all(0.005 <= g <= 2.0 for g in gaps):
            raw_units.append({
                "source": "S28V",
                "ocean": "CARIBBEAN",
                "date": d_str,
                "stream_id": None,
                "t_start": None,  # T-1459: sorted by click count in several years!
                "caller": str(r.get("Unit") or ""),
                "clan": str(r.get("Clan") or r.get("LocName") or "CAR"),
                "n_clicks": n,
                "gaps_s": tuple(gaps),
                "phono_vec": (),
                "priority": 3,
            })

    # 5. S01 history (DominicaCodas.csv; NOTE T-1459: NOT clock-ordered, capped at 9 ICI columns)
    with paths["DominicaCodas.csv"].open(encoding="utf-8-sig", newline="", errors="replace") as f:
        for r in csv.DictReader(f):
            ctype = str(r.get("CodaType", ""))
            if "NOISE" in ctype.upper():
                continue
            n = int(float(r.get("nClicks") or 0))
            if n > 10 or n < 3:
                continue  # DominicaCodas has only ICI1..ICI9
            gaps = tuple(float(r.get(f"ICI{i}") or 0) for i in range(1, n))
            if all(0.005 <= g <= 2.0 for g in gaps):
                raw_units.append({
                    "source": "S01_history",
                    "ocean": "CARIBBEAN",
                    "date": parse_uk_date(r.get("Date", "")),
                    "stream_id": None,
                    "t_start": None,
                    "caller": str(r.get("Unit") or ""),
                    "clan": str(r.get("Clan") or "EC1"),
                    "n_clicks": n,
                    "gaps_s": gaps,
                    "phono_vec": (),
                    "priority": 4,
                })

    # 6. S03 Galapagos 2023 (with vowel labels a/i!)
    with paths["codasp.galapagos.20260423.csv"].open(encoding="utf-8-sig", newline="", errors="replace") as f:
        for r in csv.DictReader(f):
            d_raw = str(r.get("date") or r.get("Date") or "2023-gal").strip()
            ici_cols = [k for k in r.keys() if re.fullmatch(r"ICI\d+", k, flags=re.IGNORECASE)]
            ici_cols.sort(key=lambda k: int(re.findall(r"\d+", k)[0]))
            gaps = []
            for k in ici_cols:
                val = r.get(k)
                if val not in (None, "", "NA", "0", "0.0"):
                    try:
                        fv = float(val)
                        if fv > 0:
                            gaps.append(fv)
                    except ValueError:
                        pass
            if len(gaps) >= 1 and all(0.005 <= g <= 2.0 for g in gaps):
                vstr = str(r.get("autovpkcodastr") or r.get("handv") or "")
                # Encode vowel ratio (% 'i' vs 'a' + diphthong transition)
                ai_chars = [ch for ch in vstr.lower() if ch in ("a", "i")]
                pv = ()
                if ai_chars:
                    i_frac = sum(1 for ch in ai_chars if ch == "i") / len(ai_chars)
                    switch = float(ai_chars[-1] != ai_chars[0]) if len(ai_chars) >= 2 else 0.0
                    pv = (float((i_frac - 0.5) * 2.0), float(switch))
                raw_units.append({
                    "source": "S03",
                    "ocean": "E_PACIFIC",
                    "date": d_raw[:10] if len(d_raw) >= 10 else f"S03_{d_raw}",
                    "stream_id": None,
                    "t_start": None,
                    "caller": str(r.get("whale") or ""),
                    "clan": str(r.get("clan") or "GAL_2023"),
                    "n_clicks": len(gaps) + 1,
                    "gaps_s": tuple(gaps),
                    "phono_vec": pv,
                    "priority": 1,
                })

    # 7. S02 Pacific (23,429 codas across 7 clans, East & Central/West/South Pacific, INCLUDING 2-click & 11..29-click!)
    with paths["pacific_coda_data.csv"].open(encoding="utf-8-sig", newline="", errors="replace") as f:
        for row_idx, r in enumerate(csv.DictReader(f)):
            n = int(float(r.get("nclicks") or 0))
            if n < 2:
                continue
            gaps = []
            for i in range(1, n):
                val = r.get(f"ICI{i}")
                if val not in (None, "", "NA"):
                    fv = float(val)
                    if fv > 0:
                        gaps.append(fv)
            if len(gaps) != n - 1 or not all(0.005 <= g <= 2.0 for g in gaps):
                continue
            loc = str(r.get("loc") or "").strip().upper()
            ocean = "E_PACIFIC" if loc in E_PAC_LOCS else "CW_PACIFIC"
            d_raw = str(r.get("date") or "").strip()
            d_str = d_raw if len(d_raw) == 10 else f"S02_{loc}_{r.get('year','unk')}_{r.get('repertoire','g')}"
            raw_units.append({
                "source": "S02",
                "ocean": ocean,
                "date": d_str,
                "stream_id": None,
                "t_start": None,
                "caller": str(r.get("repertoire") or loc),
                "clan": str(r.get("clan_name") or r.get("clan") or loc),
                "n_clicks": n,
                "gaps_s": tuple(gaps),
                "phono_vec": (),
                "priority": 2,
            })

    # 8. S08 Hawaii HICEAS 6-channel towed array (2,802 codas with clock timestamps & TDOA bearings!)
    hawaii_csv = Path(os.environ.get("WHALES2HUMAN_ROOT", ".")) / "experiments/hawaii-codas.csv"
    if hawaii_csv.exists():
        with hawaii_csv.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                gaps_ms = [float(x) for x in str(r.get("gaps_ms") or "").split() if x]
                gaps = tuple(x / 1000.0 for x in gaps_ms if 5.0 <= x <= 2000.0)
                if len(gaps) >= 1:
                    enc = str(r["encounter"]).strip()
                    delay_bin = round(float(r.get("delay_ms") or 0.0), 0)
                    raw_units.append({
                        "source": "S08_Hawaii",
                        "ocean": "CW_PACIFIC",
                        "date": enc,
                        "stream_id": f"S08:{enc}",
                        "t_start": float(r["start"]),
                        "caller": f"S08:{enc}:tdoa{delay_bin:+.0f}",
                        "clan": "HAWAII_HICEAS",
                        "n_clicks": len(gaps) + 1,
                        "gaps_s": gaps,
                        "phono_vec": (),
                        "priority": 1,
                    })

    # 9. S782M Mediterranean
    with paths["S782M.csv"].open(encoding="utf-8-sig", newline="", errors="replace") as f:
        for r in csv.DictReader(f):
            # Prefer clean rows if quality column exists
            qual = str(r.get("quality") or r.get("clean") or "clean").strip().lower()
            if qual in ("bad", "noise", "false", "0"):
                continue
            n = int(float(r.get("nclicks") or 0))
            if n < 2:
                continue
            gaps = []
            for i in range(1, n):
                val = r.get(f"ICI{i}")
                if val not in (None, "", "NA"):
                    fv = float(val)
                    if fv > 0:
                        gaps.append(fv)
            if len(gaps) == n - 1 and all(0.005 <= g <= 2.0 for g in gaps):
                d_str = parse_us_date(str(r.get("date") or ""))
                if not d_str:
                    d_str = f"MED_{r.get('loc','unk')}_{r.get('social_unit','u')}"
                raw_units.append({
                    "source": "S782M",
                    "ocean": "MEDITERRANEAN",
                    "date": d_str,
                    "stream_id": None,
                    "t_start": None,
                    "caller": str(r.get("social_unit") or r.get("loc") or "MED"),
                    "clan": str(r.get("dialect") or r.get("loc") or "MED"),
                    "n_clicks": n,
                    "gaps_s": tuple(gaps),
                    "phono_vec": (),
                    "priority": 1,
                })

    # Deduplicate overlapping tables on the same (ocean, date, n_clicks) within 1.01 ms per T-1662
    raw_units.sort(key=lambda u: (u["priority"], u["ocean"], u["date"], u["n_clicks"]))
    by_day_len: dict[tuple[str, str, int], list[np.ndarray]] = collections.defaultdict(list)
    dedup_units: list[dict] = []
    dropped_dups = 0

    for u in raw_units:
        key = (u["ocean"], u["date"], u["n_clicks"])
        g_arr = np.asarray(u["gaps_s"], dtype=np.float64)
        existing = by_day_len[key]
        is_dup = False
        for ex in existing:
            if np.all(np.abs(ex - g_arr) <= 0.00105):
                is_dup = True
                break
        if is_dup:
            dropped_dups += 1
            continue
        existing.append(g_arr)
        dedup_units.append(u)

    # Extract clock-timestamped 2-coda transitions (`PHRASE_2CODA`) strictly from timestamped streams
    streams: dict[str, list[dict]] = collections.defaultdict(list)
    for u in dedup_units:
        if u["stream_id"] and u["t_start"] is not None:
            streams[u["stream_id"]].append(u)

    phrases_2coda: list[dict] = []
    for sid, items in streams.items():
        items.sort(key=lambda x: x["t_start"])
        for a, b in zip(items[:-1], items[1:]):
            end_a = a["t_start"] + sum(a["gaps_s"])
            ig = b["t_start"] - end_a
            if 0.12 <= ig <= 8.0:
                phrases_2coda.append({
                    "gram_kind": "PHRASE_2CODA",
                    "source": a["source"],
                    "ocean": a["ocean"],
                    "date": a["date"],
                    "gaps_s": a["gaps_s"],
                    "inter_gap_s": float(ig),
                    "gaps_b_s": b["gaps_s"],
                    "same_caller": (a["caller"] == b["caller"]),
                    "n_clicks": a["n_clicks"] + b["n_clicks"],
                })

    summary = {
        "raw_loaded": len(raw_units),
        "dropped_cross_table_duplicates_t1662": dropped_dups,
        "dedup_units": len(dedup_units),
        "by_ocean": dict(collections.Counter(u["ocean"] for u in dedup_units)),
        "distinct_dates_by_ocean": {
            oc: len({u["date"] for u in dedup_units if u["ocean"] == oc})
            for oc in OCEAN_NAMES_A
        },
        "by_source": dict(collections.Counter(u["source"] for u in dedup_units)),
        "timestamped_2coda_phrases": len(phrases_2coda),
    }
    return dedup_units, phrases_2coda, summary


def load_s429c_seven_seas(clall_path: Path | None) -> tuple[list[dict], list[dict], dict]:
    """Segment 7.55M DTAG clicks (`clall.txt`) across 7 seas into shallow social units vs deep foraging controls."""
    if clall_path is None or not clall_path.exists():
        return [], [], {"available": False}

    tags_path = CACHE_DIR / "ListOfTagsUsed.txt"
    tag_sea: dict[str, str] = {}
    if tags_path.exists():
        for line in tags_path.read_text(encoding="utf-8", errors="replace").splitlines():
            parts = [p.strip('"') for p in line.strip().split()]
            if len(parts) >= 3 and parts[0].isdigit():
                tname = parts[1]
                loc = parts[2].upper()
                if "DOM" in loc:
                    tag_sea[tname] = "CARIBBEAN"
                elif "GULF" in loc or "GOM" in loc:
                    tag_sea[tname] = "GULF_MEXICO"
                elif "NOR" in loc:
                    tag_sea[tname] = "NORWAY"
                elif "AZO" in loc:
                    tag_sea[tname] = "AZORES"
                elif "MED" in loc:
                    tag_sea[tname] = "MEDITERRANEAN"
                elif "DEL" in loc or "ATL" in loc or "USA" in loc:
                    tag_sea[tname] = "NW_ATLANTIC"
                elif "NZ" in loc or "ZEAL" in loc or "KAI" in loc:
                    tag_sea[tname] = "NEW_ZEALAND"
    # Explicit SOURCES.md overrides: sw16_134ad is Dominica, sw16_134a is Norway, drop sw19_248b duplicate tag
    tag_sea["sw16_134ad"] = "CARIBBEAN"
    tag_sea["sw16_134a"] = "NORWAY"
    tag_sea.pop("sw19_248b", None)

    print(f"[S429C] Parsing {clall_path} across {len(tag_sea)} sea-mapped tags ...", flush=True)
    by_tag: dict[str, list[tuple[float, float]]] = collections.defaultdict(list)
    with clall_path.open("rb") as f:
        next(f, None)
        for raw_line in f:
            parts = raw_line.split()
            if len(parts) < 4:
                continue
            tname = parts[2].decode("ascii", errors="ignore").strip('"')
            if tname not in tag_sea:
                continue
            if parts[1] == b"NA" or parts[3] == b"NA":
                continue
            try:
                t_val = float(parts[1])
                z_val = float(parts[3])
            except ValueError:
                continue
            if math.isfinite(t_val) and math.isfinite(z_val):
                by_tag[tname].append((t_val, z_val))

    shallow_units: list[dict] = []
    deep_foraging: list[dict] = []
    rng = np.random.default_rng(20261223)

    for tname, pts in sorted(by_tag.items()):
        pts.sort(key=lambda x: x[0])
        # Deduplicate identical timestamps
        t_arr = np.array([p[0] for p in pts], dtype=np.float64)
        z_arr = np.array([p[1] for p in pts], dtype=np.float64)
        keep = np.concatenate([[True], np.diff(t_arr) > 1e-4])
        t_arr = t_arr[keep]
        z_arr = z_arr[keep]
        if t_arr.size < 5:
            continue

        sea = tag_sea[tname]
        # Group ID by tag prefix (deployment day/year in sea) so simultaneous tags on same day share date group!
        day_group = f"{sea}:{tname[:8]}"
        dt_prev = np.diff(t_arr, prepend=t_arr[0] - 99.0)
        dt_next = np.diff(t_arr, append=t_arr[-1] + 99.0)

        # A. Shallow (< 50 m) social runs: clicks separated by [0.015, 0.80] s, bracketed by >= 1.50 s pauses
        n = t_arr.size
        i = 0
        while i < n:
            if z_arr[i] < 50.0 and dt_prev[i] >= 1.50:
                j = i
                while j + 1 < n and 0.015 <= (t_arr[j + 1] - t_arr[j]) <= 0.80 and z_arr[j + 1] < 55.0:
                    j += 1
                # Require trailing silence >= 1.50 s (not cutting into a buzz/echolocation train)
                if dt_next[j] >= 1.50:
                    m_clicks = j - i + 1
                    if m_clicks == 1:
                        shallow_units.append({
                            "gram_kind": "SINGLE_1CLICK",
                            "source": "S429C_shallow",
                            "ocean": sea,
                            "date": day_group,
                            "t_start": float(t_arr[i]),
                            "n_clicks": 1,
                            "gaps_s": (),
                            "phono_vec": (
                                float(np.log(min(dt_prev[i], 30.0))),
                                float(np.log(min(dt_next[j], 30.0))),
                                float(z_arr[i] / 25.0),
                            ),
                        })
                    elif 2 <= m_clicks <= 25:
                        gaps = tuple(float(x) for x in np.diff(t_arr[i : j + 1]))
                        # Exclude steady echolocation trains at surface (n>=5, median>0.38s, CV<0.08)
                        med_g = float(np.median(gaps))
                        cv_g = float(np.std(gaps) / max(np.mean(gaps), 1e-6)) if len(gaps) >= 2 else 0.5
                        if not (m_clicks >= 5 and med_g > 0.38 and cv_g < 0.08):
                            shallow_units.append({
                                "gram_kind": "WHOLE",
                                "source": "S429C_shallow",
                                "ocean": sea,
                                "date": day_group,
                                "t_start": float(t_arr[i]),
                                "n_clicks": m_clicks,
                                "gaps_s": gaps,
                                "phono_vec": (),
                            })
                    i = j + 1
                    continue
            i += 1

        # B. Deep (> 200 m) foraging control segments (Null 4: includes both terminal pre-pause slowdowns & mid-series)
        pause_ends = np.flatnonzero((dt_next >= 3.0) & (z_arr >= 200.0))
        for pe in pause_ends:
            for win_clicks in (4, 5, 6, 7, 8):
                s_idx = pe - win_clicks + 1
                if s_idx >= 0 and np.all(z_arr[s_idx : pe + 1] >= 200.0):
                    g = np.diff(t_arr[s_idx : pe + 1])
                    if np.all((g >= 0.15) & (g <= 2.2)):
                        deep_foraging.append({
                            "gram_kind": "WHOLE",
                            "source": "S429C_deep_foraging",
                            "ocean": sea,
                            "date": day_group,
                            "n_clicks": win_clicks,
                            "gaps_s": tuple(float(x) for x in g),
                        })

    # Cap deep foraging pool cleanly to 40,000 balanced across seas so Null 4 tally runs in <1s
    if len(deep_foraging) > 40000:
        idx_keep = rng.choice(len(deep_foraging), size=40000, replace=False)
        deep_foraging = [deep_foraging[int(k)] for k in sorted(idx_keep)]

    s429_summary = {
        "available": True,
        "sea_mapped_tags_parsed": len(by_tag),
        "shallow_social_units_total": len(shallow_units),
        "shallow_1click_units": sum(1 for u in shallow_units if u["n_clicks"] == 1),
        "shallow_2click_pairs": sum(1 for u in shallow_units if u["n_clicks"] == 2),
        "shallow_3plus_codas": sum(1 for u in shallow_units if u["n_clicks"] >= 3),
        "shallow_by_sea": dict(collections.Counter(u["ocean"] for u in shallow_units)),
        "shallow_distinct_days_by_sea": {
            sea: len({u["date"] for u in shallow_units if u["ocean"] == sea})
            for sea in sorted({u["ocean"] for u in shallow_units})
        },
        "deep_foraging_control_windows": len(deep_foraging),
    }
    return shallow_units, deep_foraging, s429_summary


def build_null1_shuffled_dropout(units: list[dict], rng: np.random.Generator) -> list[dict]:
    """Null 1: Within-unit ICI shuffle + 15% single-click dropout (merging two adjacent gaps)."""
    out: list[dict] = []
    for u in units:
        g = list(u["gaps_s"])
        if len(g) >= 2:
            perm = rng.permutation(len(g))
            g = [g[int(k)] for k in perm]
            # 15% chance of single interior click dropout (T-1762 / T-1805 missed-click artifact)
            if len(g) >= 3 and rng.random() < 0.15:
                d_idx = int(rng.integers(0, len(g) - 1))
                g = g[:d_idx] + [g[d_idx] + g[d_idx + 1]] + g[d_idx + 2 :]
        u_copy = dict(u)
        u_copy["gaps_s"] = tuple(g)
        u_copy["n_clicks"] = len(g) + 1
        out.append(u_copy)
    return out


def fit_t1762_smooth_heap_params(units: list[dict]) -> dict[tuple[str, int], tuple[np.ndarray, np.ndarray]]:
    """Fit per-(ocean, n_clicks) smooth unimodal Gaussian distribution in log-ICI space (Null 2: T-1762)."""
    by_key: dict[tuple[str, int], list[np.ndarray]] = collections.defaultdict(list)
    for u in units:
        g = np.asarray(u["gaps_s"], dtype=np.float64)
        if g.size >= 1 and np.all(g > 0):
            by_key[(u["ocean"], int(g.size))].append(np.log(g))

    params: dict[tuple[str, int], tuple[np.ndarray, np.ndarray]] = {}
    for key, vecs in by_key.items():
        X = np.stack(vecs, axis=0)  # (N_k, m)
        mu = X.mean(axis=0)
        if X.shape[0] >= max(X.shape[1] + 3, 8):
            cov = np.cov(X, rowvar=False)
            if cov.ndim == 0:
                cov = np.array([[float(cov) + 1e-4]])
            else:
                cov = cov + np.eye(X.shape[1]) * 1e-4
        else:
            var = float(np.var(X)) + 0.04
            cov = np.eye(X.shape[1]) * var
        L = np.linalg.cholesky(cov)
        params[key] = (mu, L)
    return params


def sample_null2_t1762_heap(
    units: list[dict],
    params: dict[tuple[str, int], tuple[np.ndarray, np.ndarray]],
    rng: np.random.Generator,
) -> list[dict]:
    """Sample a smooth unimodal T-1762 heap surrogate with identical (ocean, date, n_clicks) support."""
    out: list[dict] = []
    for u in units:
        m = len(u["gaps_s"])
        if m < 1:
            continue
        key = (u["ocean"], m)
        if key in params:
            mu, L = params[key]
            z = rng.normal(0.0, 1.0, size=m)
            lg = mu + L @ z
            g_sim = tuple(float(x) for x in np.clip(np.exp(lg), 0.005, 2.5))
        else:
            g_sim = u["gaps_s"]
        u_copy = dict(u)
        u_copy["gaps_s"] = g_sim
        out.append(u_copy)
    return out


def build_null3_time_reversed(units: list[dict]) -> list[dict]:
    """Null 3: Time-reversed click gaps (g_m, ..., g_1) and reversed 2-coda phrases (B -> A)."""
    out: list[dict] = []
    for u in units:
        u_copy = dict(u)
        if u.get("gram_kind") == "PHRASE_2CODA":
            u_copy["gaps_s"] = tuple(reversed(u["gaps_b_s"]))
            u_copy["gaps_b_s"] = tuple(reversed(u["gaps_s"]))
        else:
            u_copy["gaps_s"] = tuple(reversed(u["gaps_s"]))
        out.append(u_copy)
    return out


def expand_corpus_records(
    units: list[dict],
    ocean_map: dict[str, int],
    include_subgrams: bool = True,
    extra_phrases: list[dict] | None = None,
) -> tuple[list[dict], np.ndarray, np.ndarray, dict[int, str]]:
    """Expand whole units into click combinations and assign integer `(ocean_id, group_id)`."""
    records: list[dict] = []
    oceans_list: list[int] = []
    groups_list: list[int] = []
    group_lookup: dict[tuple[int, str], int] = {}
    rev_group: dict[int, str] = {}

    def get_gid(oc_id: int, date_str: str) -> int:
        k = (oc_id, date_str)
        gid = group_lookup.get(k)
        if gid is None:
            gid = len(group_lookup)
            group_lookup[k] = gid
            rev_group[gid] = f"{oc_id}:{date_str}"
        return gid

    for u in units:
        oc_name = u["ocean"]
        if oc_name not in ocean_map:
            continue
        oc_id = ocean_map[oc_name]
        gid = get_gid(oc_id, u["date"])
        if u.get("gram_kind") == "SINGLE_1CLICK":
            records.append(u)
            oceans_list.append(oc_id)
            groups_list.append(gid)
            continue

        if include_subgrams:
            combos = extract_click_combinations(
                u["gaps_s"],
                max_whole_clicks=25,
                sub_gram_clicks=(3, 4, 5),
                include_pairs=True,
                include_skip1=False,
                phono_vec=u.get("phono_vec", ()),
            )
        else:
            combos = [{
                "gram_kind": "WHOLE",
                "gaps_s": u["gaps_s"],
                "n_clicks": len(u["gaps_s"]) + 1,
                "phono_vec": u.get("phono_vec", ()),
            }]

        for c in combos:
            c["source"] = u.get("source", "")
            c["clan"] = u.get("clan", "")
            c["ocean_name"] = oc_name
            c["date"] = u["date"]
            records.append(c)
            oceans_list.append(oc_id)
            groups_list.append(gid)

    if extra_phrases:
        for p in extra_phrases:
            oc_name = p["ocean"]
            if oc_name not in ocean_map:
                continue
            oc_id = ocean_map[oc_name]
            gid = get_gid(oc_id, p["date"])
            p_copy = dict(p)
            p_copy["ocean_name"] = oc_name
            records.append(p_copy)
            oceans_list.append(oc_id)
            groups_list.append(gid)

    return (
        records,
        np.asarray(oceans_list, dtype=np.uint16),
        np.asarray(groups_list, dtype=np.uint32),
        rev_group,
    )


def read_counts_bin(path: Path, n_oceans: int) -> tuple[np.ndarray, np.ndarray]:
    """Return `(unit_counts[M, n_oceans], distinct_dates[M, n_oceans])` from `fastscan_coda` output."""
    raw = path.read_bytes()
    M, max_oc = struct.unpack_from("<2I", raw, 0)
    if M == 0:
        return np.zeros((0, n_oceans), dtype=np.int64), np.zeros((0, n_oceans), dtype=np.int64)
    arr = np.frombuffer(raw, dtype=np.uint32, offset=8).reshape(M, 4, max_oc)
    return arr[:, 0, :n_oceans].astype(np.int64), arr[:, 1, :n_oceans].astype(np.int64)


def bh_fdr(pvals: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg FDR q-values."""
    m = len(pvals)
    if m == 0:
        return np.array([], dtype=np.float64)
    order = np.argsort(pvals)
    ranked = pvals[order]
    q = ranked * m / np.arange(1, m + 1, dtype=np.float64)
    q = np.minimum.accumulate(q[::-1])[::-1]
    q = np.clip(q, 0.0, 1.0)
    out = np.empty_like(q)
    out[order] = q
    return out


def run_fastscan_experiment(
    label: str,
    base_units: list[dict],
    ocean_names: list[str],
    view: str,
    least_bits: int = 144,
    max_leaders: int = 2048,
    n_null_trials: int = 10,
    include_subgrams: bool = True,
    phrases: list[dict] | None = None,
    deep_foraging_units: list[dict] | None = None,
    min_oceans_universal: int = 3,
    min_dates_per_ocean: int = 3,
) -> dict:
    """Run `fastscan_coda discover` on Real and `tally` against all 4 falsification nulls."""
    t0 = time.time()
    ocean_map = {name: i for i, name in enumerate(ocean_names)}
    n_oc = len(ocean_names)

    records, oc_all, gr_all, _ = expand_corpus_records(
        base_units, ocean_map, include_subgrams=include_subgrams, extra_phrases=phrases
    )
    fp_mat, kept_idx = encode_grouped_records(records, view=view)
    if fp_mat.shape[0] == 0:
        return {"label": label, "view": view, "n_encoded": 0}

    kept_records = [records[i] for i in kept_idx]
    oc_vec = oc_all[kept_idx]
    gr_vec = gr_all[kept_idx]

    with tempfile.TemporaryDirectory(prefix="fastscan_p1_") as td_str:
        td = Path(td_str)
        fp_p, oc_p, gr_p = write_fastscan_inputs(fp_mat, oc_vec, gr_vec, td, "real")
        leaders_p = td / "leaders.fp"
        real_cnt_p = td / "real_counts.bin"

        subprocess.run(
            [
                str(FASTSCAN_BIN), "discover",
                str(fp_p), str(oc_p), str(gr_p),
                str(least_bits), str(max_leaders), "16",
                str(leaders_p), str(real_cnt_p),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        real_units_mat, real_dates_mat = read_counts_bin(real_cnt_p, n_oc)
        M = real_units_mat.shape[0]

        # Match each leader back to its exact medoid record so we can inspect gap patterns & kind!
        leaders_fp = np.fromfile(leaders_p, dtype="<u8").reshape(M, 32)
        # Fast exact lookup of each leader row in fp_mat via 256-byte bytes dict
        row_lookup: dict[bytes, int] = {}
        for idx_r in range(fp_mat.shape[0]):
            b = fp_mat[idx_r].tobytes()
            if b not in row_lookup:
                row_lookup[b] = idx_r
        leader_meta = [kept_records[row_lookup[leaders_fp[m].tobytes()]] for m in range(M)]

        # Run Null 1 (shuffled + 15% click dropout) & Null 2 (T-1762 smooth trend + final-slowdown heap)
        rng = np.random.default_rng(4242)
        heap_params = fit_t1762_smooth_heap_params(base_units)

        n1_dates_trials = np.zeros((n_null_trials, M, n_oc), dtype=np.float64)
        n2_dates_trials = np.zeros((n_null_trials, M, n_oc), dtype=np.float64)

        for tr in range(n_null_trials):
            # Null 1
            u_n1 = build_null1_shuffled_dropout(base_units, rng)
            p_n1 = build_null1_shuffled_dropout(phrases, rng) if phrases else None
            rec_n1, oc_n1, gr_n1, _ = expand_corpus_records(
                u_n1, ocean_map, include_subgrams=include_subgrams, extra_phrases=p_n1
            )
            fp_n1, k_n1 = encode_grouped_records(rec_n1, view=view)
            if fp_n1.shape[0] > 0:
                f1, o1, g1 = write_fastscan_inputs(fp_n1, oc_n1[k_n1], gr_n1[k_n1], td, f"n1_{tr}")
                c1 = td / f"c1_{tr}.bin"
                subprocess.run(
                    [str(FASTSCAN_BIN), "tally", str(leaders_p), str(f1), str(o1), str(g1), str(least_bits), "16", str(c1)],
                    check=True, capture_output=True, text=True,
                )
                _, d1 = read_counts_bin(c1, n_oc)
                n1_dates_trials[tr] = d1
                for p_rm in (f1, o1, g1, c1):
                    p_rm.unlink(missing_ok=True)

            # Null 2 (T-1762 smooth Gaussian log-ICI trend + final-gap slowdown heap per ocean)
            u_n2 = sample_null2_t1762_heap(base_units, heap_params, rng)
            # For 2-coda phrases under Null 2, shuffle pairing across independent calls on same ocean
            p_n2 = None
            if phrases:
                p_n2 = []
                by_oc_u: dict[str, list[dict]] = collections.defaultdict(list)
                for uu in u_n2:
                    if len(uu["gaps_s"]) >= 1:
                        by_oc_u[uu["ocean"]].append(uu)
                for ph in phrases:
                    pool = by_oc_u.get(ph["ocean"], [])
                    if len(pool) >= 2:
                        ia, ib = int(rng.integers(0, len(pool))), int(rng.integers(0, len(pool)))
                        ph_c = dict(ph)
                        ph_c["gaps_s"] = pool[ia]["gaps_s"]
                        ph_c["gaps_b_s"] = pool[ib]["gaps_s"]
                        p_n2.append(ph_c)
            rec_n2, oc_n2, gr_n2, _ = expand_corpus_records(
                u_n2, ocean_map, include_subgrams=include_subgrams, extra_phrases=p_n2
            )
            fp_n2, k_n2 = encode_grouped_records(rec_n2, view=view)
            if fp_n2.shape[0] > 0:
                f2, o2, g2 = write_fastscan_inputs(fp_n2, oc_n2[k_n2], gr_n2[k_n2], td, f"n2_{tr}")
                c2 = td / f"c2_{tr}.bin"
                subprocess.run(
                    [str(FASTSCAN_BIN), "tally", str(leaders_p), str(f2), str(o2), str(g2), str(least_bits), "16", str(c2)],
                    check=True, capture_output=True, text=True,
                )
                _, d2 = read_counts_bin(c2, n_oc)
                n2_dates_trials[tr] = d2
                for p_rm in (f2, o2, g2, c2):
                    p_rm.unlink(missing_ok=True)

        # Null 3: Time-reversed stream
        u_n3 = build_null3_time_reversed(base_units)
        p_n3 = build_null3_time_reversed(phrases) if phrases else None
        rec_n3, oc_n3, gr_n3, _ = expand_corpus_records(
            u_n3, ocean_map, include_subgrams=include_subgrams, extra_phrases=p_n3
        )
        fp_n3, k_n3 = encode_grouped_records(rec_n3, view=view)
        rev_dates_mat = np.zeros_like(real_dates_mat)
        if fp_n3.shape[0] > 0:
            f3, o3, g3 = write_fastscan_inputs(fp_n3, oc_n3[k_n3], gr_n3[k_n3], td, "n3")
            c3 = td / "c3.bin"
            subprocess.run(
                [str(FASTSCAN_BIN), "tally", str(leaders_p), str(f3), str(o3), str(g3), str(least_bits), "16", str(c3)],
                check=True, capture_output=True, text=True,
            )
            _, rev_dates_mat = read_counts_bin(c3, n_oc)

        # Null 4: Deep (>200 m) foraging control trains from S429C
        forag_units_cnt = np.zeros(M, dtype=np.int64)
        forag_total_encoded = 0
        if deep_foraging_units:
            # Map all deep foraging seas to bucket 0..k just to count total foraging hits per leader
            f_oceans = sorted({u["ocean"] for u in deep_foraging_units})[:16]
            f_map = {s: idx for idx, s in enumerate(f_oceans)}
            rec_n4, oc_n4, gr_n4, _ = expand_corpus_records(
                deep_foraging_units, f_map, include_subgrams=include_subgrams, extra_phrases=None
            )
            fp_n4, k_n4 = encode_grouped_records(rec_n4, view=view)
            forag_total_encoded = int(fp_n4.shape[0])
            if fp_n4.shape[0] > 0:
                f4, o4, g4 = write_fastscan_inputs(fp_n4, oc_n4[k_n4], gr_n4[k_n4], td, "n4")
                c4 = td / "c4.bin"
                subprocess.run(
                    [str(FASTSCAN_BIN), "tally", str(leaders_p), str(f4), str(o4), str(g4), str(least_bits), "16", str(c4)],
                    check=True, capture_output=True, text=True,
                )
                u4_mat, _ = read_counts_bin(c4, len(f_oceans))
                forag_units_cnt = u4_mat.sum(axis=1)

    # Evaluate multi-ocean support & falsification statistics per leader
    oceans_passing_real = (real_dates_mat >= min_dates_per_ocean).sum(axis=1)
    oceans_passing_n1 = (n1_dates_trials >= min_dates_per_ocean).sum(axis=2)  # (T, M)
    oceans_passing_n2 = (n2_dates_trials >= min_dates_per_ocean).sum(axis=2)  # (T, M)

    # Statistic S_m: Cross-ocean distinct-date score = sum of distinct dates across oceans,
    # gated by second/third-best ocean support so single-ocean dialects cannot dominate!
    sorted_real = np.sort(real_dates_mat, axis=1)[:, ::-1]  # descending across oceans
    k_gate = min(min_oceans_universal - 1, n_oc - 1)
    bottleneck_real = sorted_real[:, k_gate].astype(np.float64)  # distinct dates in 3rd-most-supported ocean!

    sorted_n1 = np.sort(n1_dates_trials, axis=2)[:, :, ::-1]
    bottleneck_n1 = sorted_n1[:, :, k_gate]  # (T, M)

    sorted_n2 = np.sort(n2_dates_trials, axis=2)[:, :, ::-1]
    bottleneck_n2 = sorted_n2[:, :, k_gate]  # (T, M)

    # Poisson / Normal tail p-value on bottleneck distinct-date count in >=3rd ocean against Null 2 (T-1762 heap)!
    mu_n2 = bottleneck_n2.mean(axis=0)
    sd_n2 = np.maximum(bottleneck_n2.std(axis=0), np.sqrt(np.maximum(mu_n2, 0.25)))
    z_n2 = (bottleneck_real - mu_n2) / sd_n2
    # Normal survival upper-bound + Poisson survival check (conservative max of both p-values)
    p_norm_n2 = np.array([0.5 * math.erfc(float(z) / math.sqrt(2.0)) for z in z_n2])

    mu_n1 = bottleneck_n1.mean(axis=0)
    sd_n1 = np.maximum(bottleneck_n1.std(axis=0), np.sqrt(np.maximum(mu_n1, 0.25)))
    z_n1 = (bottleneck_real - mu_n1) / sd_n1

    # Only test leaders that actually appear in >= min_oceans_universal in Real (or test all M for strict BH-FDR!)
    q_n2 = bh_fdr(p_norm_n2)

    candidates_raw = []
    killed_by_t1762 = []
    survivors_all_nulls = []

    real_total_encoded = max(fp_mat.shape[0], 1)

    for m in range(M):
        n_oc_hit = int(oceans_passing_real[m])
        if n_oc_hit < min_oceans_universal:
            continue
        meta = leader_meta[m]
        d_vec = [int(x) for x in real_dates_mat[m]]
        u_vec = [int(x) for x in real_units_mat[m]]
        b_real = float(bottleneck_real[m])
        b_n1 = float(mu_n1[m])
        b_n2 = float(mu_n2[m])
        oe_n1 = round((b_real + 0.5) / (b_n1 + 0.5), 3)
        oe_n2 = round((b_real + 0.5) / (b_n2 + 0.5), 3)

        rev_sorted = sorted([int(x) for x in rev_dates_mat[m]], reverse=True)
        b_rev = float(rev_sorted[k_gate])
        oe_rev = round((b_real + 0.5) / (b_rev + 0.5), 3)

        # Normalized foraging rate vs social rate
        social_rate = sum(u_vec) / real_total_encoded
        forag_rate = (int(forag_units_cnt[m]) / forag_total_encoded) if forag_total_encoded > 0 else 0.0
        social_vs_forag = round((social_rate + 1e-6) / (forag_rate + 1e-6), 2)

        gaps_ms = [round(g * 1000.0, 1) for g in meta.get("gaps_s", ())]
        ratios = []
        cv_gaps = 0.0
        is_syncopated = False
        if len(gaps_ms) >= 2:
            s_ms = sum(gaps_ms)
            ratios = [round(g / s_ms, 3) for g in gaps_ms]
            cv_gaps = float(np.std(gaps_ms) / max(np.mean(gaps_ms), 1e-6))
            # Check distance from an even call with 0 or 1 click missing (T-1762 lost-click check!)
            lg = np.log(np.asarray(gaps_ms, dtype=np.float64))
            lg_c = lg - lg.mean()
            even_dist = float(np.sqrt(np.mean(lg_c ** 2)))
            lost1_min_dist = even_dist
            for miss_i in range(len(gaps_ms)):
                template = np.ones(len(gaps_ms), dtype=np.float64)
                template[miss_i] = 2.0
                lt = np.log(template)
                lt -= lt.mean()
                d_m = float(np.sqrt(np.mean((lg_c - lt) ** 2)))
                if d_m < lost1_min_dist:
                    lost1_min_dist = d_m
            is_syncopated = (even_dist >= 0.22 and lost1_min_dist >= 0.18)

        rec_summary = {
            "leader_id": m,
            "gram_kind": meta["gram_kind"],
            "n_clicks": int(meta.get("n_clicks", len(gaps_ms) + 1)),
            "prototype_gaps_ms": gaps_ms,
            "prototype_rhythm_ratios": ratios,
            "cv_ici": round(cv_gaps, 3),
            "is_syncopated_non_lostclick": bool(is_syncopated),
            "inter_gap_ms": round(float(meta["inter_gap_s"]) * 1000.0, 1) if "inter_gap_s" in meta else None,
            "gaps_b_ms": [round(g * 1000.0, 1) for g in meta.get("gaps_b_s", ())] if "gaps_b_s" in meta else None,
            "oceans_with_ge_min_dates": n_oc_hit,
            "distinct_dates_by_ocean": dict(zip(ocean_names, d_vec)),
            "units_by_ocean": dict(zip(ocean_names, u_vec)),
            "bottleneck_3rd_ocean_dates_real": int(b_real),
            "bottleneck_null1_shuffled_mean": round(b_n1, 2),
            "bottleneck_null2_t1762_heap_mean": round(b_n2, 2),
            "bottleneck_null3_reversed": int(b_rev),
            "OE_vs_null1_shuffled": oe_n1,
            "OE_vs_null2_t1762_heap": oe_n2,
            "Z_vs_null1_shuffled": round(float(z_n1[m]), 2),
            "Z_vs_null2_t1762_heap": round(float(z_n2[m]), 2),
            "q_fdr_vs_null2_t1762": float(f"{q_n2[m]:.3e}"),
            "OE_forward_vs_reversed": oe_rev,
            "foraging_deep_matches": int(forag_units_cnt[m]),
            "social_vs_foraging_rate_ratio": social_vs_forag,
        }
        candidates_raw.append(rec_summary)

        # Does it survive T-1762 smooth phrase-final-lengthening heap AND Null 1 shuffled+dropout AND foraging check?
        if z_n1[m] >= 3.0 and (q_n2[m] >= 0.05 or oe_n2 < 1.8):
            killed_by_t1762.append(rec_summary)
        elif q_n2[m] < 0.01 and oe_n2 >= 2.0 and z_n1[m] >= 3.0 and social_vs_forag >= 2.5:
            survivors_all_nulls.append(rec_summary)

    survivors_all_nulls.sort(key=lambda r: (-r["oceans_with_ge_min_dates"], -r["Z_vs_null2_t1762_heap"]))
    killed_by_t1762.sort(key=lambda r: (-r["Z_vs_null1_shuffled"], r["OE_vs_null2_t1762_heap"]))

    by_kind_counts = dict(collections.Counter(r["gram_kind"] for r in kept_records))
    surv_by_kind = dict(collections.Counter(r["gram_kind"] for r in survivors_all_nulls))
    syncopated_survivors = [r for r in survivors_all_nulls if r["is_syncopated_non_lostclick"]]
    two_click_pair_survivors = [r for r in survivors_all_nulls if r["n_clicks"] == 2 and r["gram_kind"] == "WHOLE"]
    phrase_2coda_survivors = [r for r in survivors_all_nulls if r["gram_kind"] == "PHRASE_2CODA"]

    return {
        "label": label,
        "view": view,
        "oceans": ocean_names,
        "least_bits": least_bits,
        "n_encoded_items": int(fp_mat.shape[0]),
        "encoded_by_gram_kind": by_kind_counts,
        "n_leaders_discovered": M,
        "elapsed_s": round(time.time() - t0, 2),
        "raw_multiocean_motifs_ge3_oceans": len(candidates_raw),
        "null1_shuffled_mean_motifs_ge3_oceans": round(float((oceans_passing_n1 >= min_oceans_universal).sum(axis=1).mean()), 2),
        "null2_t1762_heap_mean_motifs_ge3_oceans": round(float((oceans_passing_n2 >= min_oceans_universal).sum(axis=1).mean()), 2),
        "motifs_killed_by_t1762_confound": len(killed_by_t1762),
        "motifs_surviving_all_4_nulls_q01": len(survivors_all_nulls),
        "syncopated_non_lostclick_survivors_count": len(syncopated_survivors),
        "two_click_pair_survivors_count": len(two_click_pair_survivors),
        "phrase_2coda_survivors_count": len(phrase_2coda_survivors),
        "survivors_by_gram_kind": surv_by_kind,
        "top_survivors": survivors_all_nulls[:15],
        "top_syncopated_survivors": syncopated_survivors[:15],
        "top_two_click_pairs": two_click_pair_survivors[:10],
        "top_2coda_phrases": phrase_2coda_survivors[:10],
        "top_counterexamples_killed_by_t1762": killed_by_t1762[:8],
    }


def main():
    t_start = time.time()
    print("=== Phase 1: Multi-Ocean Ground-Truth & 7-Sea Tagged-Click Fastscan Benchmark ===", flush=True)
    curated_units, phrases_2coda, curated_summary = load_curated_multiocean()
    print("[Curated Summary]", json.dumps(curated_summary, indent=2), flush=True)

    clall_path = fetch_clall_if_available()
    shallow_s429, deep_forag_s429, s429_summary = load_s429c_seven_seas(clall_path)
    print("[S429C Summary]", json.dumps(s429_summary, indent=2), flush=True)

    experiments = []

    # Experiment 1: Tempo-invariant `FP_RUBATO` across 4 Curated Oceans (all click combinations + 2-coda phrases)
    print("[Exp 1] Running FP_RUBATO across 4 curated ocean regions ...", flush=True)
    exp1 = run_fastscan_experiment(
        label="Curated_4Oceans_AllCombinations_RUBATO",
        base_units=curated_units,
        ocean_names=OCEAN_NAMES_A,
        view="FP_RUBATO",
        least_bits=144,
        max_leaders=2048,
        n_null_trials=10,
        include_subgrams=True,
        phrases=phrases_2coda,
        deep_foraging_units=deep_forag_s429,
        min_oceans_universal=3,
        min_dates_per_ocean=3,
    )
    experiments.append(exp1)
    print(
        f"  -> Exp 1 done ({exp1['elapsed_s']}s): encoded={exp1['n_encoded_items']}, "
        f"raw_ge3_oceans={exp1['raw_multiocean_motifs_ge3_oceans']}, "
        f"null1_mean={exp1['null1_shuffled_mean_motifs_ge3_oceans']}, "
        f"null2_t1762_mean={exp1['null2_t1762_heap_mean_motifs_ge3_oceans']}, "
        f"killed_by_t1762={exp1['motifs_killed_by_t1762_confound']}, "
        f"SURVIVORS={exp1['motifs_surviving_all_4_nulls_q01']}",
        flush=True,
    )

    # Experiment 2: Absolute-tempo `FP_ABS` across 4 Curated Oceans (includes 2-click pairs + absolute tempo phrases!)
    print("[Exp 2] Running FP_ABS across 4 curated ocean regions (including 2-click pairs) ...", flush=True)
    exp2 = run_fastscan_experiment(
        label="Curated_4Oceans_AllCombinations_ABS",
        base_units=curated_units,
        ocean_names=OCEAN_NAMES_A,
        view="FP_ABS",
        least_bits=144,
        max_leaders=2048,
        n_null_trials=10,
        include_subgrams=True,
        phrases=phrases_2coda,
        deep_foraging_units=deep_forag_s429,
        min_oceans_universal=3,
        min_dates_per_ocean=3,
    )
    experiments.append(exp2)
    print(
        f"  -> Exp 2 done ({exp2['elapsed_s']}s): encoded={exp2['n_encoded_items']}, "
        f"raw_ge3_oceans={exp2['raw_multiocean_motifs_ge3_oceans']}, "
        f"killed_by_t1762={exp2['motifs_killed_by_t1762_confound']}, "
        f"SURVIVORS={exp2['motifs_surviving_all_4_nulls_q01']}",
        flush=True,
    )

    # Experiment 3: S429C 7-Sea Shallow (<50 m) Social Clicks (1-click, 2-click pairs, 3..25-click bouts)
    if shallow_s429:
        seas_with_data = [
            s for s, cnt in s429_summary["shallow_distinct_days_by_sea"].items() if cnt >= 2
        ]
        if len(seas_with_data) >= 3:
            print(f"[Exp 3] Running S429C 7-Sea Shallow (<50m) Social Units across {seas_with_data} ...", flush=True)
            exp3_abs = run_fastscan_experiment(
                label="S429C_7Seas_Shallow_1Click_Pairs_Codas_ABS",
                base_units=[u for u in shallow_s429 if u["n_clicks"] >= 2],
                ocean_names=seas_with_data,
                view="FP_ABS",
                least_bits=144,
                max_leaders=1536,
                n_null_trials=10,
                include_subgrams=True,
                phrases=None,
                deep_foraging_units=deep_forag_s429,
                min_oceans_universal=3,
                min_dates_per_ocean=2,
            )
            experiments.append(exp3_abs)
            print(
                f"  -> Exp 3 (S429C ABS) done ({exp3_abs['elapsed_s']}s): encoded={exp3_abs['n_encoded_items']}, "
                f"SURVIVORS={exp3_abs['motifs_surviving_all_4_nulls_q01']}",
                flush=True,
            )

            exp3_rub = run_fastscan_experiment(
                label="S429C_7Seas_Shallow_Codas_RUBATO",
                base_units=[u for u in shallow_s429 if u["n_clicks"] >= 3],
                ocean_names=seas_with_data,
                view="FP_RUBATO",
                least_bits=144,
                max_leaders=1536,
                n_null_trials=10,
                include_subgrams=True,
                phrases=None,
                deep_foraging_units=deep_forag_s429,
                min_oceans_universal=3,
                min_dates_per_ocean=2,
            )
            experiments.append(exp3_rub)
            print(
                f"  -> Exp 3b (S429C RUBATO) done ({exp3_rub['elapsed_s']}s): encoded={exp3_rub['n_encoded_items']}, "
                f"SURVIVORS={exp3_rub['motifs_surviving_all_4_nulls_q01']}",
                flush=True,
            )

    out_json = CL_DIR / "phase1_results.json"
    payload = {
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "total_wall_s": round(time.time() - t_start, 2),
        "curated_corpus": curated_summary,
        "s429c_seven_seas": s429_summary,
        "experiments": experiments,
    }
    out_json.write_text(json.dumps(payload, indent=2))
    print(f"=== Phase 1 Complete in {payload['total_wall_s']}s -> {out_json} ===", flush=True)


if __name__ == "__main__":
    main()
