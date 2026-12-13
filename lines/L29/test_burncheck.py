"""Gates for the recurrence certificate (burncheck.c, Lemma 8). The check reads only the candidate (and the grid's
neighbour table); U* is used here only to BUILD test candidates with known answers.
  (1) non-vacuity: U* itself is recurrent (it is <= U*), and so is the proved bound floor(u_R) - 1;
  (2) mutants that are NOT <= U* must be rejected: U* + 1_{p} for random cells p, U* + 1_S for random sets S, and
      U* + k on a random block; by Lemma 8 a recurrent function is <= U*, so each must fail the check.
W = 9 x 13, 10 x 14, 31 x 45 (brute force) and 600 x 900.
usage: python test_burncheck.py"""
import json
import numpy as np
from common29 import load_identity
from psys import System, real_lower_bound
from certlb import burn
rng = np.random.default_rng(1)
out = []
for W, H in [(9, 13), (10, 14), (31, 45), (600, 900)]:
    eq, U, H_, src = load_identity(W, H); Hq, Wq = U.shape
    Sy = System(W, H, Hq, Wq); Sy.R[:] = True; Sy.finalize()
    Uf = U.ravel().astype(np.int64)
    r = dict(W=W, H=H, Ustar_recurrent=burn(Sy, Uf)[0] == 0,
             uR_recurrent=burn(Sy, real_lower_bound(W, H, Hq, Wq))[0] == 0)
    rej = tot = 0
    for t in range(40):
        G = Uf.copy()
        kind = t % 3
        if kind == 0: G[rng.integers(Sy.n)] += 1
        elif kind == 1: G[rng.random(Sy.n) < 0.05] += 1; G[rng.integers(Sy.n)] += 1
        else:
            y0, x0 = rng.integers(Hq), rng.integers(Wq); m = np.zeros((Hq, Wq), bool); m[y0:y0 + 5, x0:x0 + 5] = True
            G[m.ravel()] += int(rng.integers(1, 4))
        tot += 1; rej += burn(Sy, G)[0] > 0
    r.update(mutants=tot, mutants_rejected=rej)
    out.append(r); print(json.dumps(r), flush=True)
assert all(r["Ustar_recurrent"] and r["uR_recurrent"] and r["mutants_rejected"] == r["mutants"] for r in out)
print("ALL GATES PASS")
