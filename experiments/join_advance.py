"""T-1000. Does a non-wearer's arrival help predict an early wearer start?"""
import argparse
import hashlib
import math
import sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import io, special, stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from join_pulse import DEV, LATER, MS, SEED, Call, S, inventory, pulse_medians, read
from join_views import counterparts

BIN = 200 * MS
RELEASE = {"061b": 26830, "078a": 35600, "085a": 34260, "090b": 32485,
           "106a": 30655, "114b": 23390, "119b": 31620}
TENTH = Fraction(1, 10)


@dataclass
class Step:
    a: Call
    b: Call
    c: Call
    t: int
    history: tuple
    cues: list
    second: bool
    distinct: bool

    @property
    def event(self):
        return self.t <= self.c.start < self.t + BIN

    @property
    def pause(self):
        return self.c.rec, self.c.line


@dataclass
class Block:
    left: int
    right: int
    starts: list
    steps: list


def checked(root, folder, stem, manifests):
    files = {}
    for name in manifests:
        for line in (Path(__file__).parent / name).read_text(encoding="utf8").splitlines():
            digest, path = line.split()
            if path.startswith(folder + "/") and stem in Path(path).name:
                files[path] = digest
    (path, expected), = files.items()
    with (root / path).open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"Unexpected input {path}")
    return root / path


def motion(root, tag):
    path = checked(root, "S06", "_" + tag + "prh", ("inputs.sha256", "recipient/inputs.sha256"))
    data = io.loadmat(path, variable_names=["p", "pitch", "fs"], squeeze_me=True)
    if data["fs"] not in (10, 12.5):
        raise ValueError(tag)
    period = round(S / data["fs"])
    p, pitch = data["p"], data["pitch"]

    def state(t):
        i, j = (t-S)//period, (t-6*S)//period
        if j < 4 or i >= min(len(p), len(pitch)):
            return None
        samples = [p[i-4:i+1], p[j-4:j+1], pitch[i-4:i+1]]
        if not np.isfinite(samples).all():
            return None
        now, before, angle = np.median(samples, axis=1)
        return math.log1p(max(0, now)), (now-before)/5, angle

    return state


def contrast(cue, ref, raw):
    if ref is None:
        return False
    grid = 125 if cue.tag in ("115b", "133b", "134a") else 120
    first = [Fraction(raw[cue.line-2][col] or "0") for col in ("IPI1", "IPI2")]
    if any(x <= 0 or x == 65535 for x in first):
        return False
    x, y = [Fraction(round(grid*v), grid) - ref for v in first]
    return abs(x-y) <= TENTH and (min(x, y) > TENTH or max(x, y) < -TENTH)


def flag(starts, t):
    return slice(bisect_left(starts, t-4*BIN), bisect_right(starts, t-BIN))


def forecast(a, b, t, others, starts, wearers, sensor, medians, raw):
    """Step before observing the target. No next wearer start in these inputs."""
    pace, age = b.start-a.start, t-b.start
    elapsed = (age, t-b.end, pace, pace-age)
    memory = [math.log1p(d/S) for d in elapsed]
    counts = [bisect_left(v, t-S)-bisect_left(v, t-11*S) for v in (starts, wearers)]
    last = (t-S-starts[bisect_left(starts, t-S)-1])/S if counts[0] else 10
    memory += [age/pace, math.log1p((b.end-b.start)/S), *counts,
               math.log1p(last), bool(starts[flag(starts, t-pace)])]
    state = sensor(t)
    if state is None:
        return None
    cues = others[flag(starts, t)]
    heard = [r for r in cues if r.start+15*MS <= r.clicks[1] <= t-15*MS]
    separated = any(contrast(r, medians.get(b.line), raw) for r in heard)
    return tuple(memory) + state, cues, bool(heard), separated


def windows(rows, unsafe, sensor, medians, raw):
    """All candidate pauses in a single tag, or a single May sheet."""
    danger = [r for r in rows if r.line in unsafe]
    parts, by_rec, why, out = [], defaultdict(list), Counter(), []
    for r in rows:
        by_rec[r.rec].append(r)
    for rec in by_rec.values():
        for i, r in enumerate(sorted(rec, key=lambda x: (x.start, x.line))):
            if not i or r.start - parts[-1][-1].start > 30*S:
                parts.append([])
            parts[-1].append(r)
    for part in parts:
        others = [r for r in part if r.focal == "0.0" and r.line not in unsafe]
        wearer = [r for r in part if r.focal == "1.0"]
        starts = [r.start for r in others]
        safe = [r.start for r in wearer if r.line not in unsafe]
        block = Block(part[0].start, max(r.end for r in part), starts, [])
        why["no two priors"] += min(2, len(wearer))
        for a, b, c in zip(wearer, wearer[1:], wearer[2:]):
            pace = b.start-a.start
            if max(pace, c.start-b.start) > 30*S:
                why["long"] += 1
            elif a.end >= b.start or b.end >= c.start:
                why["overlap"] += 1
            elif not c.complete or any(r.start <= c.clicks[1] and a.start <= r.end for r in danger):
                why["unsafe"] += 1
            elif c.end >= (RELEASE.get(c.tag, math.inf)-30)*S:
                why["release"] += 1
            else:
                first = (b.end-b.start+S+BIN-1)//BIN
                last = min(pace-2*BIN, c.start-b.start)//BIN
                times = [b.start+k*BIN for k in range(first, last+1)]
                inputs = [forecast(a, b, t, others, starts, safe, sensor, medians, raw)
                          for t in times]
                if not times:
                    why["no step"] += 1
                elif None in inputs:
                    why["motion"] += 1
                else:
                    why["scored"] += 1
                    block.steps.extend(Step(a, b, c, t, *v) for t, v in zip(times, inputs))
        if block.steps:
            out.append(block)
    print("cohort", rows[0].tag if raw else rows[0].rec, "calls clicks unsafe REC blocks scored",
          len(rows), sum(c.count for c in rows), len(danger), len(by_rec), len(parts), len(out),
          "wearer starts", dict(why))
    return out


def train(steps, size):
    x = np.array([s.history[:size] for s in steps])
    y = np.array([s.event for s in steps], float)
    flag = np.array([bool(s.cues) for s in steps])
    if not 0 < y.sum() < len(y):
        return None
    mean, sd = x.mean(axis=0), x.std(axis=0)
    sd[np.ptp(x, axis=0) == 0] = 1
    design = np.column_stack([np.ones(len(x)), (x-mean)/sd])
    beta = np.zeros(size+1)
    beta[0] = special.logit(y.mean())
    penalty = np.diag([0] + [5]*size)

    def loss(v):
        z = design @ v
        return (np.logaddexp(0, z) - y*z).sum() + 2.5*(v[1:] @ v[1:])

    for _ in range(80):
        p = special.expit(design @ beta)
        grad = design.T @ (p-y) + penalty @ beta
        hess = (design.T * (p*(1-p))) @ design + penalty
        change = np.linalg.solve(hess, grad)
        if np.max(np.abs(change)) < 1e-10:
            break
        old = loss(beta)
        while loss(beta-change) > old + 1e-10:
            change *= .5
        beta -= change
    else:
        raise ArithmeticError("History fit did not converge")
    z, y = design[flag] @ beta, y[flag]
    lo, hi = 0., len(y)/5
    for _ in range(70):
        mid = (lo+hi)/2
        if (y-special.expit(z+mid)).sum() > 5*mid:
            lo = mid
        else:
            hi = mid
    return mean, sd, beta, lo


def rotate(block, rng):
    """Look back from the inverse-rotated upper endpoint on a circular clock."""
    width = block.right-block.left
    shift = rng.integers(0, width, 999)
    ends = np.array([s.t-BIN for s in block.steps])[:, None]
    if ends.min()-3*BIN < block.left or ends.max() >= block.right:
        raise ValueError("Cue window crosses a block boundary")
    query = (ends-block.left-shift) % width + block.left
    starts = np.asarray(block.starts, dtype=np.int64)
    doubled = np.r_[starts-width, starts]
    return np.searchsorted(doubled, query, "right") > np.searchsorted(doubled, query-3*BIN)


def flatten(blocks):
    return [s for b in blocks for s in b.steps]


def predict(blocks, model, rng, cases):
    mean, sd, beta, boost = model
    steps = flatten(blocks)
    n = len({s.pause for s in steps})
    x = np.array([s.history[:len(mean)] for s in steps])
    z = beta[0] + ((x-mean)/sd) @ beta[1:]
    y = np.array([s.event for s in steps], float)
    p = special.expit(z)
    base = np.logaddexp(0, z)-y*z
    marginal = base - (np.logaddexp(0, z+boost)-y*(z+boost))
    flags = np.array([bool(s.cues) for s in steps])
    result = {"pauses": n, "steps": len(y), "hits": int(y.sum()), "logit": boost,
              "base": base.sum()/n, "with": (base-marginal*flags).sum()/n}
    for name, mask in (("cue", flags), ("two", [s.second for s in steps]),
                       ("ipi", [s.distinct for s in steps])):
        result[name] = len({s.pause for s, active in zip(steps, mask) if active})
        result[name+"_steps"] = sum(map(int, mask))
        result[name+"_hits"] = int(y[mask].sum())
        result[name+"_exp"] = p[mask].sum()
        result[name+"_gain"] = marginal[mask].sum()/n
    if cases:
        print("# step rec a b c t_ns y cues two ipi p_history p_updated gain")
        for i, s in enumerate(steps):
            print("step", s.c.rec, s.a.line, s.b.line, s.c.line, s.t, int(y[i]),
                  ",".join(str(r.line) for r in s.cues) or "-", int(s.second),
                  int(s.distinct), f"{p[i]:.12g}", f"{special.expit(z[i]+boost*flags[i]):.12g}",
                  f"{marginal[i]*flags[i]:.12g}")
    if rng is not None:
        shifts = np.zeros(999)
        start = 0
        for b in blocks:
            end = start+len(b.steps)
            shifts += marginal[start:end] @ rotate(b, rng)
            start = end
        result["shifts"] = shifts/n
    return result


def fit_panel(dev, test, size, cases=False, controls=False):
    rng = np.random.default_rng(SEED) if controls else None
    scores = {}
    for day, blocks in test.items():
        if not blocks:
            print("Empty", day)
            continue
        training = [s for tag, parts in dev.items() if day != tag for s in flatten(parts)]
        model = train(training, size)
        if model is None:
            print("No fit", day)
            continue
        s = scores[day] = predict(blocks, model, rng, cases)
        print(day, " ".join(f"{k}={v:.8g}" for k, v in s.items() if k != "shifts"))
    if not scores:
        print("No scored days")
        return
    gains = np.array([s["cue_gain"] for s in scores.values()])
    n = len(gains)
    print("Equal dates", n, "base with", *(np.mean([s[k] for s in scores.values()])
                                         for k in ("base", "with")), "gain", gains.mean())
    if n > 1:
        half = stats.sem(gains)*stats.t.ppf(.975, n-1)
        print("t95", gains.mean()-half, gains.mean()+half, "delete one",
              " ".join(f"{d}={(sum(gains)-v)/(n-1):.7f}" for d, v in zip(scores, gains)))
    print("Totals pauses steps hits", *(sum(s[k] for s in scores.values())
                                        for k in ("pauses", "steps", "hits")))
    for field in ("cue", "two", "ipi"):
        print(field, "dates pauses steps observed expected gain",
              sum(s[field] > 0 for s in scores.values()),
              *(sum(s[field+k] for s in scores.values()) for k in ("", "_steps", "_hits", "_exp")),
              np.mean([s[field+"_gain"] for s in scores.values()]))
    if controls:
        shifts = np.mean([s["shifts"] for s in scores.values()], axis=0)
        print("Shifts >= observed / 999", int((shifts >= gains.mean()-1e-12).sum()),
              "median and 95th", *np.quantile(shifts, [.5, .95]))


def audit(day, parts, rows, medians, linked, cases):
    """Post-outcome checks. Nothing here enters the forecast."""
    counts = Counter()
    marks = sorted(t for r in rows if r.focal == "0.0" for t in r.clicks)
    intrusions = {(s.c.line, r.line) for s in flatten(parts) if s.cues for r in rows
                  if r.focal == "1.0" and r.rec != s.c.rec and s.a.start <= r.start <= s.c.start}
    print("Other REC wearer in cued pauses", day, sorted(intrusions))
    for s in flatten(parts):
        if not (s.event and s.cues):
            continue
        a, b, c = s.a, s.b, s.c
        counts["hits"] += 1
        close = min(abs(t-c.start) for t in marks) <= 15*MS
        moved = (c.clicks[1] <= 2*b.start-a.start-BIN and
                 any(BIN <= c.clicks[1]-x.start <= S for x in s.cues))
        counts["close"] += close
        counts["survives"] += close and moved
        u, v = medians.get(b.line), medians.get(c.line)
        valid = stable = distinct = paired = False
        both = []
        for r in s.cues:
            w = medians.get(r.line)
            if None not in (u, v, w):
                valid = True
                if abs(u-v) <= TENTH/2:
                    stable = True
                    distinct |= min(abs(u-w), abs(v-w)) > TENTH
            if all(x.line in linked for x in (a, b, c, r)):
                q = [linked[x.line] for x in (a, b, c, r)]
                if len({(x.tag, x.rec) for x in q}) == 1:
                    paired = True
                    if BIN <= q[2].start-q[3].start <= S:
                        both.append([x.line for x in q])
        counts["measured"] += valid
        counts["stable"] += stable
        counts["distinct"] += distinct
        counts["linked"] += paired
        counts["both"] += bool(both)
        if cases:
            print("audit", day, c.rec, a.line, b.line, c.line, "lead ms",
                  [(x.line, (c.start-x.start)/MS) for x in s.cues],
                  "close moved measured stable distinct links", close, close and moved,
                  valid, stable, distinct, both)
    print("source", day, dict(counts))
    return counts


def acoustic_pairs(blocks):
    pairs = defaultdict(lambda: defaultdict(list))
    for s in flatten(blocks):
        for cue in s.cues:
            pairs[s.c.rec][cue, s.c].append(s)
    return pairs


def competing(r, rows):
    return any(abs(t-u) <= 15*MS for t in r.clicks[:2] for q in rows
               if q.focal != r.focal for u in q.clicks)


def tails(calls, rows, sample, similarity):
    """Do a and b both resemble the incoming call more than the return?"""
    groups = []
    for r in calls:
        clean = []
        for t in r.clicks[2:]:
            if any(abs(t-u) <= 15*MS for other in rows if other != r for u in other.clicks):
                continue
            x = sample(r, t)
            if x is not None:
                clean.append(x)
        groups.append(clean)
    n = list(map(len, groups))
    label, scores = "short", []
    if min(n) >= 2:
        scores = [np.median([similarity(x, y) for x in ref for y in candidate])
                  for ref in groups[:2] for candidate in groups[2:]]
        delta = np.array(scores[1::2])-scores[::2]
        label = "c" if min(delta) > 0 else "A" if max(delta) < 0 else "split"
    print("tail", calls[0].rec, [r.line for r in calls], n, label,
          "aA ac bA bc", np.round(scores, 4).tolist())
    return label


def margins(blocks, cases):
    observed = Counter()
    for s in flatten(blocks):
        if s.event:
            for cue in s.cues:
                gap = s.c.start-cue.clicks[1]
                observed["c first" if gap < 0 else "tie" if gap == 0 else "A2 first"] += 1
                observed["within 15"] += abs(gap) <= 15*MS
                if cases:
                    print("c1-A2 ms", s.c.rec, cue.line, s.c.line, gap/MS)
    return observed


def stereo(root, raw, blocks, rows):
    """Post hoc lag comparison. The waveform of c is an audit only."""
    from join_audio import FS, clip_order, get_clip, lag, scan, similarity, snippet
    from scipy import signal

    mapping = clip_order(raw)
    manifest = Path(__file__).parent / "lead-runs/clips.sha256"
    digests = {int(Path(name).stem): digest for digest, name in
               (line.split() for line in manifest.read_text(encoding="utf8").splitlines())}
    filt = signal.butter(4, (2000, 45000), "bandpass", fs=FS, output="sos")
    clips, delays, counts = {}, {}, Counter()

    def pulse(r, t):
        k = round(FS*(.5+(t-r.start)/S))
        z = clips[r][k-1800:k+1800]
        wave = signal.sosfiltfilt(filt, z, axis=0)
        # snippet uses the 500 ms crop origin. Center the local 30 ms window.
        short, shift = snippet(wave, 1800/FS - .5)
        span = z[1740+shift:1860+shift]
        power = np.sum(wave**2, axis=1)
        if span.min() <= -32768 or span.max() >= 32767:
            return None, "clip"
        if power[1800+shift] < 16*np.median(power) or not power[1800+shift]:
            return None, "weak"
        return short, ""

    def measure(r):
        clips[r] = get_clip(root, mapping[r.line], raw[r.line-2], digests)
        values = []
        for t in r.clicks[:2]:
            short, flag = pulse(r, t)
            if flag:
                return flag
            values.append(lag(short))
        if competing(r, rows):
            return "near"
        return np.array(values)

    def overlap(q, c):
        x, y = clips[q], clips[c]
        start = round((c.start-q.start)*FS/S)
        if min(len(x)-start, len(y)) < FS//20:
            return "short"
        for shift in range(start-120, start+121):
            n = min(len(x)-shift, len(y))
            if np.array_equal(x[shift:shift+n], y[:n]):
                return "exact"
        return "conflict"

    def different(v, center):
        return np.ptp(v) <= 2 and (min(v) > center+4 or max(v) < center-4)

    for group in acoustic_pairs(blocks).values():
        for (q, c), steps in group.items():
            s = steps[-1]
            calls = (s.a, s.b, q, c)
            if any(r.line not in mapping for r in calls):
                continue
            for r in calls:
                if r not in delays:
                    delays[r] = measure(r)
            a, b, x, y = [delays[r] for r in calls]
            copies = overlap(q, c)
            ready = q.start+15*MS <= q.clicks[1] <= s.t-15*MS
            earlier = separate = same = swap = False
            if not any(isinstance(v, str) for v in (a, b)):
                prior = np.r_[a, b]
                center = np.median(prior)
                earlier = max(abs(prior-center)) <= 2
                if earlier and not isinstance(x, str):
                    separate = different(x, center)
                    if not isinstance(y, str):
                        same = max(abs(y-center)) <= 2
                        swap = different(y, center) and max(abs(x-center)) <= 2
            ok = copies != "conflict"
            for k, use in (("pairs", True), (copies, True), ("ready", ready),
                           ("stable", earlier), ("prior", ready and separate),
                           ("both", ready and separate and same and ok), ("swap", ready and swap and ok)):
                counts[int(s.event), k] += int(use)
            print("stereo", [r.line for r in calls], [mapping[r.line] for r in calls], copies,
                  "hit ready", int(s.event), ready, "a b A c us",
                  [v if isinstance(v, str) else np.round(v, 3).tolist() for v in (a, b, x, y)],
                  "stable separate same swap", earlier, separate, same, swap)
            label = tails(calls, rows, lambda r, t: pulse(r, t)[0], similarity)
            counts[int(s.event), "tail "+label] += 1
            if c.line in (28, 218):
                for r in rows:
                    if s.a.start < r.start < s.b.start and r not in clips:
                        clips[r] = get_clip(root, mapping[r.line], raw[r.line-2], digests)
                scan(steps, q, clips, rows, filt)
    print("stereo (hit, status)", dict(counts))


def sound(root, blocks, books, pulses):
    """T-108 waveform test, additionally rejecting full-scale snippets."""
    import soundfile as sf
    from scipy import ndimage, signal

    sos = signal.butter(4, [3000, 20000], fs=60000, btype="bandpass", output="sos")

    def pulse(f, t):
        k = round(t*60000/S)
        if k < 1800 or k+1800 > len(f):
            return None, "edge", math.nan
        f.seek(k-1800)
        raw = f.read(3600)
        wave = signal.sosfiltfilt(sos, raw)
        power = ndimage.uniform_filter1d(wave**2, 15)
        peak = 1680+np.argmax(power[1680:1921])
        if power[peak] <= 0 or power[peak] < 16*np.median(power):
            return None, "weak", math.nan
        span = slice(peak-42, peak+42)
        if raw[span].min() <= -1 or raw[span].max() >= 1-2**-15:
            return None, "clip", math.nan
        return wave[span], "", k+peak-1800

    def match(a, b):
        windows = np.lib.stride_tricks.sliding_window_view(b, 60)
        center = a[12:-12]
        scale = np.linalg.norm(center)*np.linalg.norm(windows, axis=1)
        return np.max(np.abs(windows @ center)/np.maximum(scale, 1e-18))

    def compare(first, last):
        waves, flags, peaks = zip(*first, *last)
        status = ",".join(sorted(set(flags)-{""}))
        if status:
            return math.nan, math.nan, status, peaks
        a, b, d, e = waves
        within = min(match(a, b), match(d, e))
        across = max(match(x, z) for x in (a, b) for z in (d, e))
        status = "pass" if within >= .65 and across < .55 else "uncertain"
        return within, across, status, peaks

    counts, prior = Counter(), Counter()
    for rec, group in acoustic_pairs(blocks).items():
        path = checked(root, "S04", rec+".flac", ("may-audio.sha256",))
        with sf.SoundFile(path) as f:
            if (f.samplerate, f.channels, f.subtype) != (60000, 1, "PCM_16"):
                raise ValueError(rec)
            for (cue, c), steps in group.items():
                s = steps[-1]
                hit = s.event
                b, x, y = [[pulse(f, t) for t in r.clicks[:2]] for r in (s.b, cue, c)]
                within, across, verdict, peaks = compare(x, y)
                counts[int(hit), verdict] += 1
                print("audio", rec, cue.line, c.line, int(hit),
                      f"{within:.4f}", f"{across:.4f}", verdict)
                u, v, status, _ = compare(b, x)
                ready = sum(z.t >= cue.clicks[1]+30*MS for z in steps)
                near = [r.line for r in (s.b, cue, c) if competing(r, books[rec])]
                print("prior", rec, s.b.line, cue.line, c.line, int(hit),
                      f"{u:.4f}", f"{v:.4f}", status, "ready steps", ready, "near", near)
                if verdict == "pass":
                    print("timing ms A1 to c1, A2 to forecast and c1", (c.start-cue.start)/MS,
                          (s.t-cue.clicks[1])/MS, (c.start-cue.clicks[1])/MS,
                          "peak lags c1-A1 c1-A2", (peaks[2]-peaks[0])/60, (peaks[2]-peaks[1])/60)
                prior[int(hit), status] += 1
                prior[int(hit), "ready"] += bool(ready)
                prior[int(hit), "prior"] += bool(ready and status == "pass")
                prior[int(hit), "both"] += bool(ready and status == verdict == "pass")
                label = tails((s.a, s.b, cue, c), books[rec], lambda r, t: pulse(f, t)[0], match)
                prior[int(hit), "tail "+label] += 1
                u, x, y = [pulses.get((rec, r.line)) for r in (s.b, cue, c)]
                if None in (u, x, y):
                    label = "missing"
                elif min(abs(x-y), abs(u-x))*10 > 1 and abs(u-y)*20 <= 1:
                    label = "c"
                elif min(abs(x-y), abs(u-y))*10 > 1 and abs(u-x)*20 <= 1:
                    label = "A"
                else:
                    label = "unclear"
                prior[int(hit), "spacing "+label] += 1
                print("May IPI b A c", rec, s.b.line, cue.line, c.line, u, x, y, label)
    print("waveform (hit, status)", dict(counts))
    print("prior waveform (hit, status)", dict(prior))


def main(args):
    raw = read(args.root)
    matches = []
    calls, unsafe = inventory(raw, matches)
    linked = counterparts(matches)
    unsafe = unsafe - linked.keys()
    dev, test, checks = {}, {}, Counter()
    for tag in DEV + (LATER if args.later else []):
        rows = [r for r in calls if r.tag == tag]
        medians = pulse_medians(raw, rows, unsafe)
        parts = windows(rows, unsafe, motion(args.root, tag), medians, raw)
        (dev if tag in DEV else test)[tag] = parts
        if not args.may and (tag in LATER) == args.later:
            checks.update(audit(tag, parts, rows, medians, linked, args.cases))
        if tag == "061b" and args.stereo:
            stereo(args.root, raw, parts, rows)
    if args.may:
        from join_may import sheets

        books, blocked, pulses = sheets(args.root)
        for rec, rows in books.items():
            test.setdefault(rec[2:5], []).extend(
                windows(rows, blocked[rec], lambda t: (), {}, None))
        print("May, no motion")
        fit_panel(dev, test, 10, args.cases, True)
        for day, blocks in test.items():
            print(day)
            print("Order", margins(blocks, args.cases))
            sound(args.root, blocks, books, pulses)
        return

    if not args.later:
        test = dev
    print("Source totals", dict(checks))
    print("Order", sum((margins(parts, args.cases) for parts in test.values()), Counter()))
    print("History and motion")
    fit_panel(dev, test, 13, args.cases, True)
    print("Without motion")
    fit_panel(dev, test, 10)
    busy = max(dev, key=lambda d: len({s.pause for s in flatten(dev[d])}))
    print("Refit without", busy)
    fit_panel({d: p for d, p in dev.items() if d != busy},
              {d: p for d, p in test.items() if d != busy}, 13)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--cases", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--later", action="store_true")
    group.add_argument("--may", action="store_true")
    group.add_argument("--stereo", action="store_true")
    main(parser.parse_args())
