"""L23 M69: FD-ID, the identification of the sec. 9-10 odometer of a Ford/Diamond circle with the sec. 4 one
(REPORT 11.26; PROOFMAP N8; R12 F4, LAP 8.5 step 2).

SYMBOLIC part (sympy, all parameters):
  E   Transport lemma for Def. 9.3. Let R be a rotation of Z^2 by a multiple of 90 degrees (complex-linear: z -> u z,
      u in {1, i, -1, -i}), H a real symmetric 2x2 matrix, and transport the data of a quadruple by
      v' = R v, a' = R a + H R v (every pair vector and every v_i0, a_i0). Then the transported subodometer offsets
      (centroid R c, slope R s + H R c, for Def. 9.3's c = +-(v - i v)/2, s = +-(a + i a)/2) are exactly Def. 9.3's
      offsets for the transported data, IFF tr H = 0. (Checked as an identity in v, a and H; the residual is
      proportional to tr H.)
  A   The band packing's symmetries move A_C (annals_odo.AC) by a constant traceless integer matrix:
      rho (z -> 2 + 2i - z, the point reflection exchanging the two lines; w' = c(2 + 2i) - w), with R the
      90-degree rotation: A_{rho C} - R A_C R^T = [[1, 1], [1, -1]];
      the vertical period (w' = w + 2 c i): A' - A = [[0, 1], [1, 0]] = J (REPORT 10.15(1)).
      Mutant (gate): w' = c(2 + 2i) + w gives a non-constant difference.
  D   R18's data transport for rho, a' = eps i (a - (1 + i) conj v), v' = eps i v (docs/referee_19.md sec. 6; REPORT 9.6
      "Frames"), is the case R = eps i, H = H_rho of E. And a = A v implies a' = A' v' for any (R, H) of A.

NUMERICAL gate (exact integers): for every Ford or Diamond circle C with c <= K in annals_odo's tree (both lines, both
Diamond chains, the c = 4 roots' Ford circles included), the REAL sec. 9-10 tile odometer h_C (annals_odo.build) is
compared with the sec. 4 function g* (annals_fd.ford_square: Lemma 4.1; Lemma 4.5's closed form) of the same
curvature: over the 8 grid symmetries S and all p, find S with matching vertex sets (after translation) such that
D = h_C - g* o S^-1 is EXACTLY a quadratic polynomial on the tile's vertices (constant second differences). Record its
Hessian. Required: a match for every circle (non-vacuity: counts per class printed), Hessian integer and traceless;
Hessian 0 and integer gradient for the base frames (left-line Ford, the Annals Diamond chain D_k); and the Hessian
must equal A_C - S A* S^T (A* of the sec. 4 circle), which is the A-transport of part A made numeric.
M78 (R27 referee_28 FIX 7): each candidate frame must also pass
  (P) the subodometer clause: C's Def. 9.3 pieces (CIRCLE, squares; M80, R27 NIT 5) = the images of the sec. 4 pieces of C*
      (Ford: the blocks E1..E4 of Lemma 4.1; Diamond: the two T_{k-1} copies and the four unit squares of Lemma 4.5,
      with the union lemma asserted);
  (L) the label clause: C's labelled pieces (circle, sign +-, squares; the stored slot index is not compared) = the transported labelled pieces of C*'s own
      build (circles mapped by rho). In the base frame this compares C with itself, so it is vacuous at R = id
      but live against a wrong R.
  R is printed as fixed by the labels: exactly one rotation must pass all three clauses.
Mutants (each must give RESULT FAIL):
  --mutant   one value of every g* + 1;
  --mutH0    rho frames with H = 0 (an affine-only FD-ID);
  --mutrefl  a reflection in place of the rotation;
  --mutunits swap the two unit circles in the sec. 4 piece list (M80, R27 NIT 5; fails on clause P);
  --mutsign  R forced to the other sign (base frame: 180 degrees; rho: +90, the rotation the labels reject); values
             and pieces still pass, so the failure is the label clause's.
Usage: python3 annals_fdid.py K [--mutant | --mutH0 | --mutrefl | --mutunits | --mutsign]"""
import sys
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp

MUT = "--mutant" in sys.argv

def symbolic():
    ok = True
    x1, y1, x2, y2, h11, h12, h22 = sp.symbols('vx vy ax ay h11 h12 h22', real=True)
    v = sp.Matrix([x1, y1]); a = sp.Matrix([x2, y2]); H = sp.Matrix([[h11, h12], [h12, h22]])
    I2 = sp.Matrix([[0, -1], [1, 0]])                       # multiplication by i
    res = []
    for k in range(4):
        R = I2 ** k
        for sg in (1, -1):
            c = sg * (v - I2 * v) / 2; s = sg * (a + I2 * a) / 2
            vp = R * v; ap = R * a + H * R * v
            want_c = sg * (vp - I2 * vp) / 2; want_s = sg * (ap + I2 * ap) / 2
            got_c = R * c; got_s = R * s + H * (R * c)
            dc = sp.simplify(got_c - want_c); ds = sp.simplify(got_s - want_s)
            ok_c = dc == sp.zeros(2, 1)
            ok_tr = sp.simplify(ds.subs(h22, -h11)) == sp.zeros(2, 1)
            nonzero = sp.simplify(ds.subs({h11: 1, h22: 0, h12: 0})) != sp.zeros(2, 1)   # tr != 0 => fails
            res.append(ok_c and ok_tr and nonzero)
            ok &= ok_c and ok_tr and nonzero
    print("E  transport lemma (8 cases R, sign): centroid exact; slope exact iff tr H = 0 (residual nonzero for tr H = 1):",
          "PASS" if all(res) else "FAIL")
    c, w1, w2, eps = sp.symbols('c w1 w2 eps', real=True)
    def AC(c, w1, w2):
        x1_, x2_, r = w1 / c, w2 / c, 1 / c
        return sp.Matrix([[(r + x1_) / 2, x2_ / 2], [x2_ / 2, (r - x1_) / 2]])
    R90 = sp.Matrix([[0, -1], [1, 0]])
    A = AC(c, w1, w2)
    d_rho = sp.simplify(AC(c, 2 * c - w1, 2 * c - w2) - R90 * A * R90.T)
    ok_rho = d_rho == sp.Matrix([[1, 1], [1, -1]])
    d_per = sp.simplify(AC(c, w1, w2 + 2 * c) - A)
    ok_per = d_per == sp.Matrix([[0, 1], [1, 0]])
    d_mut = sp.simplify(AC(c, 2 * c + w1, 2 * c + w2) - R90 * A * R90.T)
    mut_dead = any(sp.diff(e, w) != 0 for e in d_mut for w in (w1, w2))
    print("A  rho: A' - R A R^T =", d_rho.tolist(), "PASS" if ok_rho else "FAIL")
    print("A  period 2i: A' - A =", d_per.tolist(), "PASS" if ok_per else "FAIL")
    print("A  mutant w' = c(2+2i) + w: difference depends on w:", "yes (mutant caught)" if mut_dead else "NO (gate dead)")
    ok &= ok_rho and ok_per and mut_dead
    # D: R18's formula = (R = eps i, H_rho)
    vx, vy, ax, ay = sp.symbols('vx vy ax ay', real=True)
    vz = vx + sp.I * vy; az = ax + sp.I * ay
    for e in (1, -1):
        ap = e * sp.I * (az - (1 + sp.I) * sp.conjugate(vz))
        R = e * sp.I; Rv = R * vz
        HRv = (1 + sp.I) * sp.conjugate(Rv)                 # H_rho(w) = (1 + i) conj(w) = [[1,1],[1,-1]]
        good = sp.simplify(sp.expand(ap - (R * az + HRv))) == 0
        print("D  R18 rho data transport (eps = %+d) = (R = eps i, H_rho):" % e, "PASS" if good else "FAIL")
        ok &= good
    # H_rho as a matrix
    wx, wy = sp.symbols('wx wy', real=True)
    hw = sp.expand((1 + sp.I) * (wx - sp.I * wy))
    ok_h = (sp.re(hw), sp.im(hw)) == (wx + wy, wx - wy)
    print("D  H_rho(w) = (1+i) conj w is the matrix [[1,1],[1,-1]]:", "PASS" if ok_h else "FAIL")
    return ok and ok_h

def numeric(K):
    """prescriptive gate: each FD circle C is matched to the sec. 4 function of a PREDICTED base circle C*, by a
    PREDICTED symmetry class, with a PREDICTED Hessian of the difference."""
    import annals_odo as AO
    import annals_fd as FD
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    def diamond_sq(k):
        def inT(x): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
        Tk = [(a_, b_) for a_ in range(-k - 1, k + 2) for b_ in range(-2, 2 * k + 3) if inT((a_, b_))]
        return {x: abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4 for x in Tk}
    def gstar(Cs):
        """sec. 4 function for a base circle: Ford (q^2, 1 + 2pq i) or Diamond (2k(k+1), (2k^2-1) + 2k(k+1) i)"""
        c, (w1, w2) = Cs
        r = int(round(c ** 0.5))
        if r * r == c and w1 == 1 and w2 % (2 * r) == 0:
            g = dict(FD.ford_square(w2 // (2 * r), r)); lab = "Ford p=%d q=%d" % (w2 // (2 * r), r)
        else:
            ks = [k for k in range(1, 400) if 2 * k * (k + 1) == c]
            if not ks or (w1, w2) != (2 * ks[0] ** 2 - 1, 2 * ks[0] * (ks[0] + 1)): return None, None
            k = ks[0]
            g = diamond_sq(k); lab = "Diamond k=%d" % k
        if MUT:
            xs = sorted(g); g[xs[len(xs) // 2]] += 1
        return g, lab
    def quad_fit(D):
        pts = set(D)
        hx = {D[(x + 2, y)] - 2 * D[(x + 1, y)] + D[(x, y)] for (x, y) in pts if (x + 1, y) in pts and (x + 2, y) in pts}
        hy = {D[(x, y + 2)] - 2 * D[(x, y + 1)] + D[(x, y)] for (x, y) in pts if (x, y + 1) in pts and (x, y + 2) in pts}
        hxy = {D[(x + 1, y + 1)] - D[(x + 1, y)] - D[(x, y + 1)] + D[(x, y)] for (x, y) in pts
               if (x + 1, y) in pts and (x, y + 1) in pts and (x + 1, y + 1) in pts}
        if len(hx) > 1 or len(hy) > 1 or len(hxy) != 1: return None
        Hxx = hx.pop() if hx else 0; Hyy = hy.pop() if hy else 0; Hxy = hxy.pop()
        E = {p_: D[p_] - Fr(Hxx * p_[0] ** 2 + 2 * Hxy * p_[0] * p_[1] + Hyy * p_[1] ** 2, 2) for p_ in pts}
        sx = next(p_ for p_ in pts if (p_[0] + 1, p_[1]) in pts); sy = next(p_ for p_ in pts if (p_[0], p_[1] + 1) in pts)
        gx = E[(sx[0] + 1, sx[1])] - E[sx]; gy = E[(sy[0], sy[1] + 1)] - E[sy]
        o = min(pts); b = E[o] - gx * o[0] - gy * o[1]
        if any(E[p_] != gx * p_[0] + gy * p_[1] + b for p_ in pts): return None
        return (Hxx, Hxy, Hyy, gx, gy)
    ROTS = {0: "identity", 1: "rotation +90", 2: "rotation 180", 3: "rotation -90", 4: "reflection (y,x)", 5: "reflection (-x,y)"}
    MUT_H0 = "--mutH0" in sys.argv; MUT_REFL = "--mutrefl" in sys.argv; MUT_SIGN = "--mutsign" in sys.argv
    def rho_circ(Cc):
        c_, (u1, u2) = Cc
        return (c_, (2 * c_ - u1, 2 * c_ - u2))
    MUT_UNITS = "--mutunits" in sys.argv
    def ucirc(Cc):
        """--mutunits: swap the two unit circles in the sec. 4 piece list (must FAIL on clause P)"""
        if MUT_UNITS and Cc[0] == 1: return (1, (1, 2)) if Cc == (1, (1, 0)) else (1, (1, 0)) if Cc == (1, (1, 2)) else Cc
        return Cc
    def sec4_pieces(Cs, g):
        """the sec. 4 pieces of a base circle, as (size, frozenset of squares) in g's coordinates (FIX 7 (a))"""
        c_, (u1, u2) = Cs; r_ = int(round(c_ ** 0.5))
        if r_ * r_ == c_ and u1 == 1:
            (p1, q1), (p2, q2) = FD.ford_parents(u2 // (2 * r_), r_)
            blk = lambda x0, y0, n: frozenset((x0 + i, y0 + j) for i in range(n) for j in range(n))
            # M80 (R27 NIT 5): pieces keyed by CIRCLE: the Farey parents (q_i^2, 1 + 2 p_i q_i i)
            C1 = ucirc((q1 * q1, (1, 2 * p1 * q1))); C2 = ucirc((q2 * q2, (1, 2 * p2 * q2)))
            return [(C1, blk(0, 0, q1)), (C1, blk(q2, q2, q1)), (C2, blk(q1, 0, q2)), (C2, blk(0, q1, q2))]
        k = [k for k in range(1, 400) if 2 * k * (k + 1) == c_][0]
        ball = lambda m, cy: frozenset((x0, y0) for x0 in range(-m - 1, m + 1) for y0 in range(cy - m - 1, cy + m + 1)
                                       if abs(2 * x0 + 1) + abs(2 * y0 + 1 - 2 * cy) <= 2 * m)
        Dm = (2 * (k - 1) * k, (2 * (k - 1) ** 2 - 1, 2 * (k - 1) * k))          # D_{k-1} (the c = 4 Ford circle at k = 2)
        U12, U10 = ucirc((1, (1, 2))), ucirc((1, (1, 0)))                      # Lemma 4.5 / REPORT 9.6: a - b odd -> (1, 1+2i)
        pcs = [(Dm, ball(k - 1, k - 1)), (Dm, ball(k - 1, k + 1)), (U12, frozenset([(k - 1, k)])), (U12, frozenset([(-k, k - 1)])),
               (U10, frozenset([(k - 1, k - 1)])), (U10, frozenset([(-k, k)]))]
        allsq = set().union(*[p_[1] for p_ in pcs])
        assert allsq == set(ball(k, k)) and sum(len(p_[1]) for p_ in pcs) == len(ball(k, k)) + len(pcs[0][1] & pcs[1][1]), ("Diamond union lemma", k)
        return pcs
    def c_pieces(Qc):
        """C's own Def. 9.3 pieces in C's tile coordinates: (circle, label, frozenset of squares)"""
        return [(u["C"], u["lab"], frozenset((x0 + u["t"][0], y0 + u["t"][1]) for (x0, y0) in u["P"].sq)) for u in Qc.subs if not u["deg"]]
    st = Counter(); bad = []
    for C, q in quads.items():
        isF = any(p[0] == 0 for p in q.P); isD = (not isF) and sum(1 for p in q.P if p[0] == 1) >= 2
        if not (isF or isD): continue
        c, (w1, w2) = C
        base_g, lab = gstar(C)
        if base_g is not None:
            kind = "base frame (C* = C)"; Cs = C; allowed = (5,) if MUT_REFL else ((2,) if MUT_SIGN else (0,)); Hwant = (0, 0, 0)
        else:
            Cs = rho_circ(C)
            base_g, lab = gstar(Cs)
            kind = "rho image (C* = rho C)"; allowed = (4,) if MUT_REFL else ((1,) if MUT_SIGN else (1, 3)); Hwant = (0, 0, 0) if MUT_H0 else (1, 1, -1)
        if base_g is None: st["%s: no predicted base circle (!)" % (C,)] += 1; bad.append(C); continue
        cls = ("Ford" if isF else "Diamond") + ", " + kind
        h = q.h; passing = []
        mh = (min(x[0] for x in h), min(x[1] for x in h))
        # C*'s own build (for the rho label clause): its tile coords = g* coords + (mh* - mg*), identity frame
        qs = quads[Cs]; mhs = (min(x[0] for x in qs.h), min(x[1] for x in qs.h)); mgs = (min(x[0] for x in base_g), min(x[1] for x in base_g))
        for si in allowed:
            S = FD.SYM[si]
            G = {S(x): v for x, v in base_g.items()}
            mg = (min(x[0] for x in G), min(x[1] for x in G))
            G = {(x[0] - mg[0] + mh[0], x[1] - mg[1] + mh[1]): v for x, v in G.items()}
            if set(G) != set(h): continue
            def mapv(y): z = S(y); return (z[0] - mg[0] + mh[0], z[1] - mg[1] + mh[1])
            def mapsq(sq):
                vs_ = [mapv((sq[0] + d0, sq[1] + d1)) for d0 in (0, 1) for d1 in (0, 1)]
                return (min(v_[0] for v_ in vs_), min(v_[1] for v_ in vs_))
            # (V) values
            fit = quad_fit({x: h[x] - G[x] for x in h})
            if fit is None: continue
            Hxx, Hxy, Hyy, gx, gy = fit
            Ac = AO.AC(C); As = AO.AC(Cs); e1 = S((1, 0)); e2 = S((0, 1)); Sm = ((e1[0], e2[0]), (e1[1], e2[1]))
            Am = ((As[0], As[1]), (As[1], As[2]))
            SAS = [[sum(Sm[i][k] * Am[k][l] * Sm[j][l] for k in range(2) for l in range(2)) for j in range(2)] for i in range(2)]
            tie = (Hxx, Hxy, Hyy) == (Ac[0] - SAS[0][0], Ac[1] - SAS[0][1], Ac[2] - SAS[1][1])
            integ = (gx.denominator == 1 and gy.denominator == 1) if Hwant == (0, 0, 0) else True
            okV = (Hxx, Hxy, Hyy) == Hwant and tie and integ
            # (P) subodometer clause: C's pieces (size, squares) = images of the sec. 4 pieces of C*
            mine = Counter((pc[0], pc[2]) for pc in c_pieces(q))              # multisets, keyed by CIRCLE (M80)
            cmap = (lambda cc: cc) if Cs == C else rho_circ
            img = Counter((cmap(cc), frozenset(mapsq(t_) for t_ in sq_)) for cc, sq_ in sec4_pieces(Cs, base_g))
            okP = mine == img
            # (L) label clause: C's labelled pieces = transported labelled pieces of C*'s own build
            #     (base frame: C* = C, a self-comparison: vacuous at R = id, live against a wrong R)
            mineL = Counter((pc[0], pc[1][1], pc[2]) for pc in c_pieces(q))        # (circle, sign, squares): slot index is storage
            circ_map = (lambda cc: cc) if Cs == C else rho_circ
            imgL = Counter((circ_map(pc[0]), pc[1][1], frozenset(mapsq((t_[0] - (mhs[0] - mgs[0]), t_[1] - (mhs[1] - mgs[1]))) for t_ in pc[2])) for pc in c_pieces(qs))
            okL = mineL == imgL
            if okV and okP and okL: passing.append(si)
            else: st["(info) %s, candidate R = %s rejected by: %s" % (kind.split(" (")[0], ROTS[si], ", ".join(n_ for n_, o_ in (("values", okV), ("pieces", okP), ("labels", okL)) if not o_))] += 1
        if not passing: st["%s: PREDICTED TRANSPORT FAILS (!)" % cls] += 1; bad.append(C)
        else:
            if len(passing) > 1: st["%s: label clause does not fix R (!)" % cls] += 1; bad.append(C)
            st["%s: values + pieces + labels, R = %s (label-fixed), H = %s" % (cls, ROTS[passing[0]], Hwant)] += 1
    for k_, v_ in sorted(st.items()): print("#", k_, v_)
    classes = Counter()
    for k_, v_ in st.items():
        if not k_.startswith("(info)"): classes[k_.split(":")[0]] += v_
    print("# non-vacuity: circles per class:", dict(classes))
    need4 = all(any(k_.startswith(cl) for k_ in classes) for cl in ("Ford, base", "Ford, rho", "Diamond, base", "Diamond, rho"))
    print("# all four classes present:", need4)
    return (not bad) and need4, st

if __name__ == "__main__":
    K = int(sys.argv[1])
    ok_s = symbolic()
    ok_n, st = numeric(K)
    ok = ok_s and ok_n
    print("# RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
