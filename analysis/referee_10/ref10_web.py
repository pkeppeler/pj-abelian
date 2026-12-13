"""Referee 10: independent test of Annals (LPS, arXiv 1309.3267v4) Lemma 10.2 ("web") and of the steps of the
proof of Lemma 10.3 that use it, on real tiles and a real integer odometer. Imports nothing from lines/L23.

Inputs taken from the project:
  analysis/referee_8/ref8_tiles.py: the Descartes forest (circles, parents, v(C_j,C_i) for parent pairs), the tiles
  of Def. 7.1 with their subtile placements, and the Lemma 10.3 recursion (used ONLY to locate T_0 inside the
  odometer; every Laplacian value tested below is computed from g itself).

Computed here, independently:
  g_C   : g = ceil(q_A(x) + b.x) + psi(x mod Lambda_C), psi the minimal toppling odometer on the torus Z^2/Lambda_C
          (abelian property: order-free). Lap g <= 1 by construction. We then require Lap g = the Lemma 10.3 pattern
          up to translation, and shift g so that T_0 sits at its canonical place.
  slopes: slope(h) = average over the squares of T(h) of the discrete gradient (Annals sec. 9, "Basic definitions").
  a     : a(C_i,C_0) = A_{C_0} v(C_i,C_0) (Annals eq. (5.x) e.ai0vi0), a(C_0,C_i) = -i a(C_i,C_0) (e.lattice.flip);
          for parent pairs a(C_k,C_j) = (w_k + w_j) / (2 v(C_k,C_j)) (e.lattice.matrix, w = c z).
  adjacency (sec. 9, verbatim): for h, h' on the same circle C_0 (c_0 > 1, proper quadruple):
     L: cent' - cent = +-v_{i0} and slope' - slope = +-a_{i0} (same sign), some i;
     R: cent' - cent = +-v_{0i} and slope' - slope = +-a_{0i};
  for h_i on a parent C_i of C_0 and h_0 on C_0:
     S (h_i subtile-lattice adjacent to h_0): cent_i - cent_0 = i^s (v_{i0}+v_{0i})/2, slope_i - slope_0 =
     (-i)^s (a_{i0}+a_{0i})/2, same s in {0,1,2,3}.
  For c = 1 the paper has no proper quadruple; we ALSO try the semi-proper base quadruple (v_i0 in {-1-i, 1, i}),
  reported separately as 'L1'/'R1' (definitions extended, not the paper's).

Lemma 10.2 (R/S half): if x in T(h1) n T(h2), Nbar(x) in T(h1) u T(h2) (vertex sets) then
  Lap h(x) = 0 if x in s_y, s_y not in T(h1) u T(h2) for some y; = 1 otherwise.
Three readings of "s_y not in T(h1) u T(h2)":
  V: some vertex of s_y is not in the union of the vertex sets (literal, sec. 9 identifies a tile with its vertex set);
  Q: s_y is not a square of T(h1) and not a square of T(h2);
  W: s_y is not contained in T(h1) and not contained in T(h2) (each as a vertex set).
Usage: python3 ref10_web.py K [DEPTH]   (DEPTH = -1: odometer, Def. 9.3 structure and Lemma 10.3 statement only)
"""
import sys, os
from fractions import Fraction as Fr
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'referee_8'))
import ref8_tiles as R8

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, b): return (a[0] - b[0], a[1] - b[1])
def gk(k, a): return (k * a[0], k * a[1])
I = (0, 1)
IP = [(1, 0), (0, 1), (-1, 0), (0, -1)]          # i^s
IM = [(1, 0), (0, -1), (-1, 0), (0, 1)]          # (-i)^s
def gdiv(p, v):
    n = v[0] * v[0] + v[1] * v[1]; q = gm(p, (v[0], -v[1]))
    return (Fr(q[0], n), Fr(q[1], n))

def Amat(C):
    c, w = C
    return ((Fr(1 + w[0], 2 * c), Fr(w[1], 2 * c)), (Fr(w[1], 2 * c), Fr(1 - w[0], 2 * c)))
def Av(A, v): return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])

# ---------------------------------------------------------------- odometer by toppling (own implementation)
class Odo:
    pass

def odometer(T, pattern):
    """returns g as a callable on Z^2 with T_0 at canonical position, or None."""
    c = T.c; A = Amat(T.C)
    v10, v20, _ = R8.lattice_of(T)
    det = v10[0] * v20[1] - v10[1] * v20[0]
    def coords(x):
        return (Fr(x[0] * v20[1] - x[1] * v20[0], det), Fr(v10[0] * x[1] - v10[1] * x[0], det))
    def key(x):
        s, t = coords(x); return (s - (s.numerator // s.denominator), t - (t.numerator // t.denominator))
    reps = sorted(T.S); cls = {key(x): i for i, x in enumerate(reps)}
    assert len(cls) == c
    def q(x): return (x[0] * (A[0][0] * x[0] + A[0][1] * x[1]) + x[1] * (A[1][0] * x[0] + A[1][1] * x[1])) / 2
    r1, r2 = -q(v10), -q(v20)
    b0 = (Fr(r1 * v20[1] - r2 * v10[1], det), Fr(v10[0] * r2 - v20[0] * r1, det))
    d1 = (Fr(v20[1], det), Fr(-v20[0], det)); d2 = (Fr(-v10[1], det), Fr(v10[0], det))
    us = {}
    for a in range(c):
        for b in range(c):
            u = (a * d1[0] + b * d2[0], a * d1[1] + b * d2[1])
            u = (u[0] - (u[0].numerator // u[0].denominator), u[1] - (u[1].numerator // u[1].denominator))
            us.setdefault(u, None)
            if len(us) == c: break
        if len(us) == c: break
    nbr = [[cls[key(ga(x, e))] for e in N4] for x in reps]
    for u in us:
        b = (b0[0] + u[0], b0[1] + u[1])
        def f(x, b=b):
            y = q(x) + b[0] * x[0] + b[1] * x[1]; return -((-y.numerator) // y.denominator)
        s = [sum(f(ga(x, e)) for e in N4) - 4 * f(x) for x in reps]
        psi = [0] * c; st = [i for i in range(c) if s[i] >= 2]; it = 0; ok = True
        while st:
            i = st.pop()
            if s[i] < 2: continue
            s[i] -= 4; psi[i] += 1; it += 1
            for j in nbr[i]:
                s[j] += 1
                if s[j] >= 2: st.append(j)
            if s[i] >= 2: st.append(i)
            if it > 50 * c * c + 1000: ok = False; break
        if not ok: continue
        # locate T_0: Lap g(x + t) = pattern(x) on foot(T_0)
        for t in reps:
            if all(s[cls[key(ga(x, t))]] == v for x, v in pattern.items()):
                memo = {}
                def g(x, t=t, f=f, psi=psi):
                    y = ga(x, t)
                    if y not in memo: memo[y] = f(y) + psi[cls[key(y)]]
                    return memo[y]
                return g
    return None

def lap(g, x): return sum(g(ga(x, e)) for e in N4) - 4 * g(x)

# ---------------------------------------------------------------- pieces
class Piece:
    __slots__ = ("C", "sh", "path", "S", "V", "cen2", "slope", "lvl", "cls")

def make_piece(C, sh, path, get, g):
    p = Piece(); p.C = C; p.sh = sh; p.path = path; p.lvl = len(path) - 1
    T = get(C); p.S = R8.shift(T.S, sh); p.V = R8.foot(p.S); p.cen2 = ga(T.cen2, gk(2, sh))
    sx = Fr(0); sy = Fr(0)
    for y in p.S:
        a, b, cc, d = g(y), g(ga(y, (1, 0))), g(ga(y, (0, 1))), g(ga(y, (1, 1)))
        sx += Fr(b - a + d - cc, 2); sy += Fr(cc - a + d - b, 2)
    p.slope = (sx / len(p.S), sy / len(p.S))
    return p

def subpieces(p, get, tiles):
    if p.C not in tiles: return []
    out = []
    for idx, (P, sh2, pt) in enumerate(tiles[p.C].subs):
        if sh2 is None: continue
        out.append((P, ga(p.sh, sh2), p.path + ((idx // 2 + 1, '+-'[idx % 2]),)))
    return out

# ---------------------------------------------------------------- vectors
def vectors(C, tiles):
    """list of (v_i0, a_i0, parent) for the circle C (c >= 1)."""
    if C[0] == 1:
        A = Amat(C); out = []
        for v in ((-1, -1), (1, 0), (0, 1)):
            a = Av(A, v); assert all(z.denominator == 1 for z in a); out.append((v, (int(a[0]), int(a[1])), None))
        return out
    T = tiles[C]; A = Amat(C)
    vs = R8.lattice_of(T); Ps = T.quad[1:4]; out = []
    for v, P in zip(vs, Ps):
        a = Av(A, v); assert all(z.denominator == 1 for z in a), ("a_i0 not integral", C)
        out.append((v, (int(a[0]), int(a[1])), P))
    return out

def eq2(diff2, z):  # diff2 = 2*(difference) as Fractions; z Gaussian integer
    return diff2[0] == z[0] and diff2[1] == z[1]

def classify(p, q, VEC):
    """adjacency types of the ordered/unordered pair, as a set of strings."""
    out = set()
    dc = gs(q.cen2, p.cen2)                     # 2*(cent q - cent p), integer
    ds = (2 * (q.slope[0] - p.slope[0]), 2 * (q.slope[1] - p.slope[1]))
    if p.C == q.C and p.C[0] >= 1:
        tag = '1' if p.C[0] == 1 else ''
        for v, a, P in VEC[p.C]:
            for sg in (1, -1):
                if dc == gk(2 * sg, v) and eq2(ds, gk(2 * sg, a)): out.add('L' + tag)
                v0 = gm(I, v); a0 = gm((0, -1), a)
                if dc == gk(2 * sg, v0) and eq2(ds, gk(2 * sg, a0)): out.add('R' + tag)
    for (h, h0) in ((p, q), (q, p)):     # h on parent C_i, h0 on C_0
        if h0.C[0] <= 1: continue
        for v, a, P in VEC[h0.C]:
            if P != h.C: continue
            vv = ga(v, gm(I, v)); aa = ga(a, gm((0, -1), a))
            dcc = gs(h.cen2, h0.cen2)
            dss = (2 * (h.slope[0] - h0.slope[0]), 2 * (h.slope[1] - h0.slope[1]))
            for s in range(4):
                if dcc == gm(IP[s], vv) and eq2(dss, gm(IM[s], aa)): out.add('S')
    return out

def sqs(x): return [x, gs(x, (1, 0)), gs(x, (1, 1)), gs(x, (0, 1))]   # NE, NW, SW, SE (lower-left corners)
def sqv(y): return [y, ga(y, (1, 0)), ga(y, (0, 1)), ga(y, (1, 1))]
def nbar(x): return [x] + [ga(x, e) for e in N4]

def preds(x, p, q):
    U = p.V | q.V
    V = any(any(z not in U for z in sqv(y)) for y in sqs(x))
    Q = any(y not in p.S and y not in q.S for y in sqs(x))
    W = any(not set(sqv(y)) <= p.V and not set(sqv(y)) <= q.V for y in sqs(x))
    return {'V': 0 if V else 1, 'Q': 0 if Q else 1, 'W': 0 if W else 1}, (not Q)

def kind(T):
    cs = sorted(P[0] for P in T.quad[1:4])
    if cs[0] == 0: return 'F'
    if cs[1] == 1: return 'D'
    return 'G'

def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    quads, tiles, get = R8.build(K)
    st = Counter(); ex = {}
    def note(k, e):
        st[k] += 1
        if k not in ex: ex[k] = e
    VEC = {}
    G = {}
    order = sorted(tiles, key=lambda C: (C[0], C[1]))
    for C in order:
        T = tiles[C]
        R8.check_tile(T)
        T.lap = R8.lap_pattern(T, get)
    # unit circles that occur
    units = {P for C in order for P in tiles[C].quad[1:4] if P[0] == 1}
    for U in units: VEC[U] = vectors(U, tiles)
    for C in order: VEC[C] = vectors(C, tiles)
    for C in order:
        T = tiles[C]; fI = R8.inner(T.S); fT = R8.foot(T.S)
        pattern = {x: (T.lap[x] if x in fI else 1) for x in fT}
        g = odometer(T, pattern)
        if g is None: note('FAIL no odometer matching the pattern', C); continue
        G[C] = g; st['odometer matches Lemma 10.3 pattern'] += 1
    # unit odometers: twist check (Def. 9.3 second bullet) is done on the pieces below
    for C in order:
        if C not in G: continue
        T = tiles[C]; g = G[C]; kd = kind(T)
        fI = R8.inner(T.S); fT = R8.foot(T.S); bd = fT - fI
        # ---------------- Def. 9.3 check: subodometers are translations of the parents' odometers, slope rule
        for idx, (P, sh2, pt) in enumerate(T.subs):
            if sh2 is None: continue
            S = R8.shift(get(P).S, sh2); V = R8.foot(S)
            if P[0] == 1:
                y = next(iter(S)); tw = g(y) + g(ga(y, (1, 1))) - g(ga(y, (1, 0))) - g(ga(y, (0, 1)))
                imz = P[1][1] // 2     # P = (1, 1+2z): Im z = Im(w)/2
                st['unit subodometer twist == Im(z)' if tw == imz else 'FAIL unit twist != Im(z)'] += 1
                if 2 * tw == imz: st['unit twist == Im(z)/2 (paper as printed)'] += 1
            elif P in G:
                gp = G[P]
                d = {z: g(ga(z, sh2)) - gp(z) for z in R8.foot(get(P).S)}
                z0 = min(d); a1 = d[ga(z0, (1, 0))] - d[z0] if ga(z0, (1, 0)) in d else None
                ok = True
                # affine with integer gradient: all edge differences constant per direction
                ex_ = set(); ey_ = set()
                for z in d:
                    if ga(z, (1, 0)) in d: ex_.add(d[ga(z, (1, 0))] - d[z])
                    if ga(z, (0, 1)) in d: ey_.add(d[ga(z, (0, 1))] - d[z])
                st['subodometer is a translation of parent odometer' if len(ex_) <= 1 and len(ey_) <= 1
                   else 'FAIL subodometer not a translation'] += 1
        # slope rule of Def. 9.3
        root = make_piece(C, (0, 0), ((0, '0'),), get, g)
        _, P1, P2, P3, v21, v32, v13 = T.quad
        par = {1: (P1, v32, P3, P2), 2: (P2, v13, P1, P3), 3: (P3, v21, P2, P1)}   # i: (C_i, v_kj, C_k, C_j)
        for idx, (P, sh2, pt) in enumerate(T.subs):
            if sh2 is None: continue
            i = idx // 2 + 1; sg = 1 if idx % 2 == 0 else -1
            Pi, vkj, Ck, Cj = par[i]
            if vkj == (0, 0): continue
            akj = gdiv(ga(Ck[1], Cj[1]), gk(2, vkj))
            if akj[0].denominator != 1 or akj[1].denominator != 1: note('FAIL a_kj not integral', C); continue
            akj = (int(akj[0]), int(akj[1]))
            pc = make_piece(P, sh2, (), get, g)
            want = gk(sg, ga(akj, gm(I, akj)))     # 2*(slope_i - slope_0) = +-(a_kj + i a_kj)
            got = (2 * (pc.slope[0] - root.slope[0]), 2 * (pc.slope[1] - root.slope[1]))
            st['Def 9.3 slope rule holds' if eq2(got, want) else 'FAIL Def 9.3 slope rule'] += 1
        if DEPTH < 0:
            # statement-only mode: Lap g = Lemma 10.3 pattern was required by odometer(); Lap <= 1 on the period
            st['Lap <= 1 on foot(T_0)' if all(lap(g, x) <= 1 for x in fT) else 'FAIL Lap > 1'] += 1
            st['circles'] += 1; continue
        # ---------------- pieces around T_0
        v10, v20, _ = R8.lattice_of(T)
        zone = set(fT) | {ga(x, e) for x in fT for e in N4}
        lvl0 = []
        for m in range(-2, 3):
            for n in range(-2, 3):
                lam = ga(gk(m, v10), gk(n, v20))
                S = R8.shift(T.S, lam)
                if R8.foot(S) & zone: lvl0.append((C, lam, ((m, n),)))
        pieces = []; frontier = lvl0
        for lev in range(DEPTH + 1):
            nxt = []
            for (P, sh, path) in frontier:
                pc = make_piece(P, sh, path, get, g)
                if not (pc.V & zone): continue
                pieces.append(pc)
                if lev < DEPTH: nxt += subpieces(pc, get, tiles)
            frontier = nxt
        at = defaultdict(list)
        for j, pc in enumerate(pieces):
            for z in pc.V:
                if z in fT: at[z].append(j)
        cent2 = T.cen2
        for x in fT:
            L = lap(g, x)
            st['Lap <= 1' if L <= 1 else 'FAIL Lap > 1'] += 1
            loc = 'bd' if x in bd else 'int'
            js = at[x]
            for a in range(len(js)):
                for b in range(a + 1, len(js)):
                    p, q = pieces[js[a]], pieces[js[b]]
                    U = p.V | q.V
                    if not all(z in U for z in nbar(x)): continue
                    typ = classify(p, q, VEC)
                    if not typ: st['covering pairs with no adjacency'] += 1; continue
                    pr, full = preds(x, p, q)
                    lv = f"lv{min(p.lvl, q.lvl)}{max(p.lvl, q.lvl)}"
                    for t in typ:
                        key0 = f"{t}_{loc}_{kd}"
                        st['tested ' + key0] += 1
                        if t in ('L', 'L1'):
                            if L != 1: note('FAIL10.2-L ' + key0, (C, x, p.path, q.path, L))
                            continue
                        for rd in 'VQW':
                            if pr[rd] != L:
                                note(f'FAIL10.2[{rd}] {key0}', (C, x, p.C, p.path, q.C, q.path, 'pred', pr[rd], 'Lap', L))
                                if rd == 'Q' and loc == 'int' and kd == 'G': note('FAIL10.2[Q] int-G by level ' + lv, (C, x))
                        # Lemma 10.2*: pair covering all four squares at x => Lap = 1
                        if full and L != 1: note('FAIL10.2* ' + key0, (C, x, p.path, q.path, L))
                        if full: st['10.2* tested'] += 1
        # ---------------- proof of Lemma 10.3 (level-1 subtiles of T_0)
        subs = [pc for pc in pieces if len(pc.path) == 2 and pc.path[0] == (0, 0)]
        big = max(T.quad[1:4], key=lambda P: P[0])
        bigi = [i for i, P in enumerate(T.quad[1:4], 1) if P == big]
        def lab(pc): return pc.path[1]
        # pairwise claims (Lemma 9.10 / 10.3): intersecting pairs
        for a in range(len(subs)):
            for b in range(a + 1, len(subs)):
                p, q = subs[a], subs[b]
                if not (p.V & q.V): continue
                (i, si), (j, sj) = lab(p), lab(q)
                typ = classify(p, q, VEC)
                if i != j and si != sj: k_ = 'opp-sign i!=j'
                elif i != j: k_ = 'same-sign i!=j'
                else: k_ = 'same index'
                st[f'level-1 intersecting {k_}: ' + ('S' if 'S' in typ else ('/'.join(sorted(typ)) or 'none'))] += 1
                if k_ == 'opp-sign i!=j' and 'S' not in typ:
                    par_ = (p.C in tiles and q.C in tiles[p.C].quad[1:4]) or (q.C in tiles and p.C in tiles[q.C].quad[1:4])
                    note(('FAIL opp-sign pair not S (parent/child pair, ' if par_ else 'opp-sign pair not S (neither circle a parent of the other, ') + kd + ')',
                         (C, lab(p), p.C, lab(q), q.C))
        for x in fI:
            kk = [pc for pc in subs if x in pc.V and not all(y in pc.S for y in sqs(x))]
            k = len(kk)
            if k < 2: continue
            L = lap(g, x); iscen = (2 * x[0], 2 * x[1]) == cent2
            want = 3 - k - (1 if iscen else 0)
            st['10.3 statement holds' if L == want else 'FAIL 10.3 statement'] += 1
            if kd != 'G': continue
            covering = []
            for a in range(len(kk)):
                for b in range(a + 1, len(kk)):
                    p, q = kk[a], kk[b]; U = p.V | q.V
                    if all(z in U for z in nbar(x)): covering.append((p, q, classify(p, q, VEC)))
            if k == 3:
                st['(b) k=3 points (general)'] += 1
                if not any('S' in t for _, _, t in covering):
                    note('(b) k=3 point with no S-adjacent covering pair', (C, x, [lab(p) for p in kk],
                         [(lab(p), lab(q), sorted(t)) for p, q, t in covering]))
            if k == 2 and not iscen:
                p, q = kk
                (i, si), (j, sj) = lab(p), lab(q)
                if i == j:
                    st['(c) k=2 on dT1+ n dT1- (general)'] += 1
                    # double decomposition: level-2 pieces inside T_1^+ and T_1^-
                    l2 = [pc for pc in pieces if len(pc.path) == 3 and pc.path[0] == (0, 0) and pc.path[1][0] == i
                          and x in pc.V]
                    good = False; anyRS = False; cov = []
                    for a in range(len(l2)):
                        for b in range(a + 1, len(l2)):
                            u, w = l2[a], l2[b]; U = u.V | w.V
                            if not all(z in U for z in nbar(x)): continue
                            t = classify(u, w, VEC); pr, full = preds(x, u, w)
                            cov.append((u.path[1:], w.path[1:], sorted(t), full))
                            if t & {'R', 'S'}:
                                anyRS = True
                                if full: good = True
                    if not anyRS: note('(c) no R/S covering pair among double-decomposition pieces', (C, x, cov))
                    if not good: note('(c) no R/S covering pair that covers all four squares', (C, x, cov))
                elif si == sj:
                    st['(a) k=2 same-sign i!=j (general)'] += 1
                    t = classify(p, q, VEC)
                    if 'S' not in t: note('(a) k=2 same-sign pair not S-adjacent', (C, x, lab(p), lab(q), sorted(t)))
                else:
                    st['(a) k=2 opp-sign (general)'] += 1
                    t = classify(p, q, VEC)
                    if 'S' not in t: note('FAIL k=2 opp-sign pair not S-adjacent', (C, x, lab(p), lab(q)))
        st['circles'] += 1
    print(f"ref10_web.py K={K} depth={DEPTH}")
    for k in sorted(st): print(f"  {k}: {st[k]}")
    print("first examples:")
    for k in sorted(ex): print(f"  {k}:\n      {ex[k]}")

if __name__ == '__main__':
    main()
