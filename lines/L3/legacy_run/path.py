import sys; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import fsolve, brentq
from recur import split_eqs
def step(r, t, side, guess=None):
    f = lambda z: [*split_eqs(r, t, z[0], z[2], z[3], +1), *split_eqs(r, t, z[1], z[2], z[3], -1)]
    if guess is None:
        g0 = brentq(lambda s: split_eqs(r, t, s, t, t, 1)[0], 1e-12, 1-1e-12); g1 = brentq(lambda s: split_eqs(r, t, s, t, t, -1)[0], 1e-12, 1-1e-12)
        guess = [g0, g1, t, t]
    z, info, ier, msg = fsolve(f, guess, full_output=True, xtol=1e-15)
    ok = ier == 1 and max(abs(np.array(f(z)))) < 1e-11 and 0 < z[0] < 1 and 0 < z[1] < 1 and z[2] > 1 and z[3] > 1
    rn = 1 + r if side == "L" else r/(1 + r); tn = z[2] if side == "L" else z[3]
    return ok, rn, tn, z
def run_path(t1, pattern, depth):
    r, t, hist = 1.0, t1, []
    for d in range(depth):
        side = pattern[d % len(pattern)]
        try: ok, r, t, z = step(r, t, side)
        except Exception: ok = False
        if not ok or t > 50: return d, hist, +1 if (ok and t > 50) else None
        hist.append((r, t, z[0], z[1]))
    return depth, hist, 0
def direction(t1, pattern, depth):
    d, hist, flag = run_path(t1, pattern, depth)
    if flag == 0: return 0, d, hist
    if flag == +1: return +1, d, hist
    # failure: decide by trend of last two t values
    if len(hist) >= 2: return (1 if hist[-1][1] > hist[-2][1] else -1), d, hist
    return (1 if (hist and hist[-1][1] > t1) else -1), d, hist
if __name__ == "__main__":
    for pattern in sys.argv[1].split(","):
        lo, hi = 1.60, 1.90
        dlo = direction(lo, pattern, 60)[0]; dhi = direction(hi, pattern, 60)[0]
        for it in range(70):
            mid = 0.5*(lo + hi); dm, d, hist = direction(mid, pattern, 60)
            if dm == dlo: lo = mid
            else: hi = mid
        dm, d, hist = direction(0.5*(lo+hi), pattern, 60)
        print(f"path {pattern:6s}: T(1) = {0.5*(lo+hi):.12f}  (ends {dlo},{dhi}; survives {d} levels)  first t's: " + " ".join(f"r={h[0]:.3f}:t={h[1]:.5f},sx={h[2]:.4f},sy={h[3]:.4f}" for h in hist[:4]), flush=True)
