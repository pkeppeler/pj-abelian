r"""L24: machine proof (z3, linear integer arithmetic, all k) of the facts diamondsg.py only range-checked:
 P1  the six pieces cover T_k, D_lo ∩ D_hi = T_{k-2} + (0,2), no unit square lies in another piece, k >= 3;
 (k = 2, and P3 at k = 2, are one finite computation, done exactly by diamondsg.py);
 P2  every exit y of every corner of T_k reaches T_k by one Lemma 4.5 rule (so g_k(y) has a single-rule formula);
 P3  no corner square lies in two pieces (one owner);
 P4  KEY COMPLETENESS: for every k >= 2, every (corner, exit) has a key in the finite list S found by diamondsg to KMAX;
 P5  the 'early' keys (seen only at k <= 7) occur at no k >= 8;
 P6  on each 1-D key, x1 = alpha k + beta at every occurrence, for all k (alpha, beta fitted from the data).
The key is encoded exactly as in diamondsg.py (same rule order, same sign / parity / end-flag conventions). Each claim is
stated as "there is a counterexample" and z3 returns unsat. Then, with the interpolation step of diamondsg.py
(dev is a polynomial in (x1, k) on each key: degree <= 2 for diamond owners, <= 3 for unit owners because the unit's
affine fit has k-dependent slope; 2-D keys (diamond-owned) need a 3x3 grid, 1-D keys 4 values of k), every corner of
every T_k has dev = 0: no range check is left.
Also proved here symbolically (sympy-free, by hand, recorded in LAP 8.5): G_{D_lo} = g_{k-1} and
G_{D_hi} = g_{k-1}(x - (0,2)) + x1 - x2 + 1 on the pieces; unit fit consistency = the mixed second difference, P7 below.
 P7  for all k >= 2, the mixed second difference of g_k on the unit square at (k-1,k), (k-1,k-1), (-k,k), (-k,k-1) is
     1, 0, 0, 1 (closed form, the four vertices' x1 - x2 and signs are fixed, so it is a polynomial identity in k:
     checked with z3 over the integers, k >= 2).
Usage: python3 diamondz3.py KMAX   (KMAX >= 40)"""
import sys
from collections import defaultdict
import z3
import diamondsg as D

def zabs(e): return z3.If(e >= 0, e, -e)
def zsgn(e): return z3.If(e > 0, 1, z3.If(e < 0, -1, 0))
def inT(k, p):
    a, b = zabs(p[0]), zabs(p[1] - k)
    return z3.And(a <= k, b <= k, a + b - 1 <= k)
def V4(s): return [(s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1)]
def sqT(k, s): return z3.And(*[inT(k, v) for v in V4(s)])
def around(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
def isvert(k, x): return z3.Or(*[sqT(k, s) for s in around(x)])
def ruleinfo(k, y):
    """z3 terms (index, sign z1, parity of z1 - z2, ok) mirroring diamondsg.g for y outside T_k."""
    cands = []
    for i, (v, a, b) in enumerate([((0, -2 * k), None, None), ((k + 1, k), None, None), ((-k - 1, k), None, None)]):
        cands.append((2 * i, (y[0] - v[0], y[1] - v[1])))
        cands.append((2 * i + 1, (y[0] + v[0], y[1] + v[1])))
    idx = z3.IntVal(-99); sg = z3.IntVal(-99); par = z3.IntVal(-99)
    for (i, z) in reversed(cands):
        c = inT(k, z)
        idx = z3.If(c, i, idx); sg = z3.If(c, zsgn(z[0]), sg); par = z3.If(c, (z[0] - z[1]) % 2, par)
    ok = z3.Or(*[inT(k, z) for (_, z) in cands])
    return idx, sg, par, ok

PIECES = ["Dlo", "Dhi", "U(+,0)", "U(+,-1)", "U(-,0)", "U(-,-1)"]
def piece_has(k, name, s):
    if name == "Dlo": return sqT(k - 1, s)
    if name == "Dhi": return sqT(k - 1, (s[0], s[1] - 2))
    c = {"U(+,0)": (k - 1, k), "U(+,-1)": (k - 1, k - 1), "U(-,0)": (-k, k), "U(-,-1)": (-k, k - 1)}[name]
    return z3.And(s[0] == c[0], s[1] == c[1])

def solve(cons, what):
    s = z3.Solver(); s.add(*cons); r = s.check()
    ok = r == z3.unsat
    print("  %-70s %s" % (what, "unsat [proved]" if ok else str(r) + " " + str(s.model() if r == z3.sat else "")))
    return ok

def collect(KMAX):
    cells = defaultdict(dict)
    for k in range(2, KMAX + 1):
        P = D.pieces(k); Tsq = D.sqset(k)
        verts = {v for s in Tsq for v in D.V4(s)}
        for x in verts:
            mine = [s for s in ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)) if s in Tsq]
            if len(mine) != 1: continue
            (n, sq, G, _), = [p for p in P if mine[0] in p[1]]
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                y = (x[0] + d[0], x[1] + d[1])
                if y in verts: continue
                gy = D.g(k, y); Gy = G(y)
                assert Gy[0] == gy[0]
                a1, a2 = abs(x[0]), abs(x[1] - k)
                end = lambda a: a - k if a >= k - 3 else "gen"
                key = (n, (x[0] > 0) - (x[0] < 0), (x[1] > k) - (x[1] < k), a1 + a2 - k, end(a1), end(a2), d,
                       x[0] % 2, k % 2, gy[1:], Gy[1:])
                cells[key].setdefault(k, set()).add(x[0])
    return cells

def main():
    KMAX = int(sys.argv[1]); ok = True
    cells = collect(KMAX)
    early = {K for K, dd in cells.items() if max(dd) <= 7}
    print("keys from the data, k <= %d: %d (early, max k <= 7: %d)" % (KMAX, len(cells), len(early)))
    st1 = st2 = 0
    k = z3.Int("k"); x1, x2 = z3.Int("x1"), z3.Int("x2"); x = (x1, x2)
    # P1
    s1, s2 = z3.Int("s1"), z3.Int("s2"); s = (s1, s2)
    inpieces = [piece_has(k, n, s) for n in PIECES]
    cnt = z3.Sum(*[z3.If(c, 1, 0) for c in inpieces])
    twin = sqT(k - 2, (s1, s2 - 2))
    ok &= solve([k >= 3, sqT(k, s) != z3.Or(*inpieces)], "P1a pieces cover T_k exactly (no square outside T_k)")
    ok &= solve([k >= 3, z3.And(inpieces[0], inpieces[1]) != twin], "P1b D_lo ∩ D_hi = T_{k-2} + (0,2)")
    ok &= solve([k >= 3, cnt >= 2, z3.Not(z3.And(inpieces[0], inpieces[1], cnt == 2))], "P1c no other overlaps (units disjoint from all)")
    # corner and exit
    ar = around(x)
    nT = z3.Sum(*[z3.If(sqT(k, q), 1, 0) for q in ar])
    corner = [k >= 2, nT == 1]
    mine = (z3.Int("m1"), z3.Int("m2"))
    corner.append(z3.Or(*[z3.And(mine[0] == q[0], mine[1] == q[1], sqT(k, q)) for q in ar]))
    owncnt = z3.Sum(*[z3.If(piece_has(k, n, mine), 1, 0) for n in PIECES])
    ok &= solve(corner + [k >= 3, owncnt != 1], "P3 every corner square has exactly one owner (k >= 3)")
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        y = (x1 + d[0], x2 + d[1])
        ex = corner + [z3.Not(isvert(k, y))]
        gi, gs, gp, gok = ruleinfo(k, y)
        ok &= solve(ex + [z3.Not(gok)], "P2 exit %s reaches T_k by one rule" % (d,))
        a1, a2 = zabs(x1), zabs(x2 - k)
        endz = lambda a: z3.If(a >= k - 3, a - k, 99)
        comps_common = [zsgn(x1), zsgn(x2 - k), a1 + a2 - k, endz(a1), endz(a2), x1 % 2, k % 2, gi, gs, gp]
        for n in PIECES:
            own = piece_has(k, n, mine)
            if n in ("Dlo", "Dhi"):
                t = (0, 0) if n == "Dlo" else (0, 2)
                Gi, Gs, Gp, Gok = ruleinfo(k - 1, (y[0] - t[0], y[1] - t[1]))
                # inside T_{k-1}+t the closed form is used with index -1
                yin = inT(k - 1, (y[0] - t[0], y[1] - t[1]))
                Gi = z3.If(yin, -1, Gi); Gs = z3.If(yin, zsgn(y[0] - t[0]), Gs); Gp = z3.If(yin, (y[0] - t[0] - y[1] + t[1]) % 2, Gp)
                extra = [z3.Or(yin, Gok)]
            else:
                Gi, Gs, Gp = z3.IntVal(0), z3.IntVal(0), z3.IntVal(0); extra = []
            comps = comps_common + [Gi, Gs, Gp]
            def enc(K):
                e1 = 99 if K[4] == "gen" else K[4]; e2 = 99 if K[5] == "gen" else K[5]
                return [K[1], K[2], K[3], e1, e2, K[7], K[8], K[9][0], K[9][1], K[9][2], K[10][0], K[10][1], K[10][2]]
            known = [K for K in cells if K[0] == n and K[6] == d]
            base = ex + [own]
            if n in ("Dlo", "Dhi"):
                ok &= solve(base + [z3.Not(z3.And(*extra))], "P2' %s exit %s: f_S(y - t) reaches T_{k-1} in one rule" % (n, d))
            notin = [z3.Not(z3.And(*[c == v for c, v in zip(comps, enc(K))])) for K in known]
            ok &= solve(base + notin, "P4 %s exit %s: key in the list (%d keys)" % (n, d, len(known)))
            for K in known:
                isK = z3.And(*[c == v for c, v in zip(comps, enc(K))])
                if K in early:
                    ok &= solve(base + [isK, k >= 8], "P5 early key %s %s ... absent for k >= 8" % (n, d))
                dd = cells[K]
                if K not in early and all(len(v) == 1 for v in dd.values()):
                    ks = sorted(dd); k0, kk1 = ks[0], ks[1]
                    xa, xb = next(iter(dd[k0])), next(iter(dd[kk1]))
                    al = (xb - xa) // (kk1 - k0); be = xa - al * k0
                    good = all(next(iter(dd[q])) == al * q + be for q in ks) and (xb - xa) % (kk1 - k0) == 0
                    if not good: ok = False; print("  1-D key not affine in data", K)
                    ok &= solve(base + [isK, x1 != al * k + be], "P6 1-D key x1 = %d k + %d (%s %s)" % (al, be, n, d))
                    if len(ks) < 4: ok = False; print("  1-D key with < 4 values of k", K)
                    st1 += 1
                if K not in early and not all(len(v) == 1 for v in dd.values()):
                    # 2-D key: must be diamond-owned (dev of degree <= 2) and carry a 3x3 grid on the parity sublattice
                    e1_, e2_ = K[7], K[8]
                    pts = {((a - e1_) // 2, (q - e2_) // 2) for q, xs in dd.items() for a in xs}
                    grid = any(all((m + i, nn + j) in pts for i in range(3) for j in range(3)) for (m, nn) in pts)
                    if not (grid and n in ("Dlo", "Dhi")): ok = False; print("  2-D key without 3x3 grid or unit-owned", K)
                    st2 += 1
    # P7 mixed differences (nonlinear in k: z3 nonlinear integer arithmetic on fixed-parity closed forms)
    print("non-early keys: 1-D (4+ values of k, x1 affine in k: P6) %d, 2-D (diamond-owned, 3x3 grid) %d" % (st1, st2))
    def gTz(z):
        dd = z[0] - z[1]; A = zabs(z[0])
        return A * (A - 1) / 2 - (dd * dd - (dd % 2)) / 4
    for c, beta in (((k - 1, k), 1), ((k - 1, k - 1), 0), ((-k, k), 0), ((-k, k - 1), 1)):
        v = V4(c)
        mixed = gTz(v[3]) - gTz(v[1]) - gTz(v[2]) + gTz(v[0])
        ok &= solve([k >= 2, mixed != beta], "P7 mixed difference of g_k on unit square at %s = %d" % (str(c), beta))
    print("RESULT", "PASS" if ok else "FAIL", " KMAX =", KMAX)

if __name__ == "__main__":
    main()
