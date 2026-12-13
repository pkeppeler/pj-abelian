"""L32: phase selection for the Hessians with |P(A)| = 2 (all are negative-radius twins). Per phase (beta class, gamma
threshold) record which of the two constructed patterns it yields, and which one the data has. Also the data's own
phase: beta_data mod (Z^2 + A Z^2) and gamma* = the largest gamma with Q_{beta_data, gamma} <= F_data (the obstacle
touching the data), mapped to its threshold class. Descriptive; no rule is claimed unless tested on held-out widths.
Usage: python3 twin_phases.py DATA_DIR W [W ...]"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C
DATA = sys.argv[1]; WS = [int(w) for w in sys.argv[2:]]
for W in WS:
    recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
    done = set()
    for r in sorted(recs, key=lambda r: -r["cells_owned"]):
        A = tuple(Fr(x) for x in r["A"])
        if A in done or C.kind_of(A) not in ("twin", "other", "tangency"): continue
        done.add(A)
        T = C.Torus(A); betas = C.phases(A, T)
        n = int(2 * math.isqrt(T.det)) + 6
        Y, X = np.mgrid[1:1 + n, 1:1 + n]; Ld = C.fn_lap(r, X, Y)
        rows = []; reps = []
        for beta in betas:
            Q0 = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + beta[0] * x + beta[1] * y for x, y in T.pts]
            for g in sorted({(-q) % 1 for q in Q0}):
                E = C.solve(A, T, beta, g)
                k1, k2 = T.key_arr(X - 1, Y - 1); L = E[k1, k2]
                cid = next((i for i, R in enumerate(reps) if C.match(T, R, L, X - 1, Y - 1)), None)
                if cid is None: reps.append(E); cid = len(reps) - 1
                rows.append((beta, g, cid))
        if len(reps) < 2: continue
        data_cid = [i for i, R in enumerate(reps) if C.match(T, R, Ld, X, Y)]
        # data's own phase: beta_data, gamma* = gamma_data + min p (largest gamma with Q <= F)
        bd = tuple(Fr(x) % 1 for x in r["beta"]); gd = Fr(r["gamma"]) + min(Fr(v) for v in r["p"].values())
        # threshold class of gamma*: the fractional pattern of Q_{beta_d, gamma*} on the torus -> compare to phases' patterns
        Qd = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + Fr(r["beta"][0]) * x + Fr(r["beta"][1]) * y + gd for x, y in T.pts]
        Ed = C.solve(A, T, (Fr(r["beta"][0]), Fr(r["beta"][1])), gd) if all(True for _ in [0]) else None
        dk1, dk2 = T.key_arr(X - 1, Y - 1)
        own_cid = next((i for i, R in enumerate(reps) if C.match(T, R, Ed[dk1, dk2], X - 1, Y - 1)), "new") if Ed is not None else None
        cnt = Counter(c for _, _, c in rows)
        g_by = {c: sorted(str(g) for b, g, cc in rows if cc == c) for c in cnt}
        print("W=%d %s A=(%s,%s,%s) det=%d phases=%d per class %s | data = class %s | data's own phase (beta_data, gamma*=%s) -> class %s" % (
            W, C.kind_of(A), *[str(z) for z in A], T.det, len(rows), dict(cnt), data_cid, gd, own_cid))
        for c in sorted(g_by): print("     class %d gammas: %s" % (c, " ".join(g_by[c][:40]) + (" ..." if len(g_by[c]) > 40 else "")))
