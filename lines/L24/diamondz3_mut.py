"""L24: non-vacuity checks for diamondz3.py. (a) every non-early key is realised by the z3 encoding at some k >= 41
(beyond the data: the encoding is not vacuous and reproduces diamondsg's keys); (b) every early key is realised at some
k <= 7; (c) a wrong unit beta (0 at (k-1, k)) is refuted by z3 (sat). Usage: python3 diamondz3_mut.py 40"""
import sys, z3
import diamondz3 as Z
cells = Z.collect(int(sys.argv[1])); early = {K for K, dd in cells.items() if max(dd) <= 7}
k = z3.Int("k"); x1, x2 = z3.Int("x1"), z3.Int("x2"); x = (x1, x2); mine = (z3.Int("m1"), z3.Int("m2"))
ar = Z.around(x)
corner = [k >= 2, z3.Sum(*[z3.If(Z.sqT(k, q), 1, 0) for q in ar]) == 1,
          z3.Or(*[z3.And(mine[0] == q[0], mine[1] == q[1], Z.sqT(k, q)) for q in ar])]
def comps(n, d):
    y = (x1 + d[0], x2 + d[1]); gi, gs, gp, _ = Z.ruleinfo(k, y)
    a1, a2 = Z.zabs(x1), Z.zabs(x2 - k); endz = lambda a: z3.If(a >= k - 3, a - k, 99)
    c = [Z.zsgn(x1), Z.zsgn(x2 - k), a1 + a2 - k, endz(a1), endz(a2), x1 % 2, k % 2, gi, gs, gp]
    if n in ("Dlo", "Dhi"):
        t = (0, 0) if n == "Dlo" else (0, 2); yt = (y[0] - t[0], y[1] - t[1])
        Gi, Gs, Gp, _ = Z.ruleinfo(k - 1, yt); yin = Z.inT(k - 1, yt)
        c += [z3.If(yin, -1, Gi), z3.If(yin, Z.zsgn(yt[0]), Gs), z3.If(yin, (yt[0] - yt[1]) % 2, Gp)]
    else: c += [z3.IntVal(0)] * 3
    return corner + [z3.Not(Z.isvert(k, y)), Z.piece_has(k, n, mine)], c
def enc(K):
    e1 = 99 if K[4] == "gen" else K[4]; e2 = 99 if K[5] == "gen" else K[5]
    return [K[1], K[2], K[3], e1, e2, K[7], K[8], K[9][0], K[9][1], K[9][2], K[10][0], K[10][1], K[10][2]]
na = nb = bad = 0
for K in cells:
    base, c = comps(K[0], K[6])
    isK = z3.And(*[a == v for a, v in zip(c, enc(K))])
    s = z3.Solver(); s.add(*base, isK)
    if K in early: s.add(k <= 7)
    else: s.add(k >= 41)                     # also: every non-early key really occurs beyond the data range
    r = s.check(); na += 1
    if r != z3.sat: bad += 1; print("  not satisfiable:", K, r)
print("(a/b) each key satisfiable (non-early at some k >= 41, early at some k <= 7): %d keys, %d failures" % (na, bad))
s = z3.Solver(); c0 = (k - 1, k); v = Z.V4(c0)
def gTz(z):
    dd = z[0] - z[1]; A = Z.zabs(z[0]); return A * (A - 1) / 2 - (dd * dd - (dd % 2)) / 4
s.add(k >= 2, gTz(v[3]) - gTz(v[1]) - gTz(v[2]) + gTz(v[0]) != 0)
print("(c) wrong beta (0 at (k-1,k)) refuted:", s.check())
print("RESULT", "PASS" if bad == 0 and s.check() == z3.sat else "FAIL")
