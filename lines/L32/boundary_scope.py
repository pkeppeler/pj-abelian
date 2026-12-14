"""L32: boundary-layer scope (PREREG_last.md (2), d81be0e). For every tangency patch at 4800 and 7801 and the 10 largest
circle patches: U* - u'' on the owned cells, u'' = best phase of P(A), transported, + exact harmonic/affine fit on the
deep cells (dist >= 4). Usage: python3 boundary_scope.py DATA_DIR L29_DIR"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.ndimage import distance_transform_cdt
DATA, L29 = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], DATA, "1"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, L29)
import construct as C
from common29 import load_identity

def lap(F):
    L = np.zeros_like(F); L[1:-1, 1:-1] = F[2:, 1:-1] + F[:-2, 1:-1] + F[1:-1, 2:] + F[1:-1, :-2] - 4 * F[1:-1, 1:-1]; return L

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
    return {T.key(*p): w[i] for i, p in enumerate(T.pts)}

PH = {}
def phase_list(A, T):
    if A not in PH:
        out = []
        for beta in C.phases(A, T):
            Q0 = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + beta[0] * x + beta[1] * y for x, y in T.pts]
            for g in sorted({(-q) % 1 for q in Q0}): out.append((beta, g, C.solve(A, T, beta, g)))
        PH[A] = out
    return PH[A]

def analyse(r, own, U, shift_mutant=False):
    A = tuple(Fr(x) for x in r["A"]); T = C.Torus(A)
    r0, r1, c0, c1 = r["bbox_rowcol"]; r0 -= 3; c0 -= 3; r1 += 3; c1 += 3
    r0 = max(r0, 1); c0 = max(c0, 1); r1 = min(r1, U.shape[0] - 2); c1 = min(c1, U.shape[1] - 2)
    m = own[r0:r1 + 1, c0:c1 + 1] == r["id"]; g = U[r0:r1 + 1, c0:c1 + 1].astype(np.int64)
    pad = np.pad(m, 1); dist = distance_transform_cdt(pad, metric="taxicab")[1:-1, 1:-1]
    inter = dist >= 2; deep = dist >= 4
    rows, cols = np.mgrid[r0:r1 + 1, c0:c1 + 1]; Xw, Yw = cols + 1, rows + 1
    Ld = lap(np.pad(U, 0)[r0 - 1:r1 + 2, c0 - 1:c1 + 2].astype(np.int64))[1:-1, 1:-1]
    best = None
    for beta, gam, E in phase_list(A, T):
        for gs in C.SYM:
            (p, q), (s_, t) = gs; GX, GY = p * Xw + q * Yw, s_ * Xw + t * Yw
            for sx, sy in T.pts:
                k1, k2 = T.key_arr(GX + sx, GY + sy); nb = int(((E[k1, k2] != Ld) & inter).sum())
                if best is None or nb < best[0]: best = (nb, beta, gam, gs, (sx, sy))
                if nb == 0: break
            if best[0] == 0: break
        if best[0] == 0: break
    nb, beta, gam, gs, (sx, sy) = best
    if shift_mutant: sx += 1  # (1,0) is not in Lambda_A for these A (checked below)
    wd = solve_w(A, T, beta, gam); (p, q), (s_, t) = gs; a, b_, c = A
    def up(X, Y):
        x, y = p * X + q * Y + sx, s_ * X + t * Y + sy
        return a * x * x / 2 + c * x * y + b_ * y * y / 2 + beta[0] * x + beta[1] * y + gam + wd[T.key(x, y)]
    cells = np.argwhere(m); UP = {}
    for i, j in cells: UP[i, j] = up(int(Xw[i, j]), int(Yw[i, j]))
    dc = [(i, j) for i, j in cells if deep[i, j]]
    if len(dc) < 6: return dict(A=A, status="too few deep cells", ndeep=len(dc), nb=nb)
    basis = lambda X, Y: [Fr(X * X - Y * Y, 2), Fr(X * Y), Fr(X), Fr(Y), Fr(1)]
    Bm = np.array([[float(z) for z in basis(int(Xw[i, j]), int(Yw[i, j]))] for i, j in dc])
    rhs = np.array([float(Fr(int(g[i, j])) - UP[i, j]) for i, j in dc])
    sol = np.linalg.lstsq(Bm, rhs, rcond=None)[0]; coef = [Fr(z).limit_denominator(4 * T.det) for z in sol]
    corr = lambda X, Y: sum(cf * z for cf, z in zip(coef, basis(X, Y)))
    exact = all(UP[i, j] + corr(int(Xw[i, j]), int(Yw[i, j])) == g[i, j] for i, j in dc)
    if not exact: return dict(A=A, status="not constructible", ndeep=len(dc), nb=nb)
    prof = Counter(); mx = 0
    for i, j in cells:
        dlt = Fr(int(g[i, j])) - UP[i, j] - corr(int(Xw[i, j]), int(Yw[i, j]))
        if dlt != 0: prof[(int(dist[i, j]), 1 if dlt > 0 else -1)] += 1; mx = max(mx, abs(dlt))
    return dict(A=A, status="ok", ndeep=len(dc), nb=nb, prof=prof, mx=mx, n=int(m.sum()))

recs_all = {}
summary = []
gC = True; gM = True
for W in (4800, 7801):
    recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
    own = np.load(os.path.join(DATA, "w%d_patch_owner.npz" % W))["owner"]
    eq, U, H, src = load_identity(W); print("W=%d U* from %s" % (W, src)); sys.stdout.flush()
    tang = [r for r in sorted(recs, key=lambda r: -r["cells_owned"]) if C.kind_of(tuple(Fr(x) for x in r["A"])) == "tangency"]
    circ = [r for r in sorted(recs, key=lambda r: -r["cells_owned"]) if C.kind_of(tuple(Fr(x) for x in r["A"])) == "circle"][:10]
    for label, group in (("tangency", tang), ("circle", circ)):
        cnt = Counter()
        for r in group:
            res = analyse(r, own, U)
            if res["status"] != "ok":
                cnt[res["status"]] += 1
                print("  W=%d %s id=%d A=(%s) %s (deep %d, interior Lap mismatches %d)" % (W, label, r["id"], ",".join(r["A"]), res["status"], res["ndeep"], res["nb"])); continue
            prof = res["prof"]; anyd = bool(prof); d1only = anyd and all(k[0] == 1 for k in prof); d2 = any(k[0] >= 2 for k in prof)
            cnt["any"] += anyd; cnt["dist1 only"] += d1only; cnt["dist>=2"] += d2; cnt["none"] += not anyd; cnt["ok"] += 1
            print("  W=%d %s id=%d A=(%s) cells=%d deep=%d Lap-mismatch(dist>=2)=%d | U*-u'' != 0 on %d cells, (dist,sign): %s, max %s" % (
                W, label, r["id"], ",".join(r["A"]), res["n"], res["ndeep"], res["nb"], sum(prof.values()), sorted(prof.items()), res["mx"]))
            if W == 7801 and r["id"] in (936, 916): gC &= d2
        tot = len(group)
        print("W=%d %s: %d patches; constructible %d; U*-u'' != 0 somewhere: %d; only at dist 1: %d; at dist >= 2: %d; identical: %d; not constructible / too thin: %d / %d" % (
            W, label, tot, cnt["ok"], cnt["any"], cnt["dist1 only"], cnt["dist>=2"], cnt["none"], cnt["not constructible"], cnt["too few deep cells"]))
        if label == "tangency":
            frac = cnt["any"] / tot
            summary.append("W=%d tangency: %d/%d with U*-u'' != 0 (%.0f%%) -> %s" % (W, cnt["any"], tot, 100 * frac, "G generic layer" if frac >= 0.5 else "S special"))
        sys.stdout.flush()
    # (M) mutant: non-matching translation must break the deep fit
    for r in tang[:5]:
        A = tuple(Fr(x) for x in r["A"]); T = C.Torus(A); assert T.key(1, 0) != T.key(0, 0)
        res = analyse(r, own, U, shift_mutant=True); ok = res["status"] == "not constructible"; gM &= ok
        print("  (M) W=%d id=%d shifted by (1,0): %s -> %s" % (W, r["id"], res["status"], ok))
    del U, eq
print("(C) known failures 936, 916 nonzero at dist >= 2: %s ; (M) mutant fits fail: %s" % (gC, gM))
print("# GATES %s" % ("PASS" if gC and gM else "FAIL"))
for s in summary: print("# " + s)
