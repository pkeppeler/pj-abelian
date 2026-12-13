"""R23: certify the V start of exp_cont.py --start V as a lower bound (Theorem 4's end-point hypothesis).
lb = floor(V) (u_R fallback where V is not finite), exactly as exp_cont.py builds it. If lb <= U* on every cell then
theta0 = (kmax(lb), lb) <= theta_env <= theta*, so the run's end point is theta* [proved, PIECES Thm 4 + Lemma 2].
usage: L29_SCRATCH=... python3 vcheck.py W
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../lines/L29"))
from common29 import load_identity
from cont29 import continuum
from psys import real_lower_bound

W = int(sys.argv[1])
eq, U, H, src = load_identity(W)
cont = continuum(W, H)
V = cont["V"]
lb = np.floor(np.where(np.isfinite(V), V, 0)).astype(np.int64)
bad = ~np.isfinite(V)
lb[bad] = real_lower_bound(W, H, *U.shape).reshape(U.shape)[bad]
d = lb - U
print(json.dumps(dict(W=W, H=H, identity=src, cells=int(U.size), nonfinite_V=int(bad.sum()),
                      lb_above_Ustar_cells=int((d > 0).sum()), max_lb_minus_Ustar=int(d.max()),
                      min_lb_minus_Ustar=int(d.min()), max_V_minus_Ustar=float(np.nanmax(np.where(bad, -np.inf, V - U))))))
