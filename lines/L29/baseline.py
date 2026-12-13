"""Baseline: the same Kleene iteration with every cell free (pure cell-level least action, no pieces)."""
import sys, json, time
import numpy as np
from common29 import load_identity
from pieces import System, real_lower_bound
W = int(sys.argv[1]); start = sys.argv[2] if len(sys.argv) > 2 else "uR"
eq, U, H, src = load_identity(W)
Hq, Wq = U.shape
Sy = System(W, H, Hq, Wq); Sy.R[:] = True; Sy.finalize()
if start == "V":
    from cont29 import continuum
    V = continuum(W, H)["V"]
    lb = np.floor(V).astype(np.int64).ravel(); bad = ~np.isfinite(V.ravel())
    lb[bad] = real_lower_bound(W, H, Hq, Wq)[bad]
else:
    lb = real_lower_bound(W, H, Hq, Wq)
t = time.time()
k, g, it = Sy.solve_c(np.zeros(0, np.int64), lb)
res = (dict(W=W, start=start, iterations=it, exact=bool(np.array_equal(g, U.ravel())),
                      raise_total=int((g - lb).sum()), max_gap=int((U.ravel() - lb).max()), seconds=round(time.time() - t, 1)))
print(json.dumps(res))
