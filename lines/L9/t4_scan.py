"""Exhaustive T4 check for small W: for every H in 1..2c+5, a row with U = B exists iff H >= 2c+2,
and all-2 rows of e outside the two caps (rows 1..c+1 and H-c..H) exist iff H >= 2c+3.
(All-2 rows can occur inside a cap at tiny W, e.g. W = 2, 4; they are not the band.)"""
import sys, json, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4_check import v_inf, identity, exact_U

Wmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
rows = []
for W in range(1, Wmax + 1):
    v, c = v_inf(W)
    x = np.arange(1, W + 1)
    for H in range(1, 2 * c + 6):
        e = identity(W, H); vH = exact_U(e) - x * (x - W - 1)
        assert vH.min() >= 0
        z = any(not vH[y].any() for y in range(H))
        t = any(np.all(e[y - 1] == 2) for y in range(c + 2, H - c))
        assert z == (H >= 2 * c + 2) and t == (H >= 2 * c + 3), (W, H, c)
    rows.append((W, c))
print("ok", rows)
json.dump({"Wmax": Wmax, "W_c": rows}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t4_scan.json"), "w"))
