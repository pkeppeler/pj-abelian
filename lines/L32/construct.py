"""L32: patterns of non-circle Hessians constructed from A alone, by LPS's obstacle form (PREREG_construct.md, 168e292).

For a Hessian A and an admissible phase (beta, gamma): u = the LEAST integer function with Lap u <= 3 and
u >= Q = q_A + beta.x + gamma; computed on the torus Z^2 / Lambda_A (Lambda_A = {v : A v in Z^2}) as w = u - Q by the
monotone Kleene iteration (L29 Theorem 4). P(A) = the set of Laplacian patterns over all phases. A data pattern
(L29 true-patch record) is "constructed" if it equals some element of P(A) under translation and the 8 symmetries.
Gates: (C) positive control on circle Hessians, (M) mutant Lap <= 2, (V) non-vacuity against a different Hessian of
equal det.  Usage: python3 construct.py DATA_DIR W [W ...]"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np

DATA = sys.argv[1]; WS = [int(w) for w in sys.argv[2:]]
RHS_CAP = 3
MAXW = [0]

def lattice(A):
    a, b, c = A
    D = 1
    for x in (a, b, c): D = D * x.denominator // math.gcd(D, x.denominator)
    # Lambda_A = {v : A v in Z^2} contains D Z^2; find a basis by scanning the box [-D, D]^2 for a minimal-index pair
    vs = [(x, y) for x in range(-D, D + 1) for y in range(0, D + 1) if (x, y) != (0, 0) and (y > 0 or x > 0)
          and (a * x + c * y).denominator == 1 and (c * x + b * y).denominator == 1]
    vs.sort(key=lambda v: (v[0] ** 2 + v[1] ** 2, v))
    # index of Lambda_A = det: smallest |det| over pairs; take the first short pair achieving it
    best = None
    for i, v in enumerate(vs[:80]):
        for w in vs[i + 1:600]:
            d = abs(v[0] * w[1] - v[1] * w[0])
            if d and (best is None or d < best[2]): best = (v, w, d)
    return best

class Torus:
    def __init__(s, A):
        s.A = A; s.v1, s.v2, s.det = lattice(A)
        v1, v2 = s.v1, s.v2
        s.adj = ((v2[1], -v2[0]), (-v1[1], v1[0])); s.sg = abs(v1[0] * v2[1] - v1[1] * v2[0])
        reps = {}
        R = s.det
        for x in range(-R, R + 1):
            for y in range(-R, R + 1):
                k = s.key(x, y)
                if k not in reps: reps[k] = (x, y)
        assert len(reps) == s.det
        s.pts = list(reps.values()); s.idx = {s.key(*p): i for i, p in enumerate(s.pts)}
        s.nb = [[s.idx[s.key(x + dx, y + dy)] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))] for x, y in s.pts]
    def key(s, x, y):
        (p, q), (r, t) = s.adj
        return ((p * x + q * y) % s.sg, (r * x + t * y) % s.sg)
    def key_arr(s, X, Y):
        (p, q), (r, t) = s.adj
        return np.mod(p * X + q * Y, s.sg), np.mod(r * X + t * Y, s.sg)

def phases(A, T):
    a, b, c = A; v1, v2 = T.v1, T.v2
    q = lambda v: a * v[0] ** 2 / 2 + c * v[0] * v[1] + b * v[1] ** 2 / 2
    d = v1[0] * v2[1] - v1[1] * v2[0]; r1, r2 = -q(v1), -q(v2)
    b0 = ((r1 * v2[1] - r2 * v1[1]) / d, (v1[0] * r2 - v2[0] * r1) / d)
    d1 = (Fr(v2[1], d), Fr(-v2[0], d)); d2 = (Fr(-v1[1], d), Fr(v1[0], d))
    cand = {((b0[0] + i * d1[0] + j * d2[0]) % 1, (b0[1] + i * d1[1] + j * d2[1]) % 1) for i in range(abs(d)) for j in range(abs(d))}
    gens = [(a % 1, c % 1), (c % 1, b % 1)]
    classes, seen = [], set()
    for bb in sorted(cand):
        if bb in seen: continue
        orb, fr = {bb}, [bb]
        while fr:
            x = fr.pop()
            for g in gens:
                for sg in (1, -1):
                    y = ((x[0] + sg * g[0]) % 1, (x[1] + sg * g[1]) % 1)
                    if y not in orb: orb.add(y); fr.append(y)
        seen |= orb; classes.append(bb)
    return classes

def solve(A, T, beta, gamma, cap=None):
    # divergence cap 20*det + 100 (deviation from PREREG's 10^6, for speed; converged solutions report max w, which
    # stays far below the cap -- logged as MAXW)
    a, b, c = A; tr = a + b; rhs = RHS_CAP - tr
    if cap is None: cap = 20 * T.det + 100
    Q = [a * x * x / 2 + c * x * y + b * y * y / 2 + beta[0] * x + beta[1] * y + gamma for x, y in T.pts]
    for (x, y) in T.pts[:3]:
        for v in (T.v1, T.v2):
            X2, Y2 = x + v[0], y + v[1]
            dq = (a * X2 * X2 / 2 + c * X2 * Y2 + b * Y2 * Y2 / 2 + beta[0] * X2 + beta[1] * Y2) - (a * x * x / 2 + c * x * y + b * y * y / 2 + beta[0] * x + beta[1] * y)
            assert dq.denominator == 1, "phase not periodic"
    f = [(-qq) % 1 for qq in Q]; w = list(f)
    while True:
        changed = False
        for i in range(T.det):
            need = (sum(w[j] for j in T.nb[i]) - rhs) / 4
            if need > w[i]:
                w[i] = f[i] + math.ceil(need - f[i]); changed = True
                if w[i] > cap: return None
        if not changed: break
    MAXW[0] = max(MAXW[0], max(w))
    E = np.zeros((T.sg, T.sg), dtype=np.int64); E[:] = -99
    for i, (x, y) in enumerate(T.pts):
        e = tr + sum(w[j] for j in T.nb[i]) - 4 * w[i]; assert e.denominator == 1
        E[T.key(x, y)] = int(e)
    return E

def construct(A):
    T = Torus(A); out = []; div = 0
    for beta in phases(A, T):
        Q0 = [A[0] * x * x / 2 + A[2] * x * y + A[1] * y * y / 2 + beta[0] * x + beta[1] * y for x, y in T.pts]
        for g in sorted({(-qq) % 1 for qq in Q0}):
            E = solve(A, T, beta, g)
            if E is None: div += 1
            else: out.append(E)
    return T, out, div

# ---------------- data ----------------
def fn_lap(r, X, Y):
    a, b, c = (Fr(x) for x in r["A"]); a_, b_, d_ = r["lattice_hnf"]
    beta = [Fr(x) for x in r["beta"]]; gamma = Fr(r["gamma"]); p = {tuple(int(t) for t in k.split(",")): Fr(v) for k, v in r["p"].items()}
    D = 2
    for x in [a, b, c, gamma] + beta + list(p.values()): D = D * x.denominator // math.gcd(D, x.denominator)
    I = lambda q: int(q * D)
    def F(X, Y):
        row = Y - 1; col = X - 1; rm = np.mod(row, a_); k = (row - rm) // a_; cm = np.mod(col - k * b_, d_)
        P = np.zeros(X.shape, dtype=np.int64)
        for kk, v in p.items(): P[(rm == kk[0]) & (cm == kk[1])] = I(v)
        return I(a / 2) * X * X + I(c) * X * Y + I(b / 2) * Y * Y + I(beta[0]) * X + I(beta[1]) * Y + I(gamma) + P
    return (F(X + 1, Y) + F(X - 1, Y) + F(X, Y + 1) + F(X, Y - 1) - 4 * F(X, Y)) // D

SYM = [((1, 0), (0, 1)), ((-1, 0), (0, 1)), ((1, 0), (0, -1)), ((-1, 0), (0, -1)),
       ((0, 1), (1, 0)), ((0, -1), (1, 0)), ((0, 1), (-1, 0)), ((0, -1), (-1, 0))]
def match(T, E, Ld, X, Y):
    """is the data Laplacian Ld (on the box X, Y) equal to E(g x + s) for a symmetry g and translation s?"""
    for (p, q), (r, t) in SYM:
        GX, GY = p * X + q * Y, r * X + t * Y
        for (sx, sy) in T.pts:
            k1, k2 = T.key_arr(GX + sx, GY + sy)
            if (E[k1, k2] == Ld).all(): return True
    return False
def distinct(T, Es):
    reps = []
    n = int(2 * math.isqrt(T.det)) + 4
    Y, X = np.mgrid[0:n, 0:n]
    for E in Es:
        k1, k2 = T.key_arr(X, Y); L = E[k1, k2]
        if not any(match(T, R, L, X, Y) for R in reps): reps.append(E)
    return reps

def kind_of(A):
    a, b, c = A; r = a + b - 2
    if A in ((2, 0, 0), (0, 2, 0)): return "band"
    if r == 0: return "tangency"
    if r > 0 and (1 / r).denominator == 1: return "circle" if 1 / r > 1 else "unit"
    if r < 0 and (1 / -r).denominator == 1 and (A[0] - A[1]) * (1 / -r) == int((A[0] - A[1]) * (1 / -r)) and (2 * A[2] / -r).denominator == 1: return "twin"
    return "other"

def run_one(rec, cache={}):
    A = tuple(Fr(x) for x in rec["A"])
    if A not in cache: cache[A] = construct(A)
    T, Es, div = cache[A]
    n = int(2 * math.isqrt(T.det)) + 6
    Y, X = np.mgrid[1:1 + n, 1:1 + n]
    Ld = fn_lap(rec, X, Y)
    ok = any(match(T, E, Ld, X, Y) for E in Es)
    return A, T, Es, div, ok, (Ld, X, Y)

def main():
    global RHS_CAP
    recs = {W: json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"] for W in WS}
    tot = {W: sum(r["cells_owned"] for r in recs[W]) for W in WS}
    st = Counter(); lines = []
    def rep(s): print(s); lines.append(s)
    for W in WS:
        rs = sorted(recs[W], key=lambda r: -r["cells_owned"]); seenA = set(); byk = {}
        for r in rs:
            A = tuple(Fr(x) for x in r["A"])
            if A in seenA: continue
            seenA.add(A); byk.setdefault(kind_of(A), []).append(r)
        ncontrol = 20 if W == 4800 else 10
        control = byk.get("circle", [])[:ncontrol]
        # (C) control and (M) mutant
        RHS_CAP = 3
        cres = [run_one(r) for r in control]
        okC = sum(1 for x in cres if x[4])
        rep("W=%d (C) positive control: %d/%d circle Hessians constructed (|P| per Hessian: %s)" % (W, okC, len(cres), [len(distinct(x[1], x[2])) for x in cres]))
        RHS_CAP = 2
        mres = [run_one(r, cache={}) for r in control[:5]]
        okM = sum(1 for x in mres if x[4])
        rep("W=%d (M) mutant Lap <= 2: %d/%d constructed (must be 0)" % (W, okM, len(mres)))
        RHS_CAP = 3
        st[("C", W)] = (okC, len(cres)); st[("M", W)] = okM
        if okC != len(cres) or okM: rep("W=%d CONTROL OR MUTANT FAILED: construction void at this W" % W)
        for kind in ("tangency", "twin", "other"):
            rs_k = byk.get(kind, []); okn = cells_ok = 0
            for r in rs_k:
                A, T, Es, div, ok, (Ld, X, Y) = run_one(r)
                P = distinct(T, Es)
                # (V) non-vacuity: against another Hessian of the same det from the control/class pool
                v = "-"
                if ok:
                    others = [x for x in cres if x[1].det == T.det and x[0] != A]
                    if others:
                        v = "fails against %s: %s" % ([str(z) for z in others[0][0]], not any(match(others[0][1], E, Ld, X, Y) for E in others[0][2]))
                okn += ok; cells_ok += r["cells_owned"] if ok else 0
                st[(kind, W, ok)] += 1
                rep("W=%d %-8s A=(%s,%s,%s) det=%d cells=%d phases=%d diverge=%d |P|=%d -> %s  V:%s" % (
                    W, kind, *[str(z) for z in A], T.det, r["cells_owned"], len(Es) + div, div, len(P), "CONSTRUCTED" if ok else "NOT in P(A)", v))
            if rs_k:
                cells = sum(r["cells_owned"] for r in rs_k)
                rep("W=%d %s: %d/%d constructed; cells %d/%d (%.3f%% of patch cells constructed)" % (W, kind, okn, len(rs_k), cells_ok, cells, 100 * cells_ok / tot[W]))
    rep("max w over all converged solutions: %s (cap 20*det+100)" % MAXW[0])
    rep("# done")

if __name__ == "__main__":
    main()
