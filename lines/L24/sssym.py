r"""L24: (SS) proved: at a Ford tile F (c > 4), every L25/L26 9.6D-failure vertex x of an S-adjacent placement at which F
owns exactly two squares is a SAME-SIGN seam end, (q1, 0) or (q2, q) in Annals' sec. 4 frame (E2/E4 in L23 10.14's
frame). Hence every actual Ford corner configuration (F, P, x) is at a same-sign end.

Frame and data (as lesym.py): F = [0,q]^2, C0 = C_pq, C1 = C_{p1 q1}, C2 = C_{p2 q2}, line C3; p1 q2 - p2 q1 = 1,
q1, q2 >= 1, q1 != q2 (c > 4). Blocks (L23 9.6): T1+ = [0,q1]^2, T1- = [q2,q]^2, T2+ = [q1,q] x [0,q2],
T2- = [0,q2] x [q1,q], with Def. 9.3 centroids/slopes from Prop. 5.4's v10, v20, v30, a10, a20 and Lemma 5.1 (a), (b). (a30 is not read: the
a-data come from a10, a20 and sum a = 0, so the a30 erratum is not exercised here; lesym.py exercises it. R15 SS-4.)
The eight S-adjacent placements H(i, s) (i = 1, 2; s = 0..3), exactly as L26 cmp_df.placements / L25 lemma96 build
them: circle C_i, centroid cent0 + i^s (v_i0 + i v_i0)/2, slope sig0 + (-i)^s (a_i0 - i a_i0)/2, squares = the Ford tile
[0,q_i)^2 of C_i translated to that centroid. No flip rule is used for the placements.
Relations (L25 W.rel = annals_web.relation + L*), only the positive ones are needed:
  L via the line: same circle C_i, offset +-v(line, C_i) = +-(0, q_i), slope +-a(line, C_i) = +-(p_i, 0) (Prop. 5.4 for
    C_i; for a unit C_i this is L*, lattice Z^2);
  L via the other Ford parent: same circle C_i, C_j a parent of C_i (q_j < q_i), offset +-v(C_j, C_i), slope +-a(C_j, C_i),
    with v(C2, C1) = v21, v(C1, C2) = i v21 (Lemma 5.1(c), up to the common sign of 5.1(d), which the +- absorbs);
  S: circles C_P (parent) and C_C: cent(P-piece) - cent(C-piece) = i^s v(P,C)(1+i)/2, slope difference
    (-i)^s a(P,C)(1-i)/2 (annals_web.relation's S test).
Step A (sympy): the table of (H(i,s), T_j^+-) pairs with a positive relation, as identities in (p1, q1, p2, q2), for the
  order q1 > q2 and for q1 < q2 (the order decides which Ford parent is a parent of the other).
Step B (z3, linear integer arithmetic): for each order, there is no (q1, q2), side, vertex x = non-corner boundary point,
  diagonal pair (inside square s_a of F, outside square s_b), placement H owning s_b, block T owning s_a, with (H, T)
  NOT in the table, unless x is a same-sign end. (Inside squares on dF have one owner: the overlap is T1+ ∩ T1- on [q2,q1)^2
  when q1 > q2, and T2+ ∩ T2- on [q1,q2)^2 when q1 < q2, interior in both cases; the query quantifies over all owners anyway.)
Non-vacuity: with the same-sign ends not excluded the query is sat (they are the real failures); deleting any single
  table entry that the boundary uses makes it sat.
c = 4 (q1 = q2 = 1): finite, intrinsic to F; `ssexplore`-style census in sscheck.py.
Usage: python3 sssym.py"""
import itertools
import sympy as sp
import z3

p1, q1, p2, q2 = sp.symbols('p1 q1 p2 q2', integer=True, positive=True)
p, q = p1 + p2, q1 + q2
I = sp.I
REL = {p1: (1 + p2 * q1) / q2}

def zero(e): return sp.simplify(sp.expand(e).subs(REL)) == 0

v10, v20, v30 = q + q1 * I, -q + q2 * I, -q * I
a10, a20, a30 = p1 + p * I, p2 - p * I, -p
V = sp.symbols('V21 V32 V13'); Av = sp.symbols('A21 A32 A13')
sv = sp.solve([v10 - (V[2] - I * V[0]), v20 - (V[0] - I * V[1]), V[0] + V[1] + V[2]], V, dict=True)[0]
sa = sp.solve([a10 - (Av[2] + I * Av[0]), a20 - (Av[0] + I * Av[1]), Av[0] + Av[1] + Av[2]], Av, dict=True)[0]
v = {(2, 1): sv[V[0]], (3, 2): sv[V[1]], (1, 3): sv[V[2]]}
a = {(2, 1): sa[Av[0]], (3, 2): sa[Av[1]], (1, 3): sa[Av[2]]}
cent0 = q * (1 + I) / 2; sig0 = p * (1 + I) / 2
QI = {1: q1, 2: q2}; PI = {1: p1, 2: p2}
VI0 = {1: (v10, a10), 2: (v20, a20)}

T = {}
for i, (j, k) in ((1, (2, 3)), (2, (3, 1))):
    cv = (v[(k, j)] - I * v[(k, j)]) / 2; ca = (a[(k, j)] + I * a[(k, j)]) / 2
    T["T%d+" % i] = (i, sp.expand(cent0 + cv), sp.expand(sig0 + ca)); T["T%d-" % i] = (i, sp.expand(cent0 - cv), sp.expand(sig0 - ca))
H = {}
for i in (1, 2):
    vv, aa = VI0[i]
    for s in range(4):
        H["H%d%d" % (i, s)] = (i, sp.expand(cent0 + I**s * (vv + I * vv) / 2), sp.expand(sig0 + (-I)**s * (aa - I * aa) / 2))

def vpc(P, C):
    """(v(P,C), a(P,C)) for Ford parents P, C in {1, 2}: v(C2,C1) = v21; v(C1,C2) = i v21 (sign absorbed)."""
    if (P, C) == (2, 1): return v[(2, 1)], a[(2, 1)]
    return I * v[(2, 1)], -I * a[(2, 1)]

def relations(h, t, order):
    """positive relations between placement h and block t (order: 'q1>q2' or 'q1<q2')."""
    (ci, ch, sh), (cj, ct, st_) = H[h], T[t]
    out = []
    if ci == cj:
        d, e = ct - ch, st_ - sh
        for sg in (1, -1):
            if zero(d - sg * (-QI[ci] * I)) and zero(e - sg * (-PI[ci])): out.append("L(line)")
        other = 3 - ci
        if (order == "q1>q2" and other == 2 and ci == 1) or (order == "q1<q2" and other == 1 and ci == 2):
            vv, aa = vpc(other, ci)
            for sg in (1, -1):
                if zero(d - sg * vv) and zero(e - sg * aa): out.append("L(other)")
    else:
        P = 2 if order == "q1>q2" else 1; C = 3 - P
        vv, aa = vpc(P, C)
        (cP, sP), (cC, sC) = ((ch, sh), (ct, st_)) if ci == P else ((ct, st_), (ch, sh))
        for s in range(4):
            if zero((cP - cC) - I**s * vv * (1 + I) / 2) and zero((sP - sC) - (-I)**s * aa * (1 - I) / 2):
                out.append("S(s=%d)" % s)
    return out

def main():
    ok = True
    table = {}
    for order in ("q1>q2", "q1<q2"):
        for h in sorted(H):
            for t in sorted(T):
                r = relations(h, t, order)
                if r: table[(order, h, t)] = r
        print("order %s: related (H, T) pairs: %s" % (order, sorted((h, t, tuple(r)) for (o, h, t), r in table.items() if o == order)))
    # ---- step B: z3 over positions
    Q1, Q2, tt = z3.Ints("q1 q2 t")
    Qz = Q1 + Q2
    def lin(expr):
        """sympy expression linear in q1, q2 (and integer) -> z3 term (asserts no p's)."""
        e = sp.expand(expr)
        assert not (e.free_symbols & {p1, p2}), e
        P_ = sp.Poly(e, q1, q2)
        assert P_.total_degree() <= 1
        cs = dict(P_.terms())
        def cv(c):
            c = sp.nsimplify(c); assert c.is_integer, (expr, c); return int(c)
        return cv(cs.get((1, 0), 0)) * Q1 + cv(cs.get((0, 1), 0)) * Q2 + cv(cs.get((0, 0), 0))
    def blk(name, s):
        x, y = s
        return {"T1+": z3.And(x >= 0, x < Q1, y >= 0, y < Q1), "T1-": z3.And(x >= Q2, x < Qz, y >= Q2, y < Qz),
                "T2+": z3.And(x >= Q1, x < Qz, y >= 0, y < Q2), "T2-": z3.And(x >= 0, x < Q2, y >= Q1, y < Qz)}[name]
    def inF(s): return z3.And(s[0] >= 0, s[0] < Qz, s[1] >= 0, s[1] < Qz)
    def inH(hn, s):
        i, c, _ = H[hn]
        o = c - QI[i] * (1 + I) / 2
        ox, oy = lin(sp.re(o)), lin(sp.im(o))
        return z3.And(s[0] - ox >= 0, s[0] - ox < (Q1 if i == 1 else Q2), s[1] - oy >= 0, s[1] - oy < (Q1 if i == 1 else Q2))
    sides = {"bottom": (tt, 0), "top": (tt, Qz), "left": (0, tt), "right": (Qz, tt)}
    DIAGS = ((0, 2), (1, 3), (2, 0), (3, 1))
    def sqs(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    nq = 0; fails = []
    sat_with_ends = 0
    for order in ("q1>q2", "q1<q2"):
        base = [Q1 >= 1, Q2 >= 1, Q1 > Q2 if order == "q1>q2" else Q1 < Q2, tt >= 1, tt <= Qz - 1]
        for sn, x in sides.items():
            sq = sqs(x)
            notend = z3.Not(z3.Or(z3.And(x[0] == Q1, x[1] == 0), z3.And(x[0] == Q2, x[1] == Qz)))
            for (ia, ib) in DIAGS:
                for hn in sorted(H):
                    for tn in sorted(T):
                        if (order, hn, tn) in table: continue
                        cons = base + [inF(sq[ia]), blk(tn, sq[ia]), z3.Not(inF(sq[ib])), inH(hn, sq[ib])]
                        s1 = z3.Solver(); s1.add(*cons, notend); r = s1.check(); nq += 1
                        if r != z3.unsat: fails.append((order, sn, ia, ib, hn, tn, r, s1.model() if r == z3.sat else None))
                        s2 = z3.Solver(); s2.add(*cons)
                        if s2.check() == z3.sat: sat_with_ends += 1
    print("step B: %d z3 queries (unrelated (H, T) pairs at non-end boundary vertices), counterexamples: %d" % (nq, len(fails)))
    for f in fails[:8]: print("   ", f)
    ok &= not fails
    print("non-vacuity: unrelated pairs realised when the same-sign ends are allowed: %d (expected > 0)" % sat_with_ends)
    ok &= sat_with_ends > 0
    # non-vacuity 2: drop each table entry that some boundary configuration uses -> sat
    used = 0; caught = 0
    for (order, hn, tn) in sorted(table):
        base = [Q1 >= 1, Q2 >= 1, Q1 > Q2 if order == "q1>q2" else Q1 < Q2, tt >= 1, tt <= Qz - 1]
        hit = False
        for sn, x in sides.items():
            sq = sqs(x)
            notend = z3.Not(z3.Or(z3.And(x[0] == Q1, x[1] == 0), z3.And(x[0] == Q2, x[1] == Qz)))
            for (ia, ib) in DIAGS:
                s_ = z3.Solver(); s_.add(*base, inF(sq[ia]), blk(tn, sq[ia]), z3.Not(inF(sq[ib])), inH(hn, sq[ib]), notend)
                if s_.check() == z3.sat: hit = True
        used += 1; caught += hit
    print("non-vacuity: table entries whose deletion breaks step B: %d of %d" % (caught, used))
    print("RESULT", "PASS" if ok else "FAIL")

if __name__ == "__main__":
    main()
