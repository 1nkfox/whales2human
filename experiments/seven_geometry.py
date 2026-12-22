"""Timing ambiguity of four peak trains. No waveform scores or source labels."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import sqrt
from pathlib import Path
import runpy

import numpy as np


FS = 60000
PIN = 'b1978dd1fb93065d4194762ba378e301a8435ae24cb01dc3843f85692199a378'


def locations(data, decoder):
    src = Path(__file__).with_name('seven_repetition.py')
    assert not src.is_symlink() and src.is_file() and src.stat().st_size < 100000
    assert sha256(src.read_bytes()).hexdigest() == PIN
    lib = runpy.run_path(str(src))
    assert lib['FS'] == FS and lib['LABELS'] == ('AD', 'BD', 'AL', 'BL')
    _, peaks = lib['access'](data, decoder)
    assert peaks.shape == (4, 7) and np.min(np.diff(peaks)) > 0
    # Read the original two rows for the worksheet comparison.
    reader = src.with_name('burst_input.py')
    lib['verify'](reader, lib['READER'])
    tables = runpy.run_path(str(reader))
    rows = lib['verify'](src.with_name('sensor-shape.sha256'), lib['PIN'])
    pins = {f: key for key, f in map(str.split, rows.decode().splitlines())}
    name = lib['A'] + '.xls'
    grid = tables['cells'](tables['workbook'](lib['verify'](data / name, pins[name])))
    marks = np.array([[round(r[j] * FS) for j in sorted(r) if j >= 4]
                      for r in (grid[6], grid[7])])
    assert marks.shape == (2, 7) and abs(marks - peaks[[0, 2]]).max() <= 120
    return peaks, marks


def stationary(peaks):
    ad, bd, al, bl = peaks
    # Rank 1 AL-BD, rank 7 BD-BL and rank 4 BL-AL must add to zero.
    triangle = [al[0] - bd[0], bd[6] - bl[6], bl[3] - al[3]]
    assert sum(triangle) == 182
    print('Cycle residual in samples', int(sum(triangle)))
    # Witness in thirds of samples. Check errors in sixths, exactly.
    offsets = np.array([0, 3 * 71343, 9403, 3 * 71343 + 9428])
    adjusted = 3 * peaks - offsets[:, None]
    midpoint = adjusted.min(axis=0) + adjusted.max(axis=0)
    errors = abs(midpoint - 2 * adjusted)
    assert errors.max() == sum(triangle) and np.min(np.diff(midpoint)) > 0
    print('Minimum static radius in samples', Fraction(int(errors.max()), 6))
    return offsets


def drift(peaks):
    """Minimum radius in local ticks and all clock ratios attaining it."""
    ad, bd, al, bl = ([int(z) for z in row] for row in peaks)
    radius = Fraction((bl[0] - bd[0]) - (bl[6] - bd[6]), 4)
    assert radius == 30
    # Rank 1 to 7, AD span vs BL span. Then the original three-view cycle.
    low = Fraction(ad[6] - ad[0] - 60, bl[6] - bl[0] + 60)
    high = Fraction(al[3] - al[0] + 60, bd[6] - bd[0] + bl[3] - bl[6] - 120)
    assert (low, high) == (Fraction(81416, 81425), Fraction(54927, 54929))
    # In each file set the observed first D mark to zero. A B tick is
    # ratio A ticks. All offset and error bounds are affine in ratio.
    for ratio in (low, high):
        origin = 30 * (ratio - 1)
        offsets = (0, origin, 3129, origin + 3142 * ratio)
        scales = (1, ratio, 1, ratio)
        prev = None
        for x, y, z, t in zip(ad, bd, al, bl, strict=True):
            ticks = (x - ad[0], y - bd[0], z - ad[0], t - bd[0])
            centers = [v * s - o for v, s, o in zip(ticks, scales, offsets)]
            left = max(v - radius * s for v, s in zip(centers, scales))
            right = min(v + radius * s for v, s in zip(centers, scales))
            assert left <= right and (prev is None or prev < left)
            prev = right
    print('Minimum radius allowing rate differences, local samples', radius)
    print('Attainable B-to-A tick ratios at this radius', low, high)
    example = Fraction(19999, 20000)
    assert low < example < high
    # A runs at 59,997 Hz, B at 60,000 Hz. Delays in physical seconds.
    return np.array([3129 / 59997, 3142 / FS])


def geometry(delays):
    # Synthetic coordinates only. Depth is positive down.
    speed, distance, depth = 1500., 10., 44.
    direct = np.array([0., 0., depth])
    image = direct * [1., 1., -1.]
    excess = speed * delays
    lengths = distance + excess
    z = (lengths**2 - distance**2) / (4 * depth)
    horizontal = np.sqrt(distance**2 - (z - depth)**2)
    a, b = np.column_stack((sqrt(.75) * horizontal, [-.5, .5] * horizontal, z))
    norm = np.linalg.norm
    baseline = norm(b - a)
    print('Excesses, receiver depths, baseline in m', excess, z, baseline)
    for r, h in zip((a, b), lengths):
        assert abs(norm(direct - r) - distance) < 1e-10
        assert abs(norm(image - r) - h) < 1e-10
    for delay in (3140 / FS, 0.):
        # Two spheres intersect in a circle. Use the point opposite the first source.
        ra, rb = lengths - speed * delay
        assert abs(ra - rb) < baseline < ra + rb
        axis = (b - a) / baseline
        step = (ra**2 - rb**2 + baseline**2) / (2 * baseline)
        center = a + step * axis
        away = center - direct - ((center - direct) @ axis) * axis
        other = center + away * sqrt(ra**2 - step**2) / norm(away)
        assert other[2] > 0 and norm(other - direct) > 0
        for r, h in zip((a, b), lengths):
            assert abs(norm(other - r) + speed * delay - h) < 1e-10
        print('Stagger ms, alternative source separation m', delay * 1000, norm(other - direct))


def motion_terms(reference, target, local_early, error_ms, speed, vmax, ppm):
    """Geometric bounds from an ordered triple of common emissions.

    reference and target may use different recorders. local_early must use
    the target recorder. That channel supplies the measured local delay,
    never a difference of timestamps across two unaligned files.
    """
    assert 0 < vmax < speed and 0 <= ppm < 1e6 and error_ms >= 0
    e = error_ms / 1000
    slow, fast = 1 - ppm / 1e6, 1 + ppm / 1e6
    r = (speed + vmax) / (speed - vmax)
    for i, j, k in combinations(range(len(reference)), 3):
        dx = (reference[k] - reference[i]) / FS
        dy = (target[k] - target[i]) / FS
        assert dx > 2 * e and dy > 2 * e
        t = (reference[j] - reference[i]) / (FS * dx)
        left, right = t - 2 * e / dx, t + 2 * e / dx
        assert 0 < left <= right < 1
        g = ((target[i] - target[j]) / FS + left * dy - 2 * e) / fast
        if g <= 0:
            continue
        delay = (min((target[q] - local_early[q]) / FS for q in (i, k)) - 2 * e) / fast
        assert delay > 0
        mid = min(max(.5, left), right)
        w = mid * (1 - mid)
        x, y = (dx + 2 * e) / slow, (dy + 2 * e) / slow
        span = r * x
        q = w * (vmax * (span + y))**2
        scale = .5 * w * (r * (span**2 + x**2) + span**2 + y**2)
        yield (i + 1, j + 1, k + 1), (speed - vmax) * g, q, scale, delay


def curvature(reference, target, error_ms, speed=1450., vmax=15., ppm=100, local_early=None):
    """Lower bound on the largest acceleration under common D and L emissions."""
    local = reference if local_early is None else local_early
    best = (0., ())
    for triple, required, q, scale, delay in motion_terms(
            reference, target, local, error_ms, speed, vmax, ppm):
        h = speed * delay
        bending = q / (h + sqrt(max(0., h*h - q)))
        best = max(best, ((required - bending) / scale, triple))
    return best


def stagger(other_late, late, early, error_ms, accel, speed=1450., vmax=15., ppm=100):
    """Positive lower bound, if any, on the largest same-rank L minus D lag."""
    assert accel >= 0
    best = None
    for triple, required, q, scale, delay in motion_terms(
            other_late, late, early, error_ms, speed, vmax, ppm):
        need = required - accel * scale
        if need <= 0:
            continue
        # The mean outer path m obeys m^2 - (m - need)^2 <= q.
        limit = (q + need**2) / (2 * need)
        lag = delay - limit / speed
        if lag > 0 and (best is None or lag > best[0]):
            best = (lag, triple, limit)
    return best


def two_receivers(ad, bd, al, bl):
    # The speed cap and clock tolerance apply to both recorders.
    for ref, target, own, name in ((al, bl, bd, 'AL to BL'), (bl, al, ad, 'BL to AL')):
        for c, v, ppm in ((1450, 15, 100), (1400, 15, 1000), (1450, 5, 100)):
            print(name, 'sound speed floor, endpoint speed cap, rate ppm', c, v, ppm)
            for ms in (0, 1/60, .05, .1, .15, .25, .3, .5):
                bound, indices = curvature(ref, target, ms, c, v, ppm, own)
                print('error ms, acceleration floor m/s^2, ranks', round(ms, 6),
                      round(bound, 5), indices if bound > 0 else None)
                for a in (5, 10, 15):
                    result = stagger(ref, target, own, ms, a, c, v, ppm)
                    print('acceleration cap, positive lag ms, ranks, range ceiling m', a,
                          None if result is None else
                          (round(float(1000 * result[0]), 5), result[1], round(float(result[2]), 5)))
    # Different constant file origins leave both calculations unchanged.
    assert curvature(bl, al, .1, local_early=ad) == curvature(
        bl + FS, al - FS, .1, local_early=ad - FS)
    assert stagger(bl, al, ad, .1, 5) == stagger(bl + FS, al - FS, ad - FS, .1, 5)
    assert stagger(bl, al, ad, .3, 5) is None
    assert stagger(al, bl, bd, .3, 5) is None


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('--decoder', type=Path, required=True)
    opt = parser.parse_args()
    decoder = opt.decoder.resolve(strict=True)
    assert decoder.name == 'flac' and decoder.is_file()
    peaks, marks = locations(opt.data, decoder)
    offsets = stationary(peaks)
    print('Geometry at nominal rates')
    geometry((offsets[2:] - offsets[:2]) / (3 * FS))
    delays = drift(peaks)
    print('Geometry with A at 59,997 Hz and B at 60,000 Hz')
    geometry(delays)
    ad, bd, al, bl = peaks
    two_receivers(ad, bd, al, bl)
    assert curvature(ad, ad + 3140, 0)[0] == 0
    for label, x, y in (('A worksheet', *marks), ('A peaks', ad, al), ('B peaks', bd, bl)):
        for c, v, ppm in ((1450, 15, 100), (1400, 15, 1000), (1450, 5, 100)):
            print(label, 'sound speed floor, endpoint speed cap, rate ppm', c, v, ppm)
            for ms in (0, 1/60, .05, .1, .15, .25, .3, .5):
                bound, indices = curvature(x, y, ms, c, v, ppm)
                print('error ms, acceleration floor m/s^2, ranks', round(ms, 6),
                      round(bound, 5), indices if bound > 0 else None)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
