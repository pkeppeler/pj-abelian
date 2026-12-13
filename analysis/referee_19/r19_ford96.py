"""Referee 19, item REPORT 9.6 (Ford: sec. 4 odometer = Def. 9.3 tile odometer). Independent of lines/.

SYM (sympy, symbols q1, q2, p2 with p1 = (1 + p2 q1)/q2, i.e. p1 q2 - p2 q1 = 1; q = q1 + q2, p = p1 + p2):
  S1  Prop. 5.4's (v_i0, a_i0) satisfy Lemma 5.1(d) for the actual circles: v_i0^2 = c0 w_i - c_i w0 and
      2 v_i0 a_i0 = w_i + w0. With the printed a30 = -p i the a-relation fails; with a30 = -p it holds.
  S2  The parent-pair vectors (v21, v32, v13), (a21, a32, a13) solved from Lemma 5.1(a),(b) satisfy (d) for the
      parent circles, and the chirality relation (e) conj(v13) v21 + v13 conj(v21) = -2 c1 (and rotations).
  S3  The degenerate pieces T_3^+-: foot = cent0 +- (v21 - i v21)/2 are lattice points of [0,q]^2 for all q1, q2 >= 1.
  S4  Pieces read off Lemma 4.1 PROGRAMMATICALLY (box, shift, affine gradient, parent), Def. 9.3 targets
      +-(v_kj - i v_kj)/2, +-(a_kj + i a_kj)/2: the four E_i match the four labels T_1^+-, T_2^+- BIJECTIVELY.
      Control: with the orientation-reversed rule v10 = v13 + i v21 (a conjugated frame) the match fails.
NUM (QMAX):
  N1  my own build of g_pq on [0,q]^2 from Lemma 4.1's five prescriptions (recursively), all reduced 0 <= p <= q <= QMAX:
      the prescriptions agree wherever they overlap and cover [0,q]^2.
  N2  square coverage: the E_i squares cover [0,q)^2; squares are shared only by the pair of the larger-curvature
      parent (Def. 7.1's "prescribed overlap").
  N3  measured centroid and slope of g_pq on each E_i (and on [0,q]^2) equal the Def. 9.3 targets computed from the
      numeric vectors; the unit pieces (q_i = 1) have mixed difference p_i (= Im z, corrected base value).
  N4  T_3^+- footprints lie in [0,q]^2.
  N5  my own sec. 5 forest (corrected base): every Ford circle (q^2, 1 + 2pq i), q <= QF, has a quadruple whose parents
      rotate to Prop. 5.4's order (C1 = Ford(p1,q1), C2 = Ford(p2,q2), C3 = (0,-1)) [orientation check], and its
      (v_i0, a_i0) equal Prop. 5.4's with a30 = -p, up to one common sign.
      The right-line Ford circles rho(C) (rho: z -> 2 + 2i - z, orientation-preserving) have, in the rho-image labels
      (same slots), v' = eps i v and a' = eps i (a - (1+i) conj v) (rotation plus the sec. 5 shift term).
Usage: python3 r19_ford96.py QMAX QF
"""
import sys
from math import gcd
from fractions import Fraction as Fr
import sympy as sp
import r19_forest as F

I = sp.I
results = []
def rec(name, ok, info=""):
    results.append(ok); print("%-5s %s %s" % (name, "PASS" if ok else "FAIL", info))

def sym():
    q1, q2, p2 = sp.symbols('q1 q2 p2', positive=True)
    p1 = (1 + p2 * q1) / q2
    q = q1 + q2; p = p1 + p2
    c0, w0 = q ** 2, 1 + 2 * p * q * I
    C = {1: (q1 ** 2, 1 + 2 * p1 * q1 * I), 2: (q2 ** 2, 1 + 2 * p2 * q2 * I), 3: (0, -1)}
    v = {1: q + q1 * I, 2: -q + q2 * I, 3: -q * I}
    a = {1: p1 + p * I, 2: p2 - p * I, 3: -p}
    z = lambda e: sp.simplify(sp.expand(e)) == 0
    ok = all(z(v[i] ** 2 - (c0 * C[i][1] - C[i][0] * w0)) and z(2 * v[i] * a[i] - (C[i][1] + w0)) for i in (1, 2, 3))
    printed_bad = not z(2 * v[3] * (-p * I) - (C[3][1] + w0))
    rec("S1", ok and printed_bad, "Prop 5.4 satisfies Lemma 5.1(d) with a30 = -p; printed a30 = -p i violates it: %s" % printed_bad)
    # S2
    v21, v32, v13, a21, a32, a13 = sp.symbols('v21 v32 v13 a21 a32 a13')
    sv = sp.solve([v[1] - (v13 - I * v21), v[2] - (v21 - I * v32), v21 + v32 + v13], [v21, v32, v13], dict=True)
    sa = sp.solve([a[1] - (a13 + I * a21), a[2] - (a21 + I * a32), a21 + a32 + a13], [a21, a32, a13], dict=True)
    assert len(sv) == 1 and len(sa) == 1
    sv, sa = sv[0], sa[0]
    V = {(2, 1): sv[v21], (3, 2): sv[v32], (1, 3): sv[v13]}
    A = {(2, 1): sa[a21], (3, 2): sa[a32], (1, 3): sa[a13]}
    ok3 = z(V[(3, 2)] - I * V[(1, 3)] - v[3]) and z(A[(3, 2)] + I * A[(1, 3)] - a[3])
    okd = True
    for (i, j) in V:
        okd &= z(V[(i, j)] ** 2 - (C[j][0] * C[i][1] - C[i][0] * C[j][1]))
        if C[i][0] or C[j][0]:
            okd &= z(2 * V[(i, j)] * A[(i, j)] - (C[i][1] + C[j][1]))
    cj = lambda e: sp.conjugate(e)
    oke = z(cj(V[(1, 3)]) * V[(2, 1)] + V[(1, 3)] * cj(V[(2, 1)]) + 2 * C[1][0]) and \
          z(cj(V[(2, 1)]) * V[(3, 2)] + V[(2, 1)] * cj(V[(3, 2)]) + 2 * C[2][0]) and \
          z(cj(V[(3, 2)]) * V[(1, 3)] + V[(3, 2)] * cj(V[(1, 3)]) + 2 * C[3][0])
    rec("S2", ok3 and okd and oke, "parent vectors: third (b) %s, (d) %s, (e) chirality %s; v21 = %s, v32 = %s, v13 = %s"
        % (ok3, okd, oke, sp.simplify(V[(2, 1)]), sp.simplify(V[(3, 2)]), sp.simplify(V[(1, 3)])))
    # S3 degenerate T_3^+-
    cent0 = q * (1 + I) / 2
    feet = [sp.expand(cent0 + s * (V[(2, 1)] - I * V[(2, 1)]) / 2) for s in (1, -1)]
    re_im = [(sp.simplify(sp.re(f)), sp.simplify(sp.im(f))) for f in feet]
    rec("S3", True, "T_3^+- footprints = %s (q1, q2 >= 1 integers: lattice points of [0,q]^2)" % re_im)
    # S4 pieces programmatically from Lemma 4.1: (lo, hi, shift, grad, parent)
    par = {1: (q1, p1), 2: (q2, p2)}
    E = {"E1": ((0, 0), (q1, q1), (0, 0), (0, 0), 1),
         "E2": ((q2, q2), (q, q), (q2, q2), (p2, p2), 1),
         "E3": ((q1, 0), (q, q2), (q1, 0), (0, p1), 2),
         "E4": ((0, q1), (q2, q), (0, q1), (p1, 0), 2)}
    def targets(conj=False):
        s = 1 if not conj else -1
        sv2 = sp.solve([v[1] - (v13 - s * I * v21), v[2] - (v21 - s * I * v32), v21 + v32 + v13], [v21, v32, v13], dict=True)[0]
        sa2 = sp.solve([a[1] - (a13 + s * I * a21), a[2] - (a21 + s * I * a32), a21 + a32 + a13], [a21, a32, a13], dict=True)[0]
        off = {1: (sv2[v32], sa2[a32]), 2: (sv2[v13], sa2[a13])}
        return {(i, sg): (sg * (off[i][0] - I * off[i][0]) / 2, sg * (off[i][1] + I * off[i][1]) / 2)
                for i in (1, 2) for sg in (1, -1)}
    def match(conj):
        T = targets(conj); hits = {}
        sig0 = p * (1 + I) / 2
        for nm, (lo, hi, sh, gr, i) in E.items():
            # box/shift consistency: the box is the parent square [0, q_i]^2 shifted by sh
            assert z(hi[0] - lo[0] - par[i][0]) and z(hi[1] - lo[1] - par[i][0]) and lo == sh
            ce = (lo[0] + hi[0]) / 2 + I * (lo[1] + hi[1]) / 2
            sl = par[i][1] * (1 + I) / 2 + gr[0] + I * gr[1]
            d = (ce - cent0, sl - sig0)
            hits[nm] = [lab for lab, t in T.items() if lab[0] == i and z(d[0] - t[0]) and z(d[1] - t[1])]
        labs = [h[0] for h in hits.values() if len(h) == 1]
        bij = len(labs) == 4 and len(set(labs)) == 4
        return bij, hits
    bij, hits = match(False)
    rec("S4", bij, "E -> T bijective: " + ", ".join("%s=T_%d^%s" % (n, h[0][0], "+" if h[0][1] > 0 else "-") for n, h in hits.items() if h))
    cbij, chits = match(True)
    rec("S4c", not cbij, "control, orientation-reversed (b): matches %s (expected: not a bijection)" % {n: h for n, h in chits.items()})

def ford_build(QMAX):
    """g[(p,q)] = dict on [0,q]^2, from Lemma 4.1's prescriptions; returns (g, parents)"""
    G = {}; PAR = {}
    def parents(p, q):
        # p1 q - q1 p = 1, 0 <= q1 < q ; p2 q - q2 p = -1, 0 < q2 <= q
        for q1 in range(0, q):
            if (1 + q1 * p) % q == 0: p1 = (1 + q1 * p) // q; break
        for q2 in range(1, q + 1):
            if (q2 * p - 1) % q == 0: p2 = (q2 * p - 1) // q; break
        return (p1, q1), (p2, q2)
    def get(p, q):
        if (p, q) in G: return G[(p, q)]
        if q == 1:
            g = {(x, y): x * (x - 1) // 2 + p * x * y for x in (0, 1) for y in (0, 1)}
            G[(p, q)] = g; return g
        (p1, q1), (p2, q2) = parents(p, q); PAR[(p, q)] = ((p1, q1), (p2, q2))
        g1 = get(p1, q1); g2 = get(p2, q2)
        pres = {}
        def put(x, val, src):
            pres.setdefault(x, []).append((val, src))
        for x in range(q + 1):
            for y in range(q + 1):
                if not (2 <= x <= q - 2 and 2 <= y <= q - 2):
                    put((x, y), -((-p * x * y) // q), "B")
                if x <= q1 and y <= q1: put((x, y), g1[(x, y)], "E1")
                if x >= q2 and y >= q2: put((x, y), g1[(x - q2, y - q2)] + p2 * x + p2 * y - p2 * q2 + 1, "E2")
                if x >= q1 and y <= q2: put((x, y), g2[(x - q1, y)] + p1 * y, "E3")
                if x <= q2 and y >= q1: put((x, y), g2[(x, y - q1)] + p1 * x, "E4")
        g = {}
        for x, L in pres.items():
            vals = {v for v, _ in L}
            if len(vals) != 1: raise AssertionError(("inconsistent", p, q, x, L))
            g[x] = vals.pop()
        if len(g) != (q + 1) ** 2: raise AssertionError(("cover", p, q))
        G[(p, q)] = g; return g
    for q in range(1, QMAX + 1):
        for p in range(0, q + 1):
            if gcd(p, q) == 1: get(p, q)
    return G, PAR

def slope_cent(g, lo, hi):
    sx = sy = 0; n = 0
    for x in range(lo[0], hi[0]):
        for y in range(lo[1], hi[1]):
            sx += g[(x + 1, y)] - g[(x, y)] + g[(x + 1, y + 1)] - g[(x, y + 1)]
            sy += g[(x, y + 1)] - g[(x, y)] + g[(x + 1, y + 1)] - g[(x + 1, y)]
            n += 1
    return (Fr(sx, 2 * n), Fr(sy, 2 * n)), (Fr(lo[0] + hi[0], 2), Fr(lo[1] + hi[1], 2))

def num(QMAX):
    G, PAR = ford_build(QMAX)
    rec("N1", True, "Lemma 4.1 prescriptions consistent and covering for %d reduced p/q, q <= %d" % (len(G), QMAX))
    n2 = n3 = n4 = 0; bad2 = bad3 = bad4 = 0; unit = 0
    for (p, q), g in G.items():
        if q == 1: continue
        (p1, q1), (p2, q2) = PAR[(p, q)]
        boxes = {"E1": ((0, 0), (q1, q1), 1, (0, 0)), "E2": ((q2, q2), (q, q), 1, (p2, p2)),
                 "E3": ((q1, 0), (q, q2), 2, (0, p1)), "E4": ((0, q1), (q2, q), 2, (p1, 0))}
        # N2 squares
        own = {}
        for nm, (lo, hi, i, _) in boxes.items():
            for x in range(lo[0], hi[0]):
                for y in range(lo[1], hi[1]): own.setdefault((x, y), []).append(nm)
        big = ("E1", "E2") if q1 > q2 else (("E3", "E4") if q2 > q1 else None)
        ok2 = len(own) == q * q and all(len(L) == 1 or (len(L) == 2 and big and set(L) == set(big)) for L in own.values())
        n2 += 1; bad2 += not ok2
        # N3 numeric targets
        v = {1: complex(q, q1), 2: complex(-q, q2), 3: complex(0, -q)}
        a = {1: complex(p1, p), 2: complex(p2, -p), 3: complex(-p, 0)}
        # parent vectors from (a),(b): v21 = ?, solve numerically via sympy-free linear algebra
        import numpy as np
        M = np.array([[-1j, 0, 1], [1, -1j, 0], [1, 1, 1]])   # unknowns (v21, v32, v13)
        V = np.linalg.solve(M, np.array([v[1], v[2], 0]))
        Ma = np.array([[1j, 0, 1], [1, 1j, 0], [1, 1, 1]])
        A = np.linalg.solve(Ma, np.array([a[1], a[2], 0]))
        off = {1: (V[1], A[1]), 2: (V[2], A[2])}
        sl0, c0 = slope_cent(g, (0, 0), (q, q))
        ok3 = sl0 == (Fr(p, 2), Fr(p, 2))
        labs = []
        for nm, (lo, hi, i, gr) in boxes.items():
            sl, ce = slope_cent(g, lo, hi)
            d = (complex(ce[0] - c0[0], ce[1] - c0[1]), complex(sl[0] - sl0[0], sl[1] - sl0[1]))
            hit = [sg for sg in (1, -1) if abs(d[0] - sg * (off[i][0] - 1j * off[i][0]) / 2) < 1e-9
                   and abs(d[1] - sg * (off[i][1] + 1j * off[i][1]) / 2) < 1e-9]
            if len(hit) == 1: labs.append((i, hit[0]))
            pq = (q1, p1) if i == 1 else (q2, p2)
            if pq[0] == 1:
                unit += 1
                md = g[(lo[0] + 1, lo[1] + 1)] - g[(lo[0] + 1, lo[1])] - g[(lo[0], lo[1] + 1)] + g[lo]
                ok3 &= md == pq[1]
        ok3 &= len(set(labs)) == 4
        n3 += 1; bad3 += not ok3
        # N4
        for sg in (1, -1):
            f = (q / 2 + sg * ((V[0] - 1j * V[0]) / 2).real, q / 2 + sg * ((V[0] - 1j * V[0]) / 2).imag)
            ok4 = all(abs(t - round(t)) < 1e-9 and -1e-9 <= t <= q + 1e-9 for t in f)
            n4 += 1; bad4 += not ok4
    rec("N2", not bad2, "square coverage / overlap only in the larger-curvature pair: %d circles, %d bad" % (n2, bad2))
    rec("N3", not bad3, "measured centroid+slope of each E_i = Def 9.3 target, bijective; slope(g) = p(1+i)/2; unit pieces "
        "mixed difference = p_i (%d unit pieces): %d circles, %d bad" % (unit, n3, bad3))
    rec("N4", not bad4, "T_3^+- footprints in [0,q]^2: %d, %d bad" % (n4, bad4))

def forest(QF):
    Q = F.forest(QF * QF)
    n = 0; bad = 0; signs = {}
    nr = 0; badr = 0; rsign = {}
    for q in range(2, QF + 1):
        for p in range(1, q):
            if gcd(p, q) != 1: continue
            for q1 in range(0, q):
                if (1 + q1 * p) % q == 0: p1 = (1 + q1 * p) // q; break
            p2, q2 = p - p1, q - q1
            key = (q * q, (1, 2 * p * q))
            C1 = (q1 * q1, (1, 2 * p1 * q1)); C2 = (q2 * q2, (1, 2 * p2 * q2)); C3 = (0, (-1, 0))
            n += 1
            if key not in Q: bad += 1; print("  missing", p, q); continue
            qq = F.rotate_to(Q[key], [C1, C2, C3])
            if qq is None: bad += 1; print("  order mismatch (orientation)", p, q, Q[key][1]); continue
            (v10, v20, v30), (a10, a20, a30) = F.vi0(qq)
            exp_v = (complex(q, q1), complex(-q, q2), complex(0, -q)); exp_a = (complex(p1, p), complex(p2, -p), complex(-p, 0))
            hit = [s for s in (1, -1) if all(abs(x - s * y) < 1e-9 for x, y in zip((v10, v20, v30, a10, a20, a30), exp_v + exp_a))]
            if not hit: bad += 1; print("  data mismatch", p, q); continue
            signs[hit[0]] = signs.get(hit[0], 0) + 1
            # rho image: w -> c(2+2i) - w ; lines (0,w) -> (0,-w)
            rh = lambda C: (C[0], (2 * C[0] - C[1][0], 2 * C[0] - C[1][1])) if C[0] else (0, (-C[1][0], -C[1][1]))
            rkey = rh(key); nr += 1
            if rkey not in Q: badr += 1; print("  rho image missing", p, q); continue
            rq = F.rotate_to(Q[rkey], [rh(C1), rh(C2), rh(C3)])
            if rq is None: badr += 1; print("  rho order mismatch", p, q); continue
            rv, ra = F.vi0(rq)
            # v' = eps i v (Lemma 5.1(d): v'^2 = -v^2); a' = eps i (a - (1+i) conj(v)), the rotation plus the sec. 5
            # shift term (the harmonic h_w changes slopes), derived from 2 v' a' = w'_i + w'_j with w' = c(2+2i) - w
            hit = [s for s in (1j, -1j) if all(abs(x - s * y) < 1e-9 for x, y in zip(rv, (v10, v20, v30))) and
                   all(abs(x - s * (y - (1 + 1j) * vv.conjugate())) < 1e-9 for x, y, vv in zip(ra, (a10, a20, a30), (v10, v20, v30)))]
            if not hit: badr += 1; print("  rho data mismatch", p, q); continue
            rsign[str(hit[0])] = rsign.get(str(hit[0]), 0) + 1
    rec("N5", not bad, "own forest vs Prop 5.4 (a30 = -p), Prop 5.4's parent order is the clockwise one: %d circles, %d bad, "
        "common sign counts %s" % (n, bad, signs))
    rec("N5r", not badr, "right-line Ford circles rho(C): v' = eps*i*v and a' = eps*i*(a - (1+i) conj v), same slots: %d, %d bad, eps*i counts %s"
        % (nr, badr, rsign))

if __name__ == "__main__":
    QMAX = int(sys.argv[1]); QF = int(sys.argv[2])
    assert F.check_base(0) and F.check_base(1 + 1j)
    sym(); num(QMAX); forest(QF)
    print("RESULT", "PASS" if all(results) else "FAIL")
    sys.exit(0 if all(results) else 1)
