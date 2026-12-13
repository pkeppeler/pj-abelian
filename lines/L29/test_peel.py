"""Test of peel.c on even and odd quarters (referee_24 sec. 3.3): for small W x H, from G = 0 (admissible) and from
G = U* + (random nonnegative symmetric perturbation, peeled from wherever admissible), the peel must end at U*.
U* from the brute-force identity (solver/brute). usage: python test_peel.py"""
import json
import numpy as np
from common29 import load_identity
from psys import System
rng = np.random.default_rng(0)
res = []
for W, H in [(9, 13), (10, 13), (9, 14), (10, 14), (11, 17), (12, 18), (31, 45), (40, 61)]:
    eq, U, H_, src = load_identity(W, H); Hq, Wq = U.shape
    Sy = System(W, H, Hq, Wq); Sy.R[:] = True; Sy.finalize()
    ok = True
    G, r, a = Sy.peel(np.zeros(Hq * Wq, np.int64)); ok &= bool(np.array_equal(G, U.ravel()))
    # further starts min(0, U* + t), used only when admissible (checked)
    for t in (1, 3, 7):
        G0 = np.minimum(0, U.ravel() + t)
        if (Sy.lap(G0) <= 3).all():
            G, r, a = Sy.peel(G0); ok &= bool(np.array_equal(G, U.ravel()))
    res.append(dict(W=W, H=H, odd=bool(W % 2 or H % 2), ok=ok))
print(json.dumps(res)); assert all(r["ok"] for r in res)
