"""Robustness: corner depth N, starting value of the unit-interval t's, leaf closure; depth fixed at 8."""
import warnings, json, time; warnings.filterwarnings("ignore")
import numpy as np
from seam_solver import solve, TAU
BASE = 0.18893923120064166; out = []
for N in (20, 30, 40, 60):
    for t_start in (1.3, TAU, 2.5):
        for leaf in (1.5, "random"):
            t0 = time.time(); r = solve(N=N, depth=8, leaf=leaf, t_start=t_start)
            out.append(dict(N=N, t_start=t_start, leaf=str(leaf), beta=r["beta"], ratio=r["ratio"], iters=r["iters"], ok=r["nodes_ok"]))
            print(f"N {N:2d} start {t_start:.4f} leaf {str(leaf):>6}: beta {r['beta']:.12f} ({r['beta']-BASE:+.1e}) ratio {r['ratio']:.10f} it {r['iters']} ok {r['nodes_ok']} {time.time()-t0:.0f}s", flush=True)
json.dump(out, open("robust.json", "w"), indent=1)
