"""Usage: python3 -I experiments/listener_rule_check.py DATA_DIR [--gate]

Independent recount of listener-rule-plan.md on the 2014-2016 tags. Written from that plan, the plans of T-465, T-737
and T-1056 and the result pages of the first two, without reading listener_rule.py or the parents' code. DATA_DIR holds
S19A/ and S01/, checked by SHA-256. --gate prints the anchors and counts only. Nothing is written.
"""

import argparse
import csv
import hashlib
from bisect import bisect_right
from collections import Counter, defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from itertools import combinations, pairwise, takewhile
from math import exp, sqrt
from pathlib import Path
from statistics import median

import numpy as np

SECOND = 10**22
OWN, CUE, UNKNOWN = range(3)
DIST_OWN, DIST_CUE = Fraction(".05"), Fraction(".10")
INPUTS = (
    ("S19A/dswp-2014-2016-retagged-maor-2025.csv", "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"),
    ("S01/DominicaCodas.csv", "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"),
)


@dataclass(frozen=True)
class Coda:
    line: int
    start: int
    reach: int
    complete: bool
    focal: bool | None
    clicks: int
    gaps: tuple[int, ...]
    ipi: Fraction | None
    reliable: bool


@dataclass(frozen=True)
class Listener:
    date: date
    codas: list[Coda]
    roles: list[int]


@dataclass(frozen=True)
class Silence:
    origin: int
    length: int
    event: bool


def ticks(value: str) -> int:
    scaled = Fraction(value or "0") * SECOND
    assert scaled.denominator == 1, value
    return scaled.numerator


def load(root: Path) -> tuple[dict[str, list[Coda]], dict[str, date]]:
    for name, digest in INPUTS:
        with (root / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                raise SystemExit(f"SHA-256 mismatch: {name}")
    with (root / INPUTS[1][0]).open(encoding="utf-8-sig", newline="") as stream:
        dates = {
            r["codaNUM2018"]: datetime.strptime(r["Date"].replace("-", "/"), "%d/%m/%Y").date()
            for r in csv.DictReader(stream)
            if r["Date"]
        }
    tags: dict[str, list[Coda]] = defaultdict(list)
    votes: dict[str, Counter[date]] = defaultdict(Counter)
    with (root / INPUTS[0][0]).open(encoding="utf-8-sig", newline="") as stream:
        for line, r in enumerate(csv.DictReader(stream), 2):
            tag, start, clicks = r["Tag"], ticks(r["TsTo"]), int(r["nClicks"])
            gaps = tuple(ticks(r[f"ICI{i}"]) for i in range(1, min(clicks, 41)))
            known = list(takewhile(lambda gap: gap > 0, gaps))
            ipis = [v for i in range(1, 41) if 0 < (v := Fraction(r[f"IPI{i}"] or "0")) != 65535]
            assert all(v < 20 for v in ipis)  # On these inputs, both parents' IPI filters coincide.
            ipi = median(ipis) if ipis else None
            agree = sum(abs(v - ipi) <= DIST_OWN for v in ipis) if ipi is not None else 0
            focal = bool(Fraction(r["Focal"])) if r["Focal"] else None
            tags[tag].append(
                Coda(
                    line,
                    start,
                    start + sum(known),
                    clicks <= 40 and len(known) == clicks - 1,
                    focal,
                    clicks,
                    gaps,
                    ipi,
                    clicks >= 4 and bool(ipis) and 5 * agree >= 3 * len(ipis),
                )
            )
            if r["codaNUM2018"] in dates:
                votes[tag][dates[r["codaNUM2018"]]] += 1
    tag_dates = {tag: votes[tag].most_common(1)[0][0] for tag in tags}
    assert all(tag_dates[tag].year == 2016 for tag in ("sw115b", "sw133b", "sw134a"))
    for codas in tags.values():
        codas.sort(key=lambda c: (c.start, c.line))
    return tags, tag_dates


def duplicate_flags(tags: dict[str, list[Coda]], dates: dict[str, date]) -> set[int]:
    groups: dict[tuple[date, int], list[tuple[str, Coda]]] = defaultdict(list)
    for tag, codas in tags.items():
        for c in codas:
            groups[dates[tag], c.clicks].append((tag, c))
    return {
        line
        for group in groups.values()
        for (tag, c), (other_tag, other) in combinations(group, 2)
        if tag != other_tag
        and (c.focal or other.focal)
        and all(abs(x - y) <= SECOND // 500 for x, y in zip(c.gaps, other.gaps, strict=True))
        for line in (c.line, other.line)
    }


def clusters(codas: list[Coda]) -> Iterator[tuple[list[Coda], int]]:
    if not codas:
        return
    first, reach = 0, codas[0].reach
    for i, c in enumerate(codas):
        if c.start > reach + 30 * SECOND:
            yield codas[first:i], reach
            first, reach = i, c.reach
        else:
            reach = max(reach, c.reach)
    yield codas[first:], reach


def reliable_ipis(codas: list[Coda]) -> list[Fraction]:
    return [c.ipi for c in codas if c.reliable and c.ipi is not None]


def centres(codas: list[Coda]) -> Iterator[Fraction]:
    values = sorted(reliable_ipis(codas))
    splits = [0, *(i for i in range(1, len(values)) if values[i] - values[i - 1] > Fraction(".04")), len(values)]
    voices = [(median(group), group) for a, b in pairwise(splits) if b - a >= 8 and (group := values[a:b])]
    for i, (centre, group) in enumerate(voices):
        if (
            median([abs(v - centre) for v in group]) <= Fraction(".035")
            and all(abs(v - centre) >= DIST_CUE for j, (v, _) in enumerate(voices) if j != i)
            and sum(abs(v - centre) <= DIST_OWN for v in values) >= 8
        ):
            yield centre


def classify(c: Coda, centre: Fraction) -> int:
    if not c.reliable or c.ipi is None:
        return UNKNOWN
    distance = abs(c.ipi - centre)
    return OWN if distance <= DIST_OWN else CUE if distance >= DIST_CUE else UNKNOWN


def listener(day: date, codas: list[Coda], centre: Fraction, use_labels: bool = False) -> Listener:
    roles = [classify(c, centre) for c in codas]
    if use_labels:
        roles = [OWN if c.focal else CUE if role == CUE else UNKNOWN for c, role in zip(codas, roles, strict=True)]
    return Listener(day, codas, roles)


def study_rows(tags: dict[str, list[Coda]], dates: dict[str, date]) -> dict[str, list[Listener]]:
    rows: dict[str, list[Listener]] = {k: [] for k in ("B", "C", "D-wearer", "D-pure", "D-all", "B on D's clusters")}
    for tag, codas in tags.items():
        day = dates[tag]
        ref = reliable_ipis([c for c in codas if c.focal])
        if len(ref) >= 8:
            rows["B"].append(listener(day, codas, median(ref), use_labels=True))
            rows["C"].append(listener(day, codas, median(ref)))
        for cluster, _ in clusters(codas):
            for centre in centres(cluster):
                blind = listener(day, cluster, centre)
                own = [c for c, role in zip(cluster, blind.roles, strict=True) if role == OWN]
                wearers = sum(c.focal is True for c in own)
                rows["D-all"].append(blind)
                if 2 * wearers >= len(own):
                    rows["D-wearer"].append(blind)
                    rows["B on D's clusters"].append(listener(day, cluster, centre, use_labels=True))
                if 10 * wearers >= 9 * len(own):
                    rows["D-pure"].append(blind)
    return rows


def cut_unknown(origin: int, stop: int, starts: list[int]) -> int:
    i = bisect_right(starts, origin)
    return min(stop, starts[i]) if i < len(starts) else stop


def silences(subject: Listener, flags: set[int], joining: bool) -> list[Silence]:
    role_of = dict(zip((c.line for c in subject.codas), subject.roles, strict=True))
    known = [c for c in subject.codas if role_of[c.line] != UNKNOWN]
    unknown = [c.start for c in subject.codas if role_of[c.line] == UNKNOWN]
    flagged = [c for c in known if c.line in flags]
    flagged_starts = [c.start for c in flagged]
    # Prefix maximum reach tests intersection with the full lookback window.
    flagged_reach: list[int] = []
    for c in flagged:
        flagged_reach.append(max(c.reach, flagged_reach[-1]) if flagged_reach else c.reach)
    blocked = sorted(c.reach for c in known if role_of[c.line] == CUE and not c.complete)
    own = [c for c in known if role_of[c.line] == OWN]
    following = dict(zip((c.line for c in own), own[1:]))
    results = []
    for cluster, reach in clusters(known):
        last_start = cluster[-1].start
        for c in cluster:
            if role_of[c.line] != OWN or not c.complete or c.line in flags:
                continue
            origin = c.reach
            nxt = following.get(c.line)
            if nxt is not None and nxt.start <= origin:
                continue
            stop, event = min(origin + 60 * SECOND, reach), False
            if nxt is not None and nxt.start <= min(stop, last_start):
                stop, event = nxt.start, True
            i = bisect_right(blocked, origin)
            if i and origin < blocked[i - 1] + 7 * SECOND:
                continue
            if i < len(blocked) and blocked[i] <= stop:
                stop, event = blocked[i], False
            if not joining and nxt is not None and nxt.line in flags:
                continue
            i = bisect_right(flagged_starts, origin if joining else stop)
            if i and flagged_reach[i - 1] >= origin - 60 * SECOND:
                continue
            if joining and i < len(flagged_starts) and flagged_starts[i] <= stop:
                stop, event = flagged_starts[i], False
            if (cut := cut_unknown(origin, stop, unknown)) < stop:
                stop, event = cut, False
            if stop > origin:
                results.append(Silence(origin, stop - origin, event))
    return results


@dataclass(frozen=True)
class Risks:
    x: np.ndarray
    bounds: np.ndarray
    events: np.ndarray
    observed: np.ndarray


def risks(
    subject: Listener, cases: list[Silence], flags: set[int], joining: bool, anchor_split: bool
) -> Iterator[tuple[list[list[float]], np.ndarray]]:
    others = [c for c, role in zip(subject.codas, subject.roles, strict=True) if role == CUE]
    own = [c for c, role in zip(subject.codas, subject.roles, strict=True) if role == OWN]
    ends = sorted(c.reach for c in others if c.complete)
    starts = [c.start for c in others]
    own_ends = sorted(c.reach for c in own if c.complete and c.line not in flags)
    cue_ends = ends
    if anchor_split:
        reference = [c.ipi for c in own if c.ipi is not None and (not joining or (c.complete and c.line not in flags))]
        centre = median(reference) if len(reference) >= (1 if joining else 10) else None

        def near(c: Coda) -> bool:
            return centre is not None and c.ipi is not None and abs(c.ipi - centre) <= DIST_CUE

        if joining:
            near_starts = [c.start for c in others if near(c)]
            far_starts = [c.start for c in others if not near(c)]
        else:
            cue_ends = sorted(c.reach for c in others if c.complete and not near(c))
    logs = np.log1p(np.arange(len(subject.codas) + 1)).tolist()
    count = bisect_right

    def exposure(t: int) -> list[float]:
        left = t - 60 * SECOND
        end2 = t - 2 * SECOND
        w = logs[count(own_ends, t) - count(own_ends, left)]
        a = logs[count(ends, end2) - count(ends, left)]
        z_end = count(cue_ends, t) > count(cue_ends, end2)
        if not joining:
            return [z_end, a, w]
        on1 = t - SECOND
        b = logs[count(starts, on1) - count(starts, left)]
        if anchor_split:
            return [
                count(far_starts, t) > count(far_starts, on1),
                z_end,
                a,
                b,
                w,
                count(near_starts, t) > count(near_starts, on1),
            ]
        return [count(starts, t) > count(starts, on1), z_end, a, b, w]

    for elapsed in sorted({c.length for c in cases if c.event}):
        at_risk = [c for c in cases if c.length >= elapsed]
        x = [exposure(c.origin + elapsed) for c in at_risk]
        targets = [row for c, row in zip(at_risk, x, strict=True) if c.event and c.length == elapsed]
        yield x, np.r_[np.sum(targets, axis=0), len(targets)]


def design(
    subjects: list[Listener], cohorts: list[list[Silence]], flags: set[int], joining: bool, anchor_split: bool
) -> tuple[list[Risks], int, float]:
    by_date: dict[date, list[tuple[list[list[float]], np.ndarray]]] = defaultdict(list)
    for subject, cases in zip(subjects, cohorts, strict=True):
        if any(c.event for c in cases):
            by_date[subject.date].extend(risks(subject, cases, flags, joining, anchor_split))
    blocks = []
    observed, expected = 0, 0.0
    for day in sorted(by_date):
        groups = by_date[day]
        x = np.concatenate([risk for risk, _ in groups])
        # Breslow tie multiplicities equal the number of cases at each elapsed time.
        sizes = np.array([len(risk) for risk, _ in groups])
        bounds = np.r_[0, sizes.cumsum()[:-1]]
        targets = np.array([target[:-1] for _, target in groups])
        multiplicity = np.array([target[-1] for _, target in groups])
        observed += int(targets[:, 0].sum())
        expected += float(np.dot(multiplicity, np.add.reduceat(x[:, 0], bounds) / sizes))
        blocks.append(Risks(x, bounds, multiplicity, targets.sum(axis=0)))
    return blocks, observed, expected


def fit(blocks: list[Risks], width: int) -> np.ndarray:
    beta = np.zeros(width)
    for _ in range(100):
        gradient = -beta
        information = np.eye(width)
        for block in blocks:
            x, first, events = block.x, block.bounds, block.events
            sizes = np.diff(np.r_[first, len(x)])
            eta = x @ beta
            weights = np.exp(eta - np.repeat(np.maximum.reduceat(eta, first), sizes))
            totals = np.add.reduceat(weights, first)
            wx = weights[:, None] * x
            means = np.add.reduceat(wx, first, axis=0) / totals[:, None]
            gradient += block.observed - events @ means
            normalized = weights * np.repeat(events / totals, sizes)
            information += x.T @ (normalized[:, None] * x) - means.T @ (events[:, None] * means)
        step = np.linalg.solve(information, gradient)
        beta += step
        if np.max(np.abs(step)) < 1e-10:
            return beta
    raise RuntimeError("Cox fit did not converge")


def measure(cases: list[list[Silence]]) -> tuple[int, int]:
    return sum(map(len, cases)), sum(c.event for cohort in cases for c in cohort)


def score(
    name: str, subjects: list[Listener], cases: list[list[Silence]], flags: set[int], joining: bool, gate: bool = False
) -> tuple[int, float, float]:
    split = name == "A'"
    blocks, observed, expected = design(subjects, cases, flags, joining, split)
    width = 5 + split if joining else 3
    beta = fit(blocks, width)
    hr = exp(beta[0])
    model = "T-737" if joining else "T-465"
    if gate:
        print(f"{name} {model} O={observed} E_own={expected:.6f} HR={hr:.6f}")
    else:
        deleted = np.array([fit(blocks[:i] + blocks[i + 1 :], width)[0] for i in range(len(blocks))])
        se = (
            sqrt((len(deleted) - 1) / len(deleted) * np.sum((deleted - deleted.mean()) ** 2))
            if len(deleted)
            else float("nan")
        )
        n, events = measure(cases)
        end = f" end_HR={exp(beta[1]):.6f}" if joining else ""
        print(
            f"{name} {model} silences={n} events={events} O={observed} E_own={expected:.6f} "
            f"beta={beta[0]:.6f} HR={hr:.6f} CI={exp(beta[0] - 1.96 * se):.6f}–{exp(beta[0] + 1.96 * se):.6f}{end}"
        )
    return observed, expected, hr


def gate_counts(name: str, subjects: list[Listener]) -> None:
    counts = Counter(
        (role, c.focal) for subject in subjects for c, role in zip(subject.codas, subject.roles, strict=True)
    )
    labels = ("own", "cue", "unknown")
    print(
        f"{name} listeners={len(subjects)} "
        + " ".join(f"{label}(wearer={counts[i, True]},other={counts[i, False]})" for i, label in enumerate(labels))
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("--gate", action="store_true")
    args = parser.parse_args()
    assert cut_unknown(10, 20, [9, 10, 15, 20]) == 15 and cut_unknown(10, 20, [10, 20]) == 20
    tags, dates = load(args.data_dir)
    flags = duplicate_flags(tags, dates)
    assert len(flags) == 457, len(flags)
    eligible = {tag: codas for tag, codas in tags.items() if any(c.focal is not None for c in codas)}
    anchors = [Listener(dates[tag], codas, [OWN if c.focal else CUE for c in codas]) for tag, codas in eligible.items()]
    models = [(joining, [silences(subject, flags, joining) for subject in anchors]) for joining in (False, True)]
    targets = ((135, "157.54", "0.781"), (262, "135.90", "2.54"), (110, "110.97", "0.946"), (160, "90.57", "2.14"))
    for (name, (joining, cases)), (obs, exp_at, hr_at) in zip(
        ((name, model) for name in ("A", "A'") for model in models), targets, strict=True
    ):
        o, e, hr = score(name, anchors, cases, flags, joining, args.gate)
        # Compare published rounded figures; the full-precision fit is printed unchanged.
        hr_display = Decimal(f"{hr:.4f}").quantize(Decimal(hr_at), rounding=ROUND_HALF_UP)
        if (o, f"{e:.2f}", hr_display) != (obs, exp_at, Decimal(hr_at)):
            raise SystemExit("failed instrument: anchor mismatch")
    for name, subjects in study_rows(eligible, dates).items():
        gate_counts(name, subjects)
        for joining in (False, True):
            cohorts = [silences(subject, flags, joining) for subject in subjects]
            if args.gate:
                n, events = measure(cohorts)
                print(f"{name} {'T-737' if joining else 'T-465'} silences={n} events={events}")
            else:
                score(name, subjects, cohorts, flags, joining)


if __name__ == "__main__":
    main()
