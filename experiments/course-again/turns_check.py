"""After the maintainer's review: how much of the half-hour reading hangs on the repaired compasses, and on which pair? turns_check.py S06

Signed turns as in turns.py. acc: the accelerometer of 106b and 114b is blamed (the repair used on the page), mag: the magnetometer."""
import contextlib
import io
import sys

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):                        # turns.py prints its own tables on import
    import turns as u

for blame in ("acc", "mag"):
    R = u.c.load(sys.argv[1], u.c.TEN, blame)
    u.rng = np.random.default_rng(4)
    M = u.h.mates(R)
    for w in (600, 1200, 1800):
        T = u.turns(R, w, w)
        r, m, hi, p, n, _ = u.agree(T, M, w)
        each = [u.agree(T, [q], w) for q in M]
        print(f"{blame}, last {w // 60} and next {w // 60} min: {r:+.2f}, by chance {m:+.2f} (to {hi:+.2f}), p {p:.4f}, {n} moments; "
              + ", ".join(f"{q[0][5:]}/{q[1][-1]} {e[0]:+.2f} (p {e[3]:.4f})" for q, e in zip(M, each)))
    T = u.turns(R, 1800, 1800)
    for q in M:
        r, m, hi, p, n, _ = u.agree(T, [o for o in M if o != q], 1800)
        print(f"  {blame}, 30 min without {q[0][5:]}/{q[1][-1]}: {r:+.2f}, p {p:.4f}")
