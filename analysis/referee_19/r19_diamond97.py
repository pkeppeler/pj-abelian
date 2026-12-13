"""Referee 19, item REPORT 9.7 (Diamond: Lemma 4.5, Lemma 4.6, sec. 4 = Def. 9.3), and item 5 (SHAPE for 11.15).
Independent of lines/.

Frame: Annals sec. 4.3, T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k}, g_k = |x1|(|x1|-1)/2 - floor((x1-x2)^2/4),
quadruple (C_k; C1 = (1,1+2i), C2 = (1,1), C3 = C_{k-1}) (Prop. 5.5).
SYM (sympy, symbol k):
  S1  Prop. 5.5's (v_i0, a_i0) satisfy Lemma 5.1(d) for the actual circles; the parent-pair vectors solved from
      (a),(b) satisfy (d) and the chirality relation (e).
  S2  Lemma 4.5's rules are a consistent cocycle: a_i . v_j = a_j . v_i (A_k symmetric) and the composition of the
      three rules (v1 + v2 + v3 = 0) is the identity (constant term 0); a_i = A_k v_i.
  S4  Lemma 4.5 for ALL k: the overlaps T_k n (T_k - v) (three generators) are explicit families (derived by hand,
      and checked numerically to equal the computed overlaps for k <= KL); the rule holds on each family as a
      polynomial identity in (j, k). With S2 and the fact that only the six generator translates of T_k meet T_k,
      this is Lemma 4.5 (well-defined extension), without the signature enumeration.
  S3  Def. 9.3 targets +-(v_kj - i v_kj)/2 and the six pieces (centroid, slope), with the piece -> label map checked
      to be a BIJECTION onto {T_1^+-, T_2^+-, T_3^+-}.
NUM:
  N1  (k <= KU) UNION: the squares of T_k are exactly the union of the squares of the six pieces (T_{k-1},
      T_{k-1} + (0,2), and the unit squares at (k-1,k), (-k,k-1), (k-1,k-1), (-k,k)); only T_3^+ and T_3^- share
      squares. [Also proved by hand in referee_19.md.] T_k is the L1-ball of squares |c - (0,k)|_1 <= k.
  N2  (k <= KN) g_k on the pieces: g_k = g_{k-1} on T_{k-1}; g_k = g_{k-1}(. - (0,2)) + x1 - x2 + 1 on T_{k-1}+(0,2);
      unit squares have mixed difference 1 at (k-1,k), (-k,k-1) and 0 at (k-1,k-1), (-k,k) (= Im z of (1,1+2i), (1,1));
      measured centroid and slope of every piece and of T_k equal the Def. 9.3 targets from the numeric vectors.
  N3  k = 1: the units tile T_1 = [-1,1]x[0,2] and the line footprints (0,0), (0,2) lie in T_1 (Def. 9.3 holds
      directly with c3 = 0); g_1 on T_1 is a translation of Lemma 4.1's g_{1,2} on [0,2]^2 (integer affine difference).
  N4  (k <= KL) my own extension of g_k by Lemma 4.5's rules on a window: consistent; Lemma 4.6's three clauses
      (periodic; Lap = 1 on T_k \\ T_k'; Lap = (-1)^(x1+x2) - [x1 = 0] on T_k').
  N5  (k <= KF) my own sec. 5 forest: chain x quadruples (C_k; (1,1+2i), (1,1), C_{k-1}) exist in that (clockwise)
      order with Prop. 5.5's data up to one common sign; chain y = rho(chain x) (rho: z -> 2+2i-z) has, in the
      rho-image labels, v' = eps i v and a' = eps i (a - (1+i) conj v).
  N6  (k <= KF) SHAPE: the Def. 7.1 prototile built recursively from the REAL v-data of each chain (my forest) is the
      L1-ball of squares of radius k about a vertex, in both chains.
Usage: python3 r19_diamond97.py KU KN KL KF
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
import r19_forest as F

I = sp.I
results = []
def rec(name, ok, info=""):
    results.append(ok); print("%-5s %s %s" % (name, "PASS" if ok else "FAIL", info))

def sym():
    k = sp.symbols('k', positive=True)
    z = lambda e: sp.simplify(sp.expand(e)) == 0
    c0, w0 = 2 * k * (k + 1), 2 * k ** 2 - 1 + 2 * k * (k + 1) * I
    C = {1: (1, 1 + 2 * I), 2: (1, 1), 3: (2 * (k - 1) * k, 2 * (k - 1) ** 2 - 1 + 2 * (k - 1) * k * I)}
    v = {1: k + 1 + k * I, 2: -k - 1 + k * I, 3: -2 * k * I}
    a = {1: k + I, 2: -k * I, 3: -k + (k - 1) * I}
    ok = all(z(v[i] ** 2 - (c0 * C[i][1] - C[i][0] * w0)) and z(2 * v[i] * a[i] - (C[i][1] + w0)) for i in (1, 2, 3))
    v21, v32, v13, a21, a32, a13 = sp.symbols('v21 v32 v13 a21 a32 a13')
    sv = sp.solve([v[1] - (v13 - I * v21), v[2] - (v21 - I * v32), v21 + v32 + v13], [v21, v32, v13], dict=True)
    sa = sp.solve([a[1] - (a13 + I * a21), a[2] - (a21 + I * a32), a21 + a32 + a13], [a21, a32, a13], dict=True)
    assert len(sv) == 1 and len(sa) == 1
    sv, sa = sv[0], sa[0]
    V = {(2, 1): sv[v21], (3, 2): sv[v32], (1, 3): sv[v13]}; A = {(2, 1): sa[a21], (3, 2): sa[a32], (1, 3): sa[a13]}
    ok3 = z(V[(3, 2)] - I * V[(1, 3)] - v[3]) and z(A[(3, 2)] + I * A[(1, 3)] - a[3])
    okd = all(z(V[(i, j)] ** 2 - (C[j][0] * C[i][1] - C[i][0] * C[j][1])) and z(2 * V[(i, j)] * A[(i, j)] - (C[i][1] + C[j][1]))
              for (i, j) in V)
    cj = sp.conjugate
    oke = z(cj(V[(1, 3)]) * V[(2, 1)] + V[(1, 3)] * cj(V[(2, 1)]) + 2 * C[1][0]) and \
          z(cj(V[(2, 1)]) * V[(3, 2)] + V[(2, 1)] * cj(V[(3, 2)]) + 2 * C[2][0]) and \
          z(cj(V[(3, 2)]) * V[(1, 3)] + V[(3, 2)] * cj(V[(1, 3)]) + 2 * C[3][0])
    rec("S1", ok and ok3 and okd and oke, "Prop 5.5 vs Lemma 5.1(d): %s; third (b) %s; parent (d) %s; (e) %s; v21 = %s, v32 = %s, v13 = %s"
        % (ok, ok3, okd, oke, sp.simplify(V[(2, 1)]), sp.simplify(V[(3, 2)]), sp.simplify(V[(1, 3)])))
    # S2 cocycle of Lemma 4.5 (vectors as pairs)
    G = [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) / 2), ((-k - 1, k), (0, -k), -k * (k + 1) / 2)]
    dot = lambda x, y: x[0] * y[0] + x[1] * y[1]
    sym_ok = all(z(dot(G[i][1], G[j][0]) - dot(G[j][1], G[i][0])) for i in range(3) for j in range(3))
    comp = G[0][2] + G[1][2] + G[2][2] + dot(G[1][1], G[0][0]) + dot(G[2][1], (G[0][0][0] + G[1][0][0], G[0][0][1] + G[1][0][1]))
    Ak = sp.Matrix([[k / (k + 1), 1], [1, (1 - k) / k]]) / 2
    av = all(z((Ak * sp.Matrix(G[i][0]))[t] - G[i][1][t]) for i in range(3) for t in range(2))
    # also b = g(v) - consistency with the quadratic: b_i = q(v_i) + (A11 v1 + A22 v2)/2 - type relation is not needed
    rec("S2", sym_ok and z(comp) and av, "a_i.v_j symmetric %s; composition constant %s; a_i = A_k v_i %s" % (sym_ok, sp.simplify(comp), av))
    # S3 pieces and targets (bijection)
    req = {}
    for i, (Vv, Aa) in {1: (V[(3, 2)], A[(3, 2)]), 2: (V[(1, 3)], A[(1, 3)]), 3: (V[(2, 1)], A[(2, 1)])}.items():
        for sg in (1, -1):
            req[(i, sg)] = (sg * (Vv - I * Vv) / 2, sg * (Aa + I * Aa) / 2)
    cent0 = k * I; sig0 = k * (1 - I) / 2
    def unit(a_, b_, apos):
        t = a_ - b_; fp = a_ if apos else a_ + 1
        return ((a_ + sp.Rational(1, 2)) + (b_ + sp.Rational(1, 2)) * I, (fp - t / 2) + (t / 2) * I)
    pieces = {"T_{k-1}": ((k - 1) * I, (k - 1) * (1 - I) / 2, 3), "T_{k-1}+(0,2)": ((k + 1) * I, (k + 1) * (1 - I) / 2, 3),
              "u(k-1,k)": unit(k - 1, k, True) + (1,), "u(-k,k-1)": unit(-k, k - 1, False) + (1,),
              "u(k-1,k-1)": unit(k - 1, k - 1, True) + (2,), "u(-k,k)": unit(-k, k, False) + (2,)}
    labs = {}
    for nm, (ce, sl, i) in pieces.items():
        d = (ce - cent0, sl - sig0)
        labs[nm] = [lab for lab, t in req.items() if lab[0] == i and z(d[0] - t[0]) and z(d[1] - t[1])]
    L = [h[0] for h in labs.values() if len(h) == 1]
    rec("S3", len(L) == 6 and len(set(L)) == 6, "pieces -> labels (bijective): " +
        ", ".join("%s=T_%d^%s" % (n, h[0][0], "+" if h[0][1] > 0 else "-") for n, h in labs.items() if h))

def lemma45_families():
    """S4: T_k n (T_k - v) for the three generators, derived by hand (referee_19.md sec. 3.2):
       G1 v = (0,-2k): x = (e, 2k), e in {-1, 0, 1};
       G2 v = (k+1,k): x = (-j, j), 1 <= j <= k, and (-1-j, j), 0 <= j <= k-1;
       G3 v = (-k-1,k): x = (j, j), 1 <= j <= k, and (j+1, j), 0 <= j <= k-1.
    On each family the signs of x1 and of the first coordinate of x + v are fixed and t = x1 - x2 has a fixed parity,
    so floor(t^2/4) = (t^2 - [t odd])/4 is a polynomial: the rule g(x+v) = g(x) + a.x + b is checked as a polynomial
    identity in (j, k). Numerically: the overlap sets are exactly these families, k = 1..KO."""
    k, j = sp.symbols('k j', integer=True)
    def g(x1, x2, s1, todd):
        a1 = x1 if s1 >= 0 else -x1
        t = x1 - x2
        return sp.Rational(1, 2) * a1 * (a1 - 1) - (t ** 2 - todd) / 4
    G = {1: ((0, -2 * k), (-k, k - 1), -k * (k - 2)), 2: ((k + 1, k), (k, 1), k * (k + 1) / 2), 3: ((-k - 1, k), (0, -k), -k * (k + 1) / 2)}
    fams = []   # (gen, x(j), sign x1, t odd at x, sign of (x+v)_1, t odd at x+v)
    for e in (-1, 0, 1):
        fams.append((1, (e, 2 * k), e, e % 2, e, e % 2))
    fams += [(2, (-j, j), -1, 0, 1, 1), (2, (-1 - j, j), -1, 1, 1, 0), (3, (j, j), 1, 0, -1, 1), (3, (j + 1, j), 1, 1, -1, 0)]
    ok = True
    for (gi, x, s1, t1, s2, t2) in fams:
        v, a, b = G[gi]
        y = (x[0] + v[0], x[1] + v[1])
        e = g(y[0], y[1], s2, t2) - g(x[0], x[1], s1, t1) - a[0] * x[0] - a[1] * x[1] - b
        ok &= sp.expand(e) == 0
    return ok

def lemma45_sets(KO):
    bad = 0
    for kk in range(1, KO + 1):
        T = {(a, b) for a in range(-kk - 1, kk + 2) for b in range(-2, 2 * kk + 3) if inT((a, b), kk)}
        for gi, v in ((1, (0, -2 * kk)), (2, (kk + 1, kk)), (3, (-kk - 1, kk))):
            ov = {x for x in T if (x[0] + v[0], x[1] + v[1]) in T}
            if gi == 1: fam = {(e, 2 * kk) for e in (-1, 0, 1)}
            elif gi == 2: fam = {(-j, j) for j in range(1, kk + 1)} | {(-1 - j, j) for j in range(0, kk)}
            else: fam = {(j, j) for j in range(1, kk + 1)} | {(j + 1, j) for j in range(0, kk)}
            bad += ov != fam
    return bad

def inT(x, k): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
def inT0(x, k): return abs(x[0]) + abs(x[1] - k) <= k - 1
def gk(x): return abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4
def squares_of(pred, k, box):
    return {(a, b) for a in range(box[0], box[1]) for b in range(box[2], box[3])
            if all(pred((a + dx, b + dy)) for dx in (0, 1) for dy in (0, 1))}

def n1(KU):
    bad = 0
    for k in range(2, KU + 1):
        box = (-k - 2, k + 2, -3, 2 * k + 3)
        Sk = squares_of(lambda x: inT(x, k), k, box)
        ball = {(a, b) for a in range(box[0], box[1]) for b in range(box[2], box[3]) if abs(2 * a + 1) + abs(2 * b + 1 - 2 * k) <= 2 * k}
        P = {"T3-": squares_of(lambda x: inT(x, k - 1), k, box),
             "T3+": squares_of(lambda x: inT((x[0], x[1] - 2), k - 1), k, box),
             "u1": {(k - 1, k)}, "u2": {(-k, k - 1)}, "u3": {(k - 1, k - 1)}, "u4": {(-k, k)}}
        own = {}
        for nm, S in P.items():
            for s in S: own.setdefault(s, []).append(nm)
        ok = Sk == ball and set(own) == Sk and all(len(L) == 1 or sorted(L) == ["T3+", "T3-"] for L in own.values())
        ok &= len(Sk) == 2 * k * (k + 1)
        bad += not ok
    rec("N1", not bad, "UNION: T_k squares = L1-ball = union of the six pieces, overlap only T3+/T3-, |T_k| = 2k(k+1): k = 2..%d, %d bad" % (KU, bad))

def slope_cent(g, S):
    sx = sum(g((a + 1, b)) - g((a, b)) + g((a + 1, b + 1)) - g((a, b + 1)) for a, b in S)
    sy = sum(g((a, b + 1)) - g((a, b)) + g((a + 1, b + 1)) - g((a + 1, b)) for a, b in S)
    V = {(a + dx, b + dy) for a, b in S for dx in (0, 1) for dy in (0, 1)}
    # centroid of the real footprint = mean of square centres (unit squares)
    cx = Fr(sum(2 * a + 1 for a, b in S), 2 * len(S)); cy = Fr(sum(2 * b + 1 for a, b in S), 2 * len(S))
    return (Fr(sx, 2 * len(S)), Fr(sy, 2 * len(S))), (cx, cy)

def vectors_num(k):
    v = {1: complex(k + 1, k), 2: complex(-k - 1, k), 3: complex(0, -2 * k)}
    a = {1: complex(k, 1), 2: complex(0, -k), 3: complex(-k, k - 1)}
    import numpy as np
    V = np.linalg.solve(np.array([[-1j, 0, 1], [1, -1j, 0], [1, 1, 1]]), np.array([v[1], v[2], 0]))
    A = np.linalg.solve(np.array([[1j, 0, 1], [1, 1j, 0], [1, 1, 1]]), np.array([a[1], a[2], 0]))
    return {1: (V[1], A[1]), 2: (V[2], A[2]), 3: (V[0], A[0])}   # slot i uses (v32, v13, v21)

def n2(KN):
    bad = 0
    for k in range(2, KN + 1):
        box = (-k - 2, k + 2, -3, 2 * k + 3)
        ok = True
        # piece equalities on vertex sets
        for x in [(a, b) for a in range(box[0], box[1] + 1) for b in range(box[2], box[3] + 1)]:
            if inT(x, k - 1): ok &= inT(x, k)   # T_{k-1} in T_k; there g_k = g_{k-1} literally (same closed form)
            y = (x[0], x[1] - 2)
            if inT(y, k - 1): ok &= inT(x, k) and gk(x) == gk(y) + x[0] - x[1] + 1
        md = lambda a, b: gk((a + 1, b + 1)) - gk((a + 1, b)) - gk((a, b + 1)) + gk((a, b))
        ok &= md(k - 1, k) == 1 and md(-k, k - 1) == 1 and md(k - 1, k - 1) == 0 and md(-k, k) == 0
        off = vectors_num(k)
        Sk = squares_of(lambda x: inT(x, k), k, box)
        sl0, c0 = slope_cent(gk, Sk)
        ok &= sl0 == (Fr(k, 2), Fr(-k, 2)) and c0 == (0, k)
        P = {"T3-": (squares_of(lambda x: inT(x, k - 1), k, box), 3), "T3+": (squares_of(lambda x: inT((x[0], x[1] - 2), k - 1), k, box), 3),
             "u1": ({(k - 1, k)}, 1), "u2": ({(-k, k - 1)}, 1), "u3": ({(k - 1, k - 1)}, 2), "u4": ({(-k, k)}, 2)}
        labs = []
        for nm, (S, i) in P.items():
            sl, ce = slope_cent(gk, S)
            d = (complex(ce[0] - c0[0], ce[1] - c0[1]), complex(sl[0] - sl0[0], sl[1] - sl0[1]))
            hit = [sg for sg in (1, -1) if abs(d[0] - sg * (off[i][0] - 1j * off[i][0]) / 2) < 1e-9 and
                   abs(d[1] - sg * (off[i][1] + 1j * off[i][1]) / 2) < 1e-9]
            if len(hit) == 1: labs.append((i, hit[0]))
        ok &= len(set(labs)) == 6
        bad += not ok
    rec("N2", not bad, "piece restrictions, unit mixed differences, measured centroid/slope = Def 9.3 targets (bijective): k = 2..%d, %d bad" % (KN, bad))

def n3():
    S1 = squares_of(lambda x: inT(x, 1), 1, (-3, 3, -3, 4))
    ok = S1 == {(0, 1), (-1, 0), (0, 0), (-1, 1)} and inT((0, 0), 1) and inT((0, 2), 1)
    off = vectors_num(1)
    # line pieces T_3^+-: footprint cent0 +- (v21 - i v21)/2 with cent0 = (0,1)
    feet = sorted((round((sg * (off[3][0] - 1j * off[3][0]) / 2).real), 1 + round((sg * (off[3][0] - 1j * off[3][0]) / 2).imag)) for sg in (1, -1))
    ok &= feet == [(0, 0), (0, 2)]
    # translation to Lemma 4.1's g_{1,2} on [0,2]^2: g_{1,2}(y) = ceil(y1 y2 / 2) (outer two layers = all of [0,2]^2)
    diff = {(x1, x2): gk((x1, x2)) - (-((-(x1 + 1) * x2) // 2)) for x1 in (-1, 0, 1) for x2 in (0, 1, 2)}
    # affine a.x + b with integer a, b ?
    b = diff[(0, 0)]; a1 = diff[(1, 0)] - b; a2 = diff[(0, 1)] - b
    ok_aff = all(diff[x] == a1 * x[0] + a2 * x[1] + b for x in diff)
    rec("N3", ok and ok_aff, "k = 1: units tile T_1, line feet %s in T_1; g_1 - g_{1,2}(. + (1,0)) = %d x1 + %d x2 + %d (integer affine: %s)" % (feet, a1, a2, b, ok_aff))

def n4(KL):
    bad = 0
    for k in range(1, KL + 1):
        Tk = [(a, b) for a in range(-k - 1, k + 2) for b in range(-2, 2 * k + 3) if inT((a, b), k)]
        gens = [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) // 2), ((-k - 1, k), (0, -k), -(k * (k + 1) // 2))]
        gens += [((-v[0], -v[1]), (-a[0], -a[1]), a[0] * v[0] + a[1] * v[1] - b) for (v, a, b) in gens]
        # g(x + v) = g(x) + a.x + b ; extend from T_k over translates by lattice combinations n1 v1 + n2 v2, |n| <= 2
        g = {}; ok = True
        for x in Tk: g[x] = gk(x)
        frontier = list(Tk)
        for _ in range(3):
            new = []
            for x in frontier:
                for (v, a, b) in gens:
                    y = (x[0] + v[0], x[1] + v[1]); val = g[x] + a[0] * x[0] + a[1] * x[1] + b
                    if y in g:
                        ok &= g[y] == val
                    else:
                        g[y] = val; new.append(y)
            frontier = new
        lap = lambda x: g[(x[0] + 1, x[1])] + g[(x[0] - 1, x[1])] + g[(x[0], x[1] + 1)] + g[(x[0], x[1] - 1)] - 4 * g[x]
        for x in Tk:
            L = lap(x)
            exp = ((-1) ** ((x[0] + x[1]) % 2) - (1 if x[0] == 0 else 0)) if inT0(x, k) else 1
            ok &= L == exp
            for v in ((0, 2 * k), (k + 1, k)):
                ok &= lap((x[0] + v[0], x[1] + v[1])) == L
        bad += not ok
    rec("N4", not bad, "own extension by Lemma 4.5's rules consistent; Lemma 4.6 (periodic, boundary = 1, interior formula): k = 1..%d, %d bad" % (KL, bad))

def chains(KF):
    cmax = 2 * KF * (KF + 1)
    Q = F.forest(cmax)
    rh = lambda C: (C[0], (2 * C[0] - C[1][0], 2 * C[0] - C[1][1])) if C[0] else (0, (-C[1][0], -C[1][1]))
    U1 = (1, (1, 2)); U2 = (1, (1, 0))
    D = lambda k: (2 * k * (k + 1), (2 * k * k - 1, 2 * k * (k + 1))) if k >= 1 else (0, (-1, 0))
    bad = 0; badr = 0; signs = {}; rs = {}; data = {"x": {}, "y": {}}
    for k in range(1, KF + 1):
        key = D(k)
        qq = F.rotate_to(Q[key], [U1, U2, D(k - 1)]) if key in Q else None
        if qq is None: bad += 1; print("  chain x order/missing", k); continue
        vv, aa = F.vi0(qq)
        ev = (complex(k + 1, k), complex(-k - 1, k), complex(0, -2 * k)); ea = (complex(k, 1), complex(0, -k), complex(-k, k - 1))
        hit = [s for s in (1, -1) if all(abs(x - s * y) < 1e-9 for x, y in zip(vv + aa, ev + ea))]
        if not hit: bad += 1; print("  chain x data", k); continue
        signs[hit[0]] = signs.get(hit[0], 0) + 1
        data["x"][k] = qq
        rkey = rh(key)
        rq = F.rotate_to(Q[rkey], [rh(U1), rh(U2), rh(D(k - 1))]) if rkey in Q else None
        if rq is None: badr += 1; print("  chain y order/missing", k); continue
        rv, ra = F.vi0(rq)
        hit = [s for s in (1j, -1j) if all(abs(x - s * y) < 1e-9 for x, y in zip(rv, vv)) and
               all(abs(x - s * (y - (1 + 1j) * w.conjugate())) < 1e-9 for x, y, w in zip(ra, aa, vv))]
        if not hit: badr += 1; print("  chain y data", k); continue
        rs[str(hit[0])] = rs.get(str(hit[0]), 0) + 1
        data["y"][k] = rq
    rec("N5", not bad and not badr, "own forest: chain x = Prop 5.5 in clockwise order, k = 1..%d (%d bad, common sign %s); "
        "chain y = rho-image: v' = eps i v, a' = eps i (a - (1+i) conj v) (%d bad, eps i %s)" % (KF, bad, signs, badr, rs))
    return data

def shape(data, KF):
    """Def. 7.1 prototiles from the real v-data; doubled coordinates; squares by lower-left corner relative to cent."""
    bad = 0
    for ch in ("x", "y"):
        tile = {0: None}   # tile[k] = set of squares (lower-left), with centroid at the origin (doubled: 0)
        for k in range(1, KF + 1):
            q = data[ch][k]
            v21, v32, v13 = q[2]
            sq = set(); ok = True
            for (vv, kind) in ((v32, "unit"), (v13, "unit"), (v21, "par")):
                for sg in (1, -1):
                    off = sg * (vv - 1j * vv) / 2          # centroid offset of the piece
                    if kind == "unit":
                        llx, lly = off.real - 0.5, off.imag - 0.5
                        ok &= abs(llx - round(llx)) < 1e-9 and abs(lly - round(lly)) < 1e-9
                        sq.add((round(llx), round(lly)))
                    elif tile[k - 1] is not None:
                        ok &= abs(off.real - round(off.real)) < 1e-9 and abs(off.imag - round(off.imag)) < 1e-9
                        sq |= {(a + round(off.real), b + round(off.imag)) for (a, b) in tile[k - 1]}
                    else:  # line: degenerate, footprint must be a vertex of the tile (checked below)
                        pass
            ball = {(a, b) for a in range(-k - 1, k + 1) for b in range(-k - 1, k + 1) if abs(2 * a + 1) + abs(2 * b + 1) <= 2 * k}
            ok &= sq == ball
            if k == 1:
                for sg in (1, -1):
                    off = sg * (v21 - 1j * v21) / 2
                    ok &= abs(off.real) + abs(off.imag) <= 1 + 1e-9 and abs(off.real - round(off.real)) < 1e-9
            tile[k] = sq
            bad += not ok
    rec("N6", not bad, "SHAPE: Def 7.1 prototile from real data = L1-ball of radius k about a vertex, both chains, k = 1..%d: %d bad" % (KF, bad))

if __name__ == "__main__":
    KU, KN, KL, KF = map(int, sys.argv[1:5])
    sym()
    rec("S4", lemma45_families() and not lemma45_sets(KL), "Lemma 4.5 for all k: overlap families (by hand) satisfy the rules "
        "identically in (j, k); the overlap sets equal the families for k = 1..%d" % KL)
    n1(KU); n2(KN); n3(); n4(KL)
    d = chains(KF); shape(d, KF)
    print("RESULT", "PASS" if all(results) else "FAIL")
    sys.exit(0 if all(results) else 1)
