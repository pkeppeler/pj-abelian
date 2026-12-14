"""L32: H_least for the |P| = 2 phase choice (PREREG_last.md (1), d81be0e).
Usage: python3 excess_cmp.py DATA_DIR"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
DATA = sys.argv[1]; sys.argv = [sys.argv[0], DATA, "1"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C
import numpy as np

def solve_w(A, T, beta, gamma):
    a, b, c = A; rhs = 3 - (a + b)
    Q = [a * x * x / 2 + c * x * y + b * y * y / 2 + beta[0] * x + beta[1] * y + gamma for x, y in T.pts]
    f = [(-qq) % 1 for qq in Q]; w = list(f)
    while True:
        ch = False
        for i in range(T.det):
            need = (sum(w[j] for j in T.nb[i]) - rhs) / 4
            if need > w[i]: w[i] = f[i] + math.ceil(need - f[i]); ch = True
        if not ch: break
    return w

def rel(u, v):
    le = all(x <= y for x, y in zip(u, v)); ge = all(x >= y for x, y in zip(u, v))
    return "equal" if le and ge else "maj<=min" if le else "min<=maj" if ge else "incomparable"

rules = {}; held = {}
gate_C = [0, 0]
for W in (3001, 4800, 7801):
    recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
    done = set(); per = {"N1": Counter(), "N2": Counter()}; hess = {"N1": Counter(), "N2": Counter()}; sec = Counter(); comparable = {"N1": 0, "N2": 0}
    for r in sorted(recs, key=lambda r: -r["cells_owned"]):
        A = tuple(Fr(x) for x in r["A"])
        if A in done or C.kind_of(A) not in ("twin", "other", "tangency"): continue
        done.add(A)
        T = C.Torus(A); beta = C.phases(A, T)[0]
        n = int(2 * math.isqrt(T.det)) + 6
        Y, X = np.mgrid[1:1 + n, 1:1 + n]; Ld = C.fn_lap(r, X, Y)
        Q0 = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + beta[0] * x + beta[1] * y for x, y in T.pts]
        gams = sorted({(-q) % 1 for q in Q0})
        reps = []; cls = {}; ws = {}
        for g in gams:
            E = C.solve(A, T, beta, g); k1, k2 = T.key_arr(X - 1, Y - 1); L = E[k1, k2]
            cid = next((i for i, R in enumerate(reps) if C.match(T, R, L, X - 1, Y - 1)), None)
            if cid is None: reps.append(E); cid = len(reps) - 1
            cls[g] = cid; ws[g] = solve_w(A, T, beta, g)
        if len(reps) != 2: continue
        cnt = Counter(cls.values()); data = [i for i, R in enumerate(reps) if C.match(T, R, Ld, X, Y)]
        maj = max(cnt, key=cnt.get); assert cnt[0] != cnt[1]
        # (C) comparator control: consecutive gammas, n_gamma <= n_gamma'
        for g1, g2 in zip(gams, gams[1:]):
            gate_C[1] += 1; gate_C[0] += all(g1 + a <= g2 + b for a, b in zip(ws[g1], ws[g2]))
        G_maj = [g for g in gams if cls[g] == maj]; G_min = [g for g in gams if cls[g] != maj]
        res = {"N1": Counter(), "N2": Counter()}
        for gM in G_maj:
            for gm in G_min:
                res["N1"][rel(ws[gM], ws[gm])] += 1
                res["N2"][rel([gM + x for x in ws[gM]], [gm + x for x in ws[gm]])] += 1
        mM = sum(sum(ws[g]) for g in G_maj) / (len(G_maj) * T.det); mm = sum(sum(ws[g]) for g in G_min) / (len(G_min) * T.det)
        sec[mM < mm] += 1
        for N in ("N1", "N2"):
            per[N] += res[N]; comparable[N] += sum(v for k, v in res[N].items() if k != "incomparable")
            v = "H_least" if set(res[N]) == {"maj<=min"} else "reverse" if set(res[N]) == {"min<=maj"} else "incomparable"
            hess[N][v] += 1
        print("W=%d A=(%s) det=%d gammas maj/min %d/%d data=%s maj=%d | N1 %s | N2 %s | mean excess maj %.4f min %.4f" % (
            W, ",".join(map(str, A)), T.det, len(G_maj), len(G_min), data, maj, dict(res["N1"]), dict(res["N2"]), float(mM), float(mm)))
    for N in ("N1", "N2"):
        verdict = "H_least" if set(hess[N]) == {"H_least"} else "reverse" if set(hess[N]) == {"reverse"} else "incomparable"
        if verdict != "incomparable" and comparable[N] == 0: verdict = "undecided (N)"
        print("W=%d %s: pairs %s ; Hessians %s -> %s" % (W, N, dict(per[N]), dict(hess[N]), verdict))
        if W == 3001: rules[N] = verdict
        else: held[(W, N)] = verdict
    print("W=%d secondary (pre-registered): maj mean excess < min mean excess in %d of %d Hessians" % (W, sec[True], sec[True] + sec[False]))
print("(C) comparator control: monotone in gamma on %d / %d consecutive pairs -> %s" % (gate_C[0], gate_C[1], gate_C[0] == gate_C[1]))
for N in ("N1", "N2"):
    print("# %s rule read off 3001: %s ; held out 4800: %s, 7801: %s" % (N, rules[N], held[(4800, N)], held[(7801, N)]))
