"""Check of the barrier (decay) lemma, NOTES sec. 3.2: for every row y0 of v_inf,
c <= y0 + k(y0), k = least k with k(k+1)/2 >= M(y0) = max_x v_inf(x, y0).
Also measures the nondegeneracy profile M(y0) against (c - y0)^2 / 2 (the P0 parabola)."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4_check import v_inf

out = []
for W in [int(a) for a in sys.argv[1:]]:
    v, c = v_inf(W)
    M = v.max(axis=1)[:c + 1]
    k = np.ceil((np.sqrt(8 * M + 1) - 1) / 2).astype(int)
    assert np.all(k * (k + 1) // 2 >= M) and np.all(((k - 1) * k // 2 < M) | (M == 0))
    bound = np.arange(1, c + 2) + k          # rows are 1-based
    assert np.all(c <= bound), W
    ys = np.arange(1, c + 2)
    d = c + 1 - ys                            # distance to the first zero row
    sel = (d >= 5) & (d <= 0.3 * W)
    ratio = (2 * M[sel] / d[sel] ** 2)
    rec = {"W": W, "c": c, "min_bound": int(bound.min()), "slack_min": int(bound.min() - c),
           "argmin_y0": int(ys[bound.argmin()]),
           "2M/d^2 over d in [5, 0.3W]: min, median, max": [float(ratio.min()), float(np.median(ratio)), float(ratio.max())],
           "M(c)": int(M[c - 1]), "M(c-1)": int(M[c - 2])}
    print(rec, flush=True)
    out.append(rec)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t3_decay.json"), "w"), indent=1)
