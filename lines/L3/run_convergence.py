"""Convergence study: beta vs Farey depth, leaf closure, corner depth N and start value."""
import warnings, json, time, sys; warnings.filterwarnings("ignore")
import numpy as np
from seam_solver import solve, TAU
BASE = 0.18893923120064166
out = []
leaves = {"tau": TAU, "1.2": 1.2, "1.5": 1.5, "2.5": 2.5, "4.0": 4.0, "random[1.2,3]": "random", "0.8": 0.8, "10": 10.0}
depths = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [1, 2, 3, 4, 6, 8, 10]
for name, lf in leaves.items():
    for d in depths:
        t0 = time.time()
        try:
            r = solve(N=40, depth=d, leaf=lf)
            row = dict(leaf=name, depth=d, N=40, beta=r["beta"], ratio=r["ratio"], t_unit0=r["tn"][0], t_unit_spread=float(np.ptp(r["tn"])),
                       nodes_ok=r["nodes_ok"], iters=r["iters"], centre_res=r["centre_res"], wall_chk=r["wall_chk"])
        except Exception as ex:
            row = dict(leaf=name, depth=d, error=str(ex))
        out.append(row)
        if "beta" in row:
            print(f"leaf {name:>14} depth {d:2d}: beta {row['beta']:.12f} (beta - baseline {row['beta']-BASE:+.2e}) ratio {row['ratio']:.10f} "
                  f"t[-1,0] {row['t_unit0']:.10f} spread {row['t_unit_spread']:.1e} ok {row['nodes_ok']} it {row['iters']} {time.time()-t0:.0f}s", flush=True)
        else: print(f"leaf {name:>14} depth {d:2d}: FAILED {row['error']}", flush=True)
json.dump(out, open(f"convergence_{'_'.join(map(str, depths))}.json", "w"), indent=1)
