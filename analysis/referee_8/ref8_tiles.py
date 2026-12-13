"""Referee 8: independent rebuild of the Annals tiles, the Lemma 10.3 pattern, an integer odometer, direct burning,
and the L20 hypotheses G1-G5 on every cluster. Imports nothing from the project.

Sources used (Annals = LPS, arXiv 1309.3267, read from the LaTeX):
  sec. 5: base quadruple ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1)), v(C3,C2)=0, v(C2,C1)=1, v(C1,C3)=-1, and the successor
          rule v(C2,C0)=v(C2,C1)-i v(C3,C2), v(C0,C3)=v(C1,C3)+i v(C3,C2); Lemma 5.1: v_ij^2 = c_j w_i - c_i w_j.
  Def. 7.1: T_0 = union of T_i^+-, cent(T_i^+-) - cent(T_0) = +-(1/2)(v_kj - i v_kj), (i,j,k) a rotation of (1,2,3).
  Lemma 10.3: for x in T_0 minus dT_0 on k >= 2 subtile boundaries, Lap g = 3 - k - 1[x = cent T_0].
  For k <= 1, x is interior to a subtile and Lap g is that subtile's value (tile odometers restrict to
  subodometers, Annals sec. 9). Lap g = 1 on the web (note after Lemma 10.2).

Conventions (deliberately different from lines/L20/gtiles.py): squares are indexed by their lower-left corner
(integer), vertices are integer points, a canonical tile is a set of squares together with its DOUBLED centroid.
Placing a tile at a doubled centroid needs an integer shift; this is asserted (it is the content of Annals Lemma 7.2).

Checks per circle C with 1 < c <= K (one vertical period):
  (a) Lemma 5.1(d) for every vector; |T| = c; I(T) a disc (squares edge-connected, complement edge-connected);
      90-degree symmetry about the centroid; Lambda in L_C; [L_C : Lambda] = 1 (computed by brute force);
      squares of T distinct mod Lambda;
  (b) the pattern (Lemma 10.3 inside, 1 on dT) is well defined mod Lambda and sums to 1 over a period;
  (c) [c <= KODO] an integer odometer g = ceil(q_A + b.x) + psi (psi Lambda-periodic, found by toppling on the
      torus) has Lap g equal to the pattern up to translation;
  (d) (R_T): Dhar burning of int T_C with Lap g_C burns everything;
  (e) the L20 cluster recursion with G1-G5 checked on every cluster (own implementation of the definitions);
  (f) G5 anatomy: the 180-degree rotation rho about the centre of a SINGLE tile maps Sigma to itself; record whether
      the centre is a vertex of W or the midpoint of a Sigma edge, and how many deficit-1 points / rho-orbits occur.
Usage: python3 ref8_tiles.py K [KODO]
"""
import sys
from fractions import Fraction as Fr
from collections import Counter

def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gi(a): return (-a[1], a[0])
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, b): return (a[0] - b[0], a[1] - b[1])
def gk(k, a): return (k * a[0], k * a[1])
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def soddy(C1, C0, C2, C3):
    return (2 * (C0[0] + C2[0] + C3[0]) - C1[0], gs(gk(2, ga(ga(C0[1], C2[1]), C3[1])), C1[1]))

def check_v(Ci, Cj, v):
    """Lemma 5.1(d): v(Ci,Cj)^2 = c_j w_i - c_i w_j"""
    lhs = gm(v, v); rhs = gs(gk(Cj[0], Ci[1]), gk(Ci[0], Cj[1]))
    assert lhs == rhs, ("Lemma 5.1(d) fails", Ci, Cj, v)

def enumerate_circles(K):
    base = ((1, (1, 0)), (1, (1, 2)), (0, (1, 0)), (0, (-1, 0)), (1, 0), (0, 0), (-1, 0))
    out = {}
    todo = [base]
    while todo:
        C0, P1, P2, P3, v21, v32, v13 = todo.pop()
        for (A1, A2, A3, a21, a32, a13) in ((P1, P2, P3, v21, v32, v13), (P2, P3, P1, v32, v13, v21),
                                             (P3, P1, P2, v13, v21, v32)):
            N = soddy(A1, C0, A2, A3)
            if N[0] <= 1 or N[0] > K: continue
            n21 = gs(a21, gi(a32)); n13 = ga(a13, gi(a32))
            q = (N, C0, A2, A3, n21, a32, n13)
            assert N not in out, ("twice", N)
            out[N] = q
            check_v(A2, C0, n21); check_v(A3, A2, a32); check_v(C0, A3, n13)
            todo.append(q)
    return out

# ------------------------------------------------------------------ tiles: (frozenset of lower-left corners, doubled centroid)
def foot(S):
    return {(q[0] + a, q[1] + b) for q in S for a in (0, 1) for b in (0, 1)}

def inner(S):
    cnt = Counter((q[0] + a, q[1] + b) for q in S for a in (0, 1) for b in (0, 1))
    return {v for v, k in cnt.items() if k == 4}

def is_disc(S):
    S = set(S)
    def conn(X, start):
        st = [start]; seen = {start}
        while st:
            a = st.pop()
            for e in N4:
                b = (a[0] + e[0], a[1] + e[1])
                if b in X and b not in seen: seen.add(b); st.append(b)
        return seen
    if len(conn(S, next(iter(S)))) != len(S): return False
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)} - S
    return len(conn(box, (min(xs) - 1, min(ys) - 1))) == len(box)

def shift(S, t): return frozenset((q[0] + t[0], q[1] + t[1]) for q in S)

class Tile:
    __slots__ = ("C", "S", "cen2", "subs", "lap", "quad", "c")

def build(K):
    quads = enumerate_circles(K)
    tiles = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            t = Tile(); t.C = C; t.S = frozenset([(0, 0)]); t.cen2 = (1, 1); t.subs = []; t.lap = {}; t.c = 1
            return t
        return tiles[C]
    for C in sorted(quads, key=lambda C: C[0]):
        _, P1, P2, P3, v21, v32, v13 = quads[C]
        offs = []
        for P, v in ((P1, v32), (P2, v13), (P3, v21)):
            d = gs(v, gi(v))          # doubled offset of T^+ ; T^- has the negative
            offs.append((P, d)); offs.append((P, gk(-1, d)))
        # choose the doubled centroid p of T_0 so that every non-degenerate subtile sits at an integer shift
        p = None; subs = []
        for P, d in offs:
            t = get(P)
            if t is None: continue
            need = gs(t.cen2, d)
            if p is None: p = (need[0] % 2, need[1] % 2)
            assert ((p[0] - need[0]) % 2, (p[1] - need[1]) % 2) == (0, 0), ("prototile parity (Lemma 7.2)", C)
        S = set()
        for P, d in offs:
            t = get(P)
            if t is None:
                subs.append((P, None, ga(p, d))); continue
            sh = ((p[0] + d[0] - t.cen2[0]) // 2, (p[1] + d[1] - t.cen2[1]) // 2)
            subs.append((P, sh, None)); S |= shift(t.S, sh)
        # degenerate footprints must be vertices of the footprint (Def. 7.1: foot(T_i) in foot(T_0))
        fS = foot(S)
        for P, sh, pt in subs:
            if sh is None:
                assert pt[0] % 2 == 0 and pt[1] % 2 == 0 and (pt[0] // 2, pt[1] // 2) in fS, ("degenerate foot", C)
        T = Tile(); T.C = C; T.S = frozenset(S); T.cen2 = p; T.subs = subs; T.quad = quads[C]; T.c = C[0]
        tiles[C] = T
    return quads, tiles, get

def lattice_of(T):
    _, P1, P2, P3, v21, v32, v13 = T.quad
    v10 = gs(v13, gi(v21)); v20 = gs(v21, gi(v32)); v30 = gs(v32, gi(v13))
    return v10, v20, v30

def check_tile(T):
    c = T.c; S = T.S
    assert len(S) == c, ("area", T.C)
    assert is_disc(S), ("disc", T.C)
    # 90-degree rotation about the centroid p/2: square with lower-left q has doubled centre 2q+1;
    # rotated doubled centre r = p + i(2q + 1 - p)
    p = T.cen2
    rot = set()
    for q in S:
        z = (2 * q[0] + 1 - p[0], 2 * q[1] + 1 - p[1]); z = gi(z); z = (z[0] + p[0], z[1] + p[1])
        assert z[0] % 2 == 1 and z[1] % 2 == 1
        rot.add(((z[0] - 1) // 2, (z[1] - 1) // 2))
    assert rot == set(S), ("90 symmetry", T.C)
    v10, v20, v30 = lattice_of(T)
    assert ga(ga(v10, v20), v30) == (0, 0)
    det = v10[0] * v20[1] - v10[1] * v20[0]
    assert abs(det) == c, ("det", T.C)
    w = T.C[1]
    # A_C = (1/2) [[1/c + x1, x2], [x2, 1/c - x1]],  centre (x1, x2) = w / c
    A = [[Fr(1 + w[0], 2 * c), Fr(w[1], 2 * c)], [Fr(w[1], 2 * c), Fr(1 - w[0], 2 * c)]]
    def Av(v): return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])
    for v in (v10, v20):
        a = Av(v); assert a[0].denominator == 1 and a[1].denominator == 1, ("Lambda not in L_C", T.C)
    def red(x):
        # coordinates of x in basis (v10, v20), reduced mod 1, as exact fractions
        s = Fr(x[0] * v20[1] - x[1] * v20[0], det); t = Fr(v10[0] * x[1] - v10[1] * x[0], det)
        return (s - (s.numerator // s.denominator), t - (t.numerator // t.denominator))
    assert len({red(q) for q in S}) == c, ("not a tiling mod Lambda", T.C)
    # [L_C : Lambda] by brute force: representatives of Z^2 / Lambda are the squares of T (lower-left corners)
    extra = [q for q in S if q != min(S) and all(x.denominator == 1 for x in Av(gs(q, min(S))))]
    assert not extra, ("L_C strictly bigger than Lambda", T.C)
    return A, red

def lap_pattern(T, get):
    """Lemma 10.3 recursion on int T (vertex -> Lap). Also returns k(x)."""
    I = inner(T.S)
    sb = []
    for P, sh, pt in T.subs:
        if sh is None: continue
        t = get(P); St = shift(t.S, sh); fi = inner(St); sb.append((t, sh, fi, foot(St) - fi))
    lap = {}
    for x in I:
        k = sum(1 for (_, _, fi, bd) in sb if x in bd)
        if k >= 2:
            lap[x] = 3 - k - (1 if (2 * x[0], 2 * x[1]) == T.cen2 else 0)
        else:
            vals = {t.lap[(x[0] - sh[0], x[1] - sh[1])] for (t, sh, fi, bd) in sb if x in fi}
            assert len(vals) == 1, ("10.3 recursion ambiguous", T.C, x, vals, k)
            lap[x] = vals.pop()
    return lap

def odometer_lap(T, A, red):
    """integer g = ceil(q_A(x) + b.x) + psi(x mod Lambda), psi >= 0 minimal by toppling; returns Lap g on the
    torus as {class: value}, or None if no b in the c candidates stabilises."""
    c = T.c; v10, v20, _ = lattice_of(T)
    reps = sorted(T.S)        # one representative per class (squares' lower-left corners are a transversal)
    cls = {red(x): i for i, x in enumerate(reps)}
    def q(x): return (x[0] * (A[0][0] * x[0] + A[0][1] * x[1]) + x[1] * (A[1][0] * x[0] + A[1][1] * x[1])) / 2
    det = v10[0] * v20[1] - v10[1] * v20[0]
    # b0 with q(v) + b0.v = 0 for v = v10, v20 (then q(v) + b.v in Z on Lambda for b = b0 + u, u in Lambda^*)
    r1, r2 = -q(v10), -q(v20)
    b0 = (Fr(r1 * v20[1] - r2 * v10[1], det), Fr(v10[0] * r2 - v20[0] * r1, det))
    # Lambda^* / Z^2: u = alpha * dual1 + beta * dual2 with dual basis; c classes
    d1 = (Fr(v20[1], det), Fr(-v20[0], det)); d2 = (Fr(-v10[1], det), Fr(v10[0], det))
    seen_u = set(); us = []
    for a in range(c):
        for b in range(c):
            u = (a * d1[0] + b * d2[0], a * d1[1] + b * d2[1])
            key = (u[0] - (u[0].numerator // u[0].denominator), u[1] - (u[1].numerator // u[1].denominator))
            if key not in seen_u: seen_u.add(key); us.append(key)
            if len(us) == c: break
        if len(us) == c: break
    nbr = [[cls[red((x[0] + e[0], x[1] + e[1]))] for e in N4] for x in reps]
    for u in us:
        b = (b0[0] + u[0], b0[1] + u[1])
        def f(x):
            y = q(x) + b[0] * x[0] + b[1] * x[1]; return -((-y.numerator) // y.denominator)
        # Lap f is Lambda-periodic: check on reps and one translate
        s = [sum(f((x[0] + e[0], x[1] + e[1])) for e in N4) - 4 * f(x) for x in reps]
        x0 = reps[0]; y0 = ga(x0, v10)
        assert sum(f((y0[0] + e[0], y0[1] + e[1])) for e in N4) - 4 * f(y0) == s[0]
        psi = [0] * c; stack = [i for i in range(c) if s[i] >= 2]; it = 0; ok = True
        while stack:
            i = stack.pop()
            if s[i] < 2: continue
            s[i] -= 4; psi[i] += 1; it += 1
            for j in nbr[i]:
                s[j] += 1
                if s[j] >= 2: stack.append(j)
            if s[i] >= 2: stack.append(i)
            if it > 50 * c * c + 1000: ok = False; break
        if ok:
            assert max(s) <= 1 and sum(s) == 1
            return {red(x): s[i] for i, x in enumerate(reps)}
    return None

def dhar(region, lap, frozen=frozenset()):
    U = set(region); ch = True
    while ch:
        ch = False
        for y in list(U):
            if y in frozen: continue
            if sum((y[0] + e[0], y[1] + e[1]) in U for e in N4) < lap[y] + 3: U.discard(y); ch = True
    return U

def edge_sq(u, v):
    if u[0] == v[0]:
        y = min(u[1], v[1]); return (u[0] - 1, y), (u[0], y)
    x = min(u[0], v[0]); return (x, u[1] - 1), (x, u[1])

def subpieces(copy, get):
    C, t = copy
    T = get(C)
    return [(P, ga(t, sh)) for (P, sh, pt) in T.subs if sh is not None]

def placed(copy, get):
    C, t = copy; return shift(get(C).S, t)

def cluster_check(clu, lap, get, st, fails, Ctop, rho=None):
    Z = set(); D = set()
    for cp in clu:
        S = placed(cp, get); D |= S; Z |= inner(S)
    sub = list(dict.fromkeys(p for cp in clu for p in subpieces(cp, get)))
    sq = [placed(p, get) for p in sub]
    F = set().union(*(inner(S) for S in sq)) if sq else set()
    W = Z - F
    own = {}
    for i, S in enumerate(sq):
        for q in S: own.setdefault(q, set()).add(i)
    tag = (Ctop, clu[0], len(clu))
    if set(own) != D or not F <= Z: fails.append(("G1", tag)); return []
    def sep(u, v):
        a, b = edge_sq(u, v); return not (own.get(a, set()) & own.get(b, set()))
    # G2
    xs = [v[0] for v in Z]; ys = [v[1] for v in Z]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)} - Z
    s0 = (min(xs) - 1, min(ys) - 1); stk = [s0]; seen = {s0}
    while stk:
        a = stk.pop()
        for e in N4:
            b = (a[0] + e[0], a[1] + e[1])
            if b in box and b not in seen: seen.add(b); stk.append(b)
    if len(seen) != len(box): fails.append(("G2", tag))
    # G3
    for i, S in enumerate(sq):
        if foot(S) <= Z: fails.append(("G3", tag, sub[i])); break
    s = {}; adj = {}
    for y in W:
        nb = [(y[0] + e[0], y[1] + e[1]) for e in N4]
        sp = [z for z in nb if sep(y, z)]
        s[y] = len(sp); adj[y] = [z for z in sp if z in W]
    d = {y: 3 - s[y] - lap[y] for y in W}
    if W and max(d.values()) > 1: fails.append(("G4", tag))
    comp = {}; ncomp = 0; nE = sum(len(a) for a in adj.values()) // 2
    for y in W:
        if y in comp: continue
        comp[y] = ncomp; stk = [y]
        while stk:
            a = stk.pop()
            for b in adj[a]:
                if b not in comp: comp[b] = ncomp; stk.append(b)
        ncomp += 1
    dc = Counter(comp[y] for y in W if d[y] == 1)
    if dc and max(dc.values()) > 1: fails.append(("G5", tag, dict(dc)))
    if nE != len(W) - ncomp: fails.append(("Sigma not a forest", tag))
    if dhar(Z, lap, frozenset(F)) != F: fails.append(("W does not burn with F frozen", tag))
    st["clusters"] += 1
    st["deficit-1 points"] += sum(dc.values())
    if rho is not None and len(clu) == 1:
        # G5 anatomy for single tiles: rho = rotation by 180 degrees about the copy's centroid (doubled p)
        p = rho
        ones = [y for y in W if d[y] == 1]
        cv = (p[0] % 2 == 0 and p[1] % 2 == 0 and (p[0] // 2, p[1] // 2) in W)
        ce = False
        for y in W:
            for z in adj[y]:
                if (y[0] + z[0], y[1] + z[1]) == p: ce = True
        orb = {tuple(sorted([y, (p[0] - y[0], p[1] - y[1])])) for y in ones}
        st[f"single: #d1={len(ones)}, #rho-orbits={len(orb)}, centre in W={cv}, centre on Sigma edge={ce}"] += 1
        # is every deficit-1 point either the centre or paired by rho with a point in a different component?
        # local lemma (referee 8 sec. 6): the only multiply-owned squares form Q = T_1^+ cap T_1^-, and the
        # deficit-1 points of W are exactly the W-vertices of foot(Q) (overlap case) or at most the centre.
        multi = {q for q, ii in own.items() if len(ii) > 1}
        pairs = {tuple(sorted(ii)) for q, ii in own.items() if len(ii) > 1}
        if multi:
            if len(pairs) != 1: fails.append(("single: overlap not a single pair", tag))
            fQ = foot(multi)
            if set(ones) != (W & fQ): fails.append(("single: d=1 set != W cap foot(Q)", tag))
            if len(ones) != 2 or len(orb) != 1: fails.append(("single overlap: d=1 set not one rho-orbit of size 2", tag))
            if cv or ce: fails.append(("single overlap: centre in W or on a Sigma edge", tag))
            st["single overlap: local lemma and |X| = 2 verified"] += 1
        else:
            if any(2 * y[0] != p[0] or 2 * y[1] != p[1] for y in ones): fails.append(("single no-overlap: d=1 off centre", tag))
            st["single no-overlap: d=1 only at the centre"] += 1
        for y in ones:
            z = (p[0] - y[0], p[1] - y[1])
            if z != y and z in comp and comp[z] == comp[y]: fails.append(("rho pair in one component", tag))
    # groups: sub-pieces sharing a square
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for q, ii in own.items():
        ii = sorted(ii)
        for j in ii[1:]: par[find(j)] = find(ii[0])
    groups = {}
    for i in range(len(sub)): groups.setdefault(find(i), []).append(sub[i])
    out = []
    for g in groups.values():
        if all(p[0][0] <= 1 for p in g): continue
        if len({p[0] for p in g}) != 1: fails.append(("mixed group", tag)); continue
        st[f"group size {len(g) if len(g) < 4 else '4+'}"] += 1
        out.append(sorted(g))
    return out

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    KODO = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    quads, tiles, get = build(K)
    st = Counter(); fails = []
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]
        A, red = check_tile(T)
        T.lap = lap_pattern(T, get)
        # periodic pattern on the footprint, well defined mod Lambda, period sum 1
        fI = inner(T.S); bd = foot(T.S) - fI
        pat = {}
        for x in fI | bd:
            v = T.lap[x] if x in fI else 1
            r = red(x)
            if pat.setdefault(r, v) != v: fails.append(("pattern not well defined mod Lambda", C)); break
        if len(pat) != T.c or sum(pat.values()) != 1: fails.append(("pattern classes / period sum", C, len(pat), sum(pat.values())))
        st["circles"] += 1
        if T.c <= KODO:
            L = odometer_lap(T, A, red)
            if L is None: fails.append(("no odometer", C))
            else:
                v10, v20, _ = lattice_of(T)
                ok = False
                for t in sorted(T.S):
                    if all(L[red(ga(t, x))] == v for x, v in ((x, (T.lap[x] if x in fI else 1)) for x in fI | bd)):
                        ok = True; break
                if not ok: fails.append(("pattern != Lap(odometer) up to translation", C))
                else: st["odometer match"] += 1
        lapfull = dict(T.lap); lapfull.update({x: 1 for x in bd})
        if dhar(fI, lapfull): fails.append(("(R_T) burning fails", C))
        # cluster recursion
        clusters = [[(C, (0, 0))]]
        while clusters:
            nxt = []
            for clu in clusters:
                rho = None
                if len(clu) == 1:
                    cc, tt = clu[0]; p0 = get(cc).cen2; rho = (p0[0] + 2 * tt[0], p0[1] + 2 * tt[1])
                nxt += cluster_check(clu, lapfull, get, st, fails, C, rho=rho)
            clusters = nxt
    print(f"ref8_tiles.py: K={K}, odometer cross-check for c <= {KODO}")
    for k, v in sorted(st.items()): print(f"  {k}: {v}")
    fk = Counter(f[0] for f in fails)
    for k, v in fk.items(): print(f"  FAIL {k}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); print("    first:", f)
    print("RESULT:", "PASS" if not fails else "FAIL")
    sys.exit(1 if fails else 0)
