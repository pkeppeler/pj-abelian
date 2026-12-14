"""L32: local least solve for the 2 tangency patches that fail T at W = 7801 (PREREG_local.md, 142ef00).

For an environment g (a function on a box around Omega = the patch's owned cells), L_g = the least integer u on Omega
with Lap u <= RHS (3; mutant 2) on Omega and u = g outside. Computed as d = u - g (d = 0 outside): least d with
Lap d <= RHS - Lap g on Omega, by Kleene iteration from below started at floor(phi) - 1, phi = real solution of
Lap phi = RHS - Lap g (phi is below every admissible d by the discrete maximum principle).
Environments: U* (true potential, L29 common29.load_identity, read-only) and u'' (best phase of P(A), transported by
the best symmetry / translation, plus the exact harmonic-quadratic + affine fit on the deep cells).
Usage: python3 local_fail7801.py DATA_DIR L29_DIR"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
from scipy.ndimage import distance_transform_cdt
DATA, L29 = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], DATA, "1"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, L29)
import construct as C
from common29 import load_identity

W = 7801
recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
own = np.load(os.path.join(DATA, "w%d_patch_owner.npz" % W))["owner"]
eq, U, H, src = load_identity(W)
print("U* loaded from", src, "shape", U.shape); sys.stdout.flush()
NB = ((1, 0), (-1, 0), (0, 1), (0, -1))

def lap(F):  # interior Laplacian of a 2D array (rows Y, cols X); border = 0
    L = np.zeros_like(F); L[1:-1, 1:-1] = F[2:, 1:-1] + F[:-2, 1:-1] + F[1:-1, 2:] + F[1:-1, :-2] - 4 * F[1:-1, 1:-1]; return L

def local_least(mask, rhs_minus_lapg):
    """least integer d on mask (2D bool, False on the border) with Lap d <= rhs_minus_lapg on mask, d = 0 off mask."""
    idx = -np.ones(mask.shape, dtype=np.int64); cells = np.argwhere(mask); idx[mask] = np.arange(len(cells))
    M = lil_matrix((len(cells), len(cells))); b = np.zeros(len(cells))
    for k, (i, j) in enumerate(cells):
        M[k, k] = -4.0; b[k] = float(rhs_minus_lapg[i, j])
        for di, dj in NB:
            if mask[i + di, j + dj]: M[k, idx[i + di, j + dj]] = 1.0
    phi = spsolve(M.tocsr(), b)
    d = np.zeros(mask.shape, dtype=np.int64); d[mask] = np.floor(phi).astype(np.int64) - 1
    it = 0
    while True:
        it += 1
        s = np.zeros_like(d); s[1:-1, 1:-1] = d[2:, 1:-1] + d[:-2, 1:-1] + d[1:-1, 2:] + d[1:-1, :-2]
        need = -((-(s - rhs_minus_lapg)) // 4)  # ceil((s - rhs)/4)
        new = np.where(mask, np.maximum(d, need), 0)
        if (new == d).all(): return d, it
        d = new

def solve_w(A, T, beta, gamma):
    """C.solve, returning w (dict torus key -> Fraction) instead of the Laplacian pattern."""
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

def window(r, pad=3):
    r0, r1, c0, c1 = r["bbox_rowcol"]; r0 -= pad; c0 -= pad; r1 += pad; c1 += pad
    return r0, r1, c0, c1

def true_env_test(r, rhs=3):
    r0, r1, c0, c1 = window(r)
    m = own[r0:r1 + 1, c0:c1 + 1] == r["id"]
    g = U[r0:r1 + 1, c0:c1 + 1].astype(np.int64)
    d, it = local_least(m, rhs - lap(g))
    return m, g, d, it

out = {}
print("== (C) control: true-environment local solve on the 3 largest passing tangency patches at 7801")
ctl = [r for r in sorted(recs, key=lambda r: -r["cells_owned"]) if C.kind_of(tuple(Fr(x) for x in r["A"])) == "tangency" and r["id"] not in (916, 936)][:3]
gC = True
for r in ctl:
    m, g, d, it = true_env_test(r)
    ok = not d[m].any(); gC &= ok
    print("  id=%d A=(%s) cells=%d iters=%d  L_U* == U* on Omega: %s" % (r["id"], ",".join(r["A"]), m.sum(), it, ok))

gM = gN = True; verdict = {}
for pid in (936, 916):
    r = next(x for x in recs if x["id"] == pid); A = tuple(Fr(x) for x in r["A"]); T = C.Torus(A)
    print("== id=%d A=(%s) det=%d cells=%d" % (pid, ",".join(r["A"]), T.det, r["cells_owned"]))
    r0, r1, c0, c1 = window(r)
    m, g, d, it = true_env_test(r)
    O1 = not d[m].any()
    print("  (T) true environment: L_U* == U* on Omega: %s (cells differing %d, iters %d) -> %s" % (O1, int((d[m] != 0).sum()), it, "O1 boundary layer" if O1 else "O2 not least"))
    _, _, dM, _ = true_env_test(r, rhs=2); mutok = dM[m].any(); gM &= mutok
    print("  (M) mutant Lap<=2, true environment: L != U* on Omega: %s (cells differing %d)" % (mutok, int((dM[m] != 0).sum())))
    # deep / interior cells in window coordinates
    dist = distance_transform_cdt(m, metric="taxicab")
    inter = (dist >= 2); deep = dist >= 4
    rows, cols = np.mgrid[r0:r1 + 1, c0:c1 + 1]; Xw, Yw = cols + 1, rows + 1
    Ld = lap(g)
    # best phase / symmetry / translation on interior cells
    best = (10 ** 9,)
    for beta in C.phases(A, T):
        Q0 = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + beta[0] * x + beta[1] * y for x, y in T.pts]
        for gam in sorted({(-q) % 1 for q in Q0}):
            E = C.solve(A, T, beta, gam)
            for gs in C.SYM:
                (p, q), (s_, t) = gs
                GX, GY = p * Xw + q * Yw, s_ * Xw + t * Yw
                for sx, sy in T.pts:
                    k1, k2 = T.key_arr(GX + sx, GY + sy); bad = (E[k1, k2] != Ld) & inter
                    if bad.sum() < best[0]: best = (int(bad.sum()), beta, gam, gs, (sx, sy), bad)
    nb_, beta, gam, gs, (sx, sy), bad = best
    print("  best phase: beta=(%s,%s) gamma=%s sym=%s shift=(%d,%d) interior mismatches=%d (deep: %d)" % (beta[0], beta[1], gam, gs, sx, sy, nb_, int((bad & deep).sum())))
    # (R) residues of mismatch cells vs deep cells (data-coordinate torus classes)
    k1, k2 = T.key_arr(Xw, Yw); res = k1 * T.sg + k2
    rbad = set(res[bad].tolist()); rdeep = set(res[deep].tolist())
    R_ok = not (rbad & rdeep)
    print("  (R) mismatch residues %d, of which seen at deep cells: %d -> %s; residues seen at deep cells %d / %d" % (len(rbad), len(rbad & rdeep), R_ok, len(rdeep), T.det))
    # u'' : transported periodic least solution + exact harmonic/affine fit on deep cells
    wd = solve_w(A, T, beta, gam); (p, q), (s_, t) = gs; a, b_, c = A
    def uprime(X, Y):
        x, y = p * X + q * Y + sx, s_ * X + t * Y + sy
        return a * x * x / 2 + c * x * y + b_ * y * y / 2 + beta[0] * x + beta[1] * y + gam + wd[T.key(x, y)]
    up = {}
    for i in range(m.shape[0]):
        for j in range(m.shape[1]): up[i, j] = uprime(int(Xw[i, j]), int(Yw[i, j]))
    dc = np.argwhere(deep)
    basis = lambda X, Y: [Fr(X * X - Y * Y, 2), Fr(X * Y), Fr(X), Fr(Y), Fr(1)]
    Bm = np.array([[float(z) for z in basis(int(Xw[i, j]), int(Yw[i, j]))] for i, j in dc])
    rhsv = np.array([float(Fr(int(g[i, j])) - up[i, j]) for i, j in dc])
    sol = np.linalg.lstsq(Bm, rhsv, rcond=None)[0]
    coef = [Fr(z).limit_denominator(4 * T.det) for z in sol]
    corr = lambda X, Y: sum(cf * z for cf, z in zip(coef, basis(X, Y)))
    exact = all(up[i, j] + corr(int(Xw[i, j]), int(Yw[i, j])) == g[i, j] for i, j in dc)
    print("  u'' fit on %d deep cells exact: %s (coef %s)" % (len(dc), exact, [str(z) for z in coef]))
    if not exact:
        print("  u'' not constructible -> (P), (N) not decided"); verdict[pid] = ("O1" if O1 else "O2", None, R_ok); gN = False; continue
    G2 = np.zeros(m.shape, dtype=object)
    for (i, j), v in up.items(): G2[i, j] = v + corr(int(Xw[i, j]), int(Yw[i, j]))
    den = 1
    for v in G2.ravel(): den = den * v.denominator // math.gcd(den, v.denominator)
    assert den == 1, "u'' not integer"
    G2 = G2.astype(np.int64)
    dP, itP = local_least(m, 3 - lap(G2))
    P_ok = not dP[m].any()
    diffenv = int(((G2 != g) & m).sum())
    LUstar_vs_LUpp = int(((g + d != G2 + dP) & m).sum())
    N_ok = LUstar_vs_LUpp > 0; gN &= N_ok
    print("  (P) periodic environment: L_u'' == u'' on Omega: %s (cells differing %d, iters %d)" % (P_ok, int((dP[m] != 0).sum()), itP))
    print("  (N) L_U* vs L_u'' differ on %d Omega cells (u'' vs U* differ on %d Omega cells) -> %s" % (LUstar_vs_LUpp, diffenv, N_ok))
    # sign profile: where U* and u'' differ, by distance to unowned
    dd = (g - G2)[m]; dist_m = dist[m]
    prof = Counter((int(k), int(np.sign(v))) for k, v in zip(dist_m, dd) if v != 0)
    print("  U* - u'' on Omega, nonzero (distance, sign): count %s ; max |diff| %d" % (sorted(prof.items()), int(np.abs(dd).max())))
    verdict[pid] = ("O1" if O1 else "O2", P_ok, R_ok)

print("== gates: (C) %s  (M) %s  (N) %s" % (gC, gM, gN))
print("# GATES %s" % ("PASS" if gC and gM and gN else "FAIL"))
for pid, v in verdict.items(): print("# id=%d (T) %s  (P) %s  (R) %s" % (pid, *v))
