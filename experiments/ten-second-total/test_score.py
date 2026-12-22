"""Synthetic boundary and history checks. Run from any directory."""

import hashlib
import runpy
import sys
from decimal import Decimal
from pathlib import Path

code = runpy.run_path(str(Path(__file__).with_name('score.py')))
Mark = code['records']['Mark']
Piece, match, compare, S = (code[k] for k in ['Piece', 'match', 'compare', 'S'])


def marks(times):
    return [Mark('mock', 'tag', 'rec', i, role, t*S, t*S+300_000, (), False)
            for i, (t, role) in enumerate(times)]


def test_windows():
    marks_us, gaps = code['records']['click_times'](Decimal('3.0'), [Decimal('0.0000003')])
    assert marks_us == [3*S, 3*S] and gaps == (0,)
    # The same positive interval can span a tick when the first mark is offset.
    assert code['records']['click_times'](Decimal('3.0000004'), [Decimal('0.0000003')])[1] == (1,)
    x = [-10*S, -S, -1, 0, 200_000, S, S+1, 10*S, 10*S+1, 11*S, 11*S+1]
    assert code['measures'](x) == (3, 1, 2, 2, 2, 3)
    ref = [2*S, 5*S, 8*S]
    shifted = compare([S, 4*S, 7*S], ref)
    assert shifted['early'] == 1 and shifted['later'] == -1 and shifted['net'] == 0
    inserted = compare([S]+ref, ref)
    assert inserted['net'] == inserted['bound'] == 1
    crossing = compare([S, 4*S, 7*S, 10*S], ref+[11*S])
    assert crossing['net'] == 1 and crossing['bound'] == 0
    assert compare([S], [11*S])['mimic'] == 0


def test_matching():
    raw = marks([(-10, 0), (-2, 1), (0, 0), (1, 1), (11, 0),
                 (20, 0), (28, 1), (32, 1), (41, 0)])
    p = Piece(raw)
    h = p.history(0, True)
    endings = [(p, m) for m in raw if m.role == 1]
    choice = match(h, endings)
    assert choice[-1].anchor == 30*S
    assert p.history(0, False) == 'occupied'
    assert p.history(30*S+1, False) == 'edge'
    assert p.history(-S, True) == 'edge'
    # Hold both masks and anchor histories fixed. Change subsequent B flags.
    q = Piece([m for m in raw if m.t not in (S, 32*S)])
    assert q.history(0, True) == h
    assert match(h, [(q, m) for m in q.marks if m.role == 1])[-1] == choice[-1]
    assert p.offsets(0) != q.offsets(0) and p.offsets(30*S) != q.offsets(30*S)
    raw[3].bad = True
    assert p.history(0, True) == h and p.censored(0) and not p.censored(30*S)
    assert match(h, endings)[-1].anchor == 30*S


def check_recount(path):
    # Independent calculation from the plan. Only a digest leaves the workspace.
    records = []
    for line in path.read_text('utf-8').splitlines():
        if line.startswith('PAIR 2'):
            fields = line.split()
            row = fields[1:9] + fields[11:24] + fields[25:26]
            records.append(' '.join(row)+'\n')
    digest = hashlib.sha256(''.join(sorted(records)).encode()).hexdigest()
    if digest != 'a073b824d1228432ee15ec66b82b04798a6aa392720102dd81d6ec480bf3c029':
        raise ValueError(f'Recount mismatch, {len(records)} pairs, {digest}')
    print('Independent count digest matched', len(records), 'pairs')


if __name__ == '__main__':
    test_windows()
    test_matching()
    print('Timing, insertion, boundaries, matching and censoring passed')
    if len(sys.argv) == 2:
        check_recount(Path(sys.argv[1]))
