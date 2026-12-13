"""Referee 15, item 1: independent symbolic re-derivation of L24's (SS) proof (sssym.py), with mutation tests.
Imports nothing from lines/.

Frame: Annals sec. 4 / Prop. 5.4, Ford circle C0 = C_{p/q}, Farey parents C1 = p1/q1, C2 = p2/q2, p1 q2 - p2 q1 = 1,
line C3. Data used:
  Prop. 5.4 (with the a30 erratum) for EACH Ford circle C_{a/b} with Farey parents (a1/b1 > a2/b2):
     v10 = b + b1 i, v20 = -b + b2 i, v30 = -b i ; a10 = a1 + a i, a20 = a2 - a i, a30 = -a.
  e.lattice.induct (R14 sec. 10, from the LaTeX): v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13 and
     a10 = a13 + i a21, a20 = a21 + i a32, a30 = a32 + i a13 -> v_kj, a_kj of C0's quadruple (all THREE equations used,
     so consistency is tested, not assumed).
  Def. 9.3: cent(T_i^+-) = cent0 +- (v_kj - i v_kj)/2, slope sig0 +- (a_kj + i a_kj)/2, kj = 32, 13, 21 for i = 1, 2, 3.
  S-placements of F (L25 lemma96): circle C_i, cent0 + i^s (v_i0 + i v_i0)/2, slope sig0 + (-i)^s (a_i0 - i a_i0)/2.
Relations are tested from each circle's OWN Prop. 5.4 data (not from C0's v21):
  L / R via parent P of C_i : offset +-v(P, C_i) (L) or +-i v(P, C_i) (R), slope +-a(P, C_i) or -+i a(P, C_i);
     parents of C_i: the line (v = -q_i i, a = -p_i) and, if c_i > 1 and the other Ford parent C_j is ITS parent,
     C_j (v = v10(C_i) or v20(C_i) according to whether C_j is C_i's larger or smaller Farey parent);
  S (P parent of C): cent(P-piece) - cent(C-piece) = i^s (v + iv)/2, slope (-i)^s (a - ia)/2, (v, a) = (v, a)(P, C).
Checks:
  G  geometry: block centroids from the v-data equal the geometric centres of the Lemma 4.1 blocks;
  T  my relation table vs sssym's printed table (sssym.log);
  B  z3 step B with MY table: no unrelated diagonal pair at a non-corner boundary vertex other than (q1,0), (q2,q);
  M  mutations: (1) drop each table entry; (2) also exclude the opposite-sign ends instead of the same-sign ones;
     (3) printed a30 = -p i; (4) wrong placement rotation (i^s -> (-i)^s in the centroid); (5) slope sign flip in
     the line relation. Each must break B (sat) or the consistency test.
Usage: python3 -I r15_sssym.py"""
import sympy as sp, z3, itertools, ast, os, sys

p1, q1, p2, q2 = sp.symbols('p1 q1 p2 q2', integer=True, positive=True)
p, q = p1 + p2, q1 + q2
I = sp.I
SUB = {p1: (1 + p2 * q1) / q2}
def zero(e): return sp.simplify(sp.expand(sp.sympify(e)).subs(SUB)) == 0

def build(a30=-p, rot_bug=False, consistency_only=False):
    v10, v20, v30 = q + q1 * I, -q + q2 * I, -q * I
    a10, a20 = p1 + p * I, p2 - p * I
    V21, V32, V13, A21, A32, A13 = sp.symbols('V21 V32 V13 A21 A32 A13')
    eqv = [v10 - (V13 - I * V21), v20 - (V21 - I * V32), v30 - (V32 - I * V13)]
    eqa = [a10 - (A13 + I * A21), a20 - (A21 + I * A32), a30 - (A32 + I * A13)]
    sv = sp.solve(eqv, [V21, V32, V13], dict=True); sa = sp.solve(eqa, [A21, A32, A13], dict=True)
    if not sv or not sa: return None
    sv, sa = sv[0], sa[0]
    if consistency_only:   # Lemma 5.1(b): v21 + v32 + v13 = 0 = a21 + a32 + a13
        return zero(sv[V21] + sv[V32] + sv[V13]) and zero(sa[A21] + sa[A32] + sa[A13])
    vkj = {1: sv[V32], 2: sv[V13]}; akj = {1: sa[A32], 2: sa[A13]}
    cent0, sig0 = q * (1 + I) / 2, p * (1 + I) / 2
    T = {}
    for i in (1, 2):
        cv = (vkj[i] - I * vkj[i]) / 2; ca = (akj[i] + I * akj[i]) / 2
        T["T%d+" % i] = (i, sp.expand(cent0 + cv), sp.expand(sig0 + ca))
        T["T%d-" % i] = (i, sp.expand(cent0 - cv), sp.expand(sig0 - ca))
    H = {}
    for i, (vv, aa) in ((1, (v10, a10)), (2, (v20, a20))):
        for s in range(4):
            r = (-I) ** s if rot_bug else I ** s
            H["H%d%d" % (i, s)] = (i, sp.expand(cent0 + r * (vv + I * vv) / 2), sp.expand(sig0 + (-I) ** s * (aa - I * aa) / 2))
    return T, H

QI, PI = {1: q1, 2: q2}, {1: p1, 2: p2}
def parents(i, order, line_sign=1):
    """(name, v(P, C_i), a(P, C_i)) from C_i's own Prop. 5.4 data."""
    out = [("line", -QI[i] * I, -line_sign * PI[i])]
    j = 3 - i
    if (order == "q1>q2" and i == 1) or (order == "q1<q2" and i == 2):
        # C_j is a Farey parent of C_i; p1/q1 > p2/q2, so C1 is C2's larger parent, C2 is C1's smaller parent
        if i == 1: out.append(("C2", -q1 + q2 * I, p2 - p1 * I))      # v20(C1), a20(C1)
        else:      out.append(("C1", q2 + q1 * I, p1 + p2 * I))      # v10(C2), a10(C2)
    return out

def relations(A, B, order, line_sign=1):
    (ci, cA, sA), (cj, cB, sB) = A, B
    out = []
    if ci == cj:
        d, e = cB - cA, sB - sA
        for (nm, v, a) in parents(ci, order, line_sign):
            for t in (1, -1):
                if zero(d - t * v) and zero(e - t * a): out.append("L(%s)" % nm)
                if zero(d - t * I * v) and zero(e + t * I * a): out.append("R(%s)" % nm)
        return out
    par = 2 if order == "q1>q2" else 1; ch = 3 - par
    vpc = [(v, a) for (nm, v, a) in parents(ch, order) if nm == "C%d" % par][0]
    (cP, sP), (cC, sC) = ((cA, sA), (cB, sB)) if ci == par else ((cB, sB), (cA, sA))
    for s in range(4):
        if zero((cP - cC) - I ** s * (vpc[0] + I * vpc[0]) / 2) and zero((sP - sC) - (-I) ** s * (vpc[1] - I * vpc[1]) / 2):
            out.append("S(s=%d)" % s)
    return out

def table(T, H, line_sign=1):
    tb = {}
    for order in ("q1>q2", "q1<q2"):
        for h in sorted(H):
            for t in sorted(T):
                r = relations(H[h], T[t], order, line_sign)
                if r: tb[(order, h, t)] = r
    return tb

# ---------------- z3 step B ----------------
Q1, Q2, TT = z3.Ints("q1 q2 t"); Qz = Q1 + Q2
def lin(e):
    e = sp.expand(e); assert not (e.free_symbols & {p1, p2}), e
    P_ = sp.Poly(e, q1, q2); assert P_.total_degree() <= 1
    c = dict(P_.terms())
    def iv(x):
        x = sp.nsimplify(x); assert x.is_integer, (e, x); return int(x)
    return iv(c.get((1, 0), 0)) * Q1 + iv(c.get((0, 1), 0)) * Q2 + iv(c.get((0, 0), 0))
def blk(n, s):
    x, y = s
    return {"T1+": z3.And(x >= 0, x < Q1, y >= 0, y < Q1), "T1-": z3.And(x >= Q2, x < Qz, y >= Q2, y < Qz),
            "T2+": z3.And(x >= Q1, x < Qz, y >= 0, y < Q2), "T2-": z3.And(x >= 0, x < Q2, y >= Q1, y < Qz)}[n]
def inF(s): return z3.And(s[0] >= 0, s[0] < Qz, s[1] >= 0, s[1] < Qz)
def inH(Hd, n, s):
    i, c, _ = Hd[n]; o = c - QI[i] * (1 + I) / 2; side = Q1 if i == 1 else Q2
    ox, oy = lin(sp.re(o)), lin(sp.im(o))
    return z3.And(s[0] - ox >= 0, s[0] - ox < side, s[1] - oy >= 0, s[1] - oy < side)
SIDES = {"bottom": (TT, 0), "top": (TT, Qz), "left": (0, TT), "right": (Qz, TT)}
def sqs(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]   # NE NW SW SE
DIAG = ((0, 2), (1, 3), (2, 0), (3, 1))
SAME = lambda x: z3.Or(z3.And(x[0] == Q1, x[1] == 0), z3.And(x[0] == Q2, x[1] == Qz))
OPP = lambda x: z3.Or(z3.And(x[0] == 0, x[1] == Q1), z3.And(x[0] == Qz, x[1] == Q2))

def stepB(T, H, tb, excl=SAME, only=None):
    """list of realisable (order, H, T) unrelated pairs at boundary vertices x with excl(x) false."""
    hits = []
    for order in ("q1>q2", "q1<q2"):
        base = [Q1 >= 1, Q2 >= 1, (Q1 > Q2) if order == "q1>q2" else (Q1 < Q2), TT >= 1, TT <= Qz - 1]
        for hn in sorted(H):
            for tn in sorted(T):
                if (order, hn, tn) in tb: continue
                if only is not None and (order, hn, tn) != only: continue
                for sn, x in SIDES.items():
                    sq = sqs(x)
                    for (ia, ib) in DIAG:
                        s = z3.Solver()
                        s.add(*base, inF(sq[ia]), blk(tn, sq[ia]), z3.Not(inF(sq[ib])), inH(H, hn, sq[ib]), z3.Not(excl(x)))
                        if s.check() == z3.sat: hits.append((order, hn, tn, sn, ia, ib, s.model())); break
                    if hits and hits[-1][:3] == (order, hn, tn): break
    return hits

def main():
    ok = True
    T, H = build()
    # G: geometry of the blocks
    geo = {"T1+": q1 * (1 + I) / 2, "T1-": (q2 + q) * (1 + I) / 2, "T2+": (q1 + q) / 2 + q2 * I / 2, "T2-": q2 / 2 + (q1 + q) * I / 2}
    g = all(zero(T[n][1] - geo[n]) for n in geo)
    print("G  block centroids from e.lattice.induct + Def. 9.3 equal the Lemma 4.1 block centres:", g); ok &= g
    # H corners integral and linear
    for n in sorted(H):
        i, c, s_ = H[n]; o = sp.expand(c - QI[i] * (1 + I) / 2)
        print("   %s: circle C%d, lower-left corner %s, slope %s" % (n, i, (sp.re(o), sp.im(o)), sp.simplify(s_.subs(SUB))))
    tb = table(T, H)
    for order in ("q1>q2", "q1<q2"):
        print("T  my table, order %s:" % order, sorted((h, t, tuple(r)) for (o, h, t), r in tb.items() if o == order))
    # compare with sssym's printed table
    L24 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L24", "sssym.log")
    theirs = {}
    for line in open(L24):
        if line.startswith("order "):
            order = line.split()[1].rstrip(":")
            for (h, t, r) in ast.literal_eval(line.split("pairs: ", 1)[1]): theirs[(order, h, t)] = r
    sub_ = set(theirs) <= set(tb); eq = set(theirs) == set(tb)
    print("T  sssym's 20 table entries are all genuine relations in my derivation: %s; tables equal: %s" % (sub_, eq))
    ok &= sub_
    extra = sorted(set(tb) - set(theirs))
    if extra: print("   relations I find that sssym does not list:", [(k, tb[k]) for k in extra])
    # B
    hits = stepB(T, H, tb)
    print("B  z3 with my table: unrelated diagonal pairs at non-corner boundary vertices other than the same-sign ends:", len(hits))
    ok &= not hits
    hits_t = stepB(T, H, {k: v for k, v in tb.items() if k in theirs})
    print("B' z3 with sssym's table restricted to entries I confirm:", len(hits_t)); ok &= not hits_t
    # M1: drop each table entry
    caught = 0
    for k in sorted(tb):
        tb2 = {kk: vv for kk, vv in tb.items() if kk != k}
        if stepB(T, H, tb2, only=k): caught += 1
    print("M1 dropping one table entry makes step B sat: %d of %d" % (caught, len(tb)))
    # M2: excluding the opposite-sign ends instead of the same-sign ones must be sat (the real failures)
    h2 = stepB(T, H, tb, excl=OPP)
    print("M2 excluding the OPPOSITE-sign ends instead: sat cases %d (expected > 0); at:" % len(h2),
          sorted({(o, hn, tn) for (o, hn, tn, *_r) in h2}))
    m = h2[0][-1]; print("   witness:", h2[0][:6], {str(d): m[d] for d in m.decls()})
    ok &= len(h2) > 0
    # M3: printed a30 = -p i: e.lattice.induct system inconsistent
    c_ok = build(consistency_only=True); c3 = build(a30=-p * I, consistency_only=True)
    print("M3 Lemma 5.1(b) (sums vanish) with the corrected a30 = -p: %s; with the printed a30 = -p i: %s" % (c_ok, c3))
    T3, H3 = build(a30=-p * I); tb3 = table(T3, H3); h3 = stepB(T3, H3, tb3)
    print("   and with the printed a30 the table has %d entries and step B has %d sat cases" % (len(tb3), len(h3)))
    ok &= c_ok and not c3 and len(h3) > 0
    # M4: wrong rotation of the placements
    T4, H4 = build(rot_bug=True)
    try:
        tb4 = table(T4, H4); h4 = stepB(T4, H4, tb4)
        print("M4 placements rotated the wrong way: table size %d, step B sat cases %d" % (len(tb4), len(h4))); ok &= len(h4) > 0
    except AssertionError as e:
        print("M4 placements rotated the wrong way: non-integral/nonlinear placement (caught):", str(e)[:60])
    # M5: line slope sign flipped in the relation test
    tb5 = table(T, H, line_sign=-1); h5 = stepB(T, H, tb5)
    print("M5 line relation with slope +p_i instead of -p_i: table size %d, step B sat cases %d" % (len(tb5), len(h5))); ok &= len(h5) > 0


    print("RESULT", "PASS" if ok else "FAIL")

if __name__ == "__main__":
    main()
