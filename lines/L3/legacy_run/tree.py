import numpy as np, sys
sys_path_fix = __import__("sys").path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
from scipy.optimize import fsolve
from recur import split_eqs, th
def node_solve(r, t, guess):
    f = lambda z: [*split_eqs(r, t, z[0], z[2], z[3], +1), *split_eqs(r, t, z[1], z[2], z[3], -1)]
    z, info, ier, msg = fsolve(f, guess, full_output=True, xtol=1e-13)
    return z, ier == 1 and np.max(np.abs(f(z))) < 1e-10
def descend(t1, depth):
    level = [(1.0, t1)]; stats = []
    for d in range(depth):
        nxt = []; ts = []
        for r, t in level:
            g = [0.7, 0.3, t, t]
            from recur import split_eqs as se
            from scipy.optimize import brentq
            try:
                g[0] = brentq(lambda s: se(r, t, s, t, t, 1)[0], 1e-9, 1-1e-9); g[1] = brentq(lambda s: se(r, t, s, t, t, -1)[0], 1e-9, 1-1e-9)
            except Exception: pass
            z, ok = node_solve(r, t, g)
            if not ok or not (0 < z[0] < 1 and 0 < z[1] < 1 and z[2] > 1 and z[3] > 1):
                return stats, d, (r, t, z, ok)
            nxt += [(1+r, z[2]), (r/(1+r), z[3])]; ts += [z[2], z[3]]
        level = nxt; stats.append((min(ts), max(ts)))
    return stats, depth, None
if __name__ == "__main__":
    depth = int(sys.argv[1])
    for t1 in [float(x) for x in sys.argv[2].split(",")]:
        st, d, fail = descend(t1, depth)
        print(f"t(1)={t1:.6f}: survived {d} levels; t range per level: " + " ".join(f"[{a:.4f},{b:.4f}]" for a, b in st[-4:]) + (f"  FAIL at r={fail[0]:.3f} t={fail[1]:.4f}" if fail else ""), flush=True)
