"""R14 sec. 11 addendum: own z3 encoding (nothing imported from lines/) of the semantic edge cases of diamondz3's key:
  E1  can an exit y of a corner x of T_k lie in T_k (as a lattice point)?  (diamondsg then uses the closed form, index -1,
      which z3's ruleinfo never produces)
  E2  can two DIFFERENT rule preimages y -+ v of an exit lie in T_k?  (if not, the rule index is canonical and does not
      depend on the order in which rules are tried)
  E3  the same two questions for f_S = g_{k-1}(. - t) at diamond-owned corners.
All over the integers, k symbolic (k >= 2), unbounded."""
import z3
def A(e): return z3.If(e >= 0, e, -e)
def inT(k, p): a, b = A(p[0]), A(p[1] - k); return z3.And(a <= k, b <= k, a + b - 1 <= k)
def sq(k, s): return z3.And(*[inT(k, (s[0] + i, s[1] + j)) for i in (0, 1) for j in (0, 1)])
def around(x): return [x, (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
k, x1, x2 = z3.Ints("k x1 x2"); x = (x1, x2)
nsq = z3.Sum(*[z3.If(sq(k, s), 1, 0) for s in around(x)])
def isvert(p): return z3.Or(*[sq(k, s) for s in around(p)])
def pre(kk, y):
    vs = [(0, -2 * kk), (kk + 1, kk), (-kk - 1, kk)]
    return [(y[0] - v[0], y[1] - v[1]) for v in vs] + [(y[0] + v[0], y[1] + v[1]) for v in vs]
res = {}
for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    y = (x1 + d[0], x2 + d[1])
    base = [k >= 2, nsq == 1, z3.Not(isvert(y))]
    s = z3.Solver(); s.add(*base, inT(k, y)); res[("E1 exit in T_k", d)] = s.check()
    P = pre(k, y)
    s = z3.Solver(); s.add(*base, z3.Or(*[z3.And(inT(k, P[i]), inT(k, P[j])) for i in range(6) for j in range(i + 1, 6)]))
    res[("E2 two rules land", d)] = s.check()
    for t in ((0, 0), (0, 2)):
        yt = (y[0] - t[0], y[1] - t[1]); Q = pre(k - 1, yt)
        own = z3.Or(*[z3.And(sq(k, s), sq(k - 1, (s[0] - t[0], s[1] - t[1]))) for s in around(x)])
        s = z3.Solver(); s.add(*base, k >= 3, own, z3.Or(*[z3.And(inT(k - 1, Q[i]), inT(k - 1, Q[j])) for i in range(6) for j in range(i + 1, 6)]))
        res[("E3 two rules land for g_{k-1}(.-t), t=%s" % (t,), d)] = s.check()
        s = z3.Solver(); s.add(*base, k >= 3, own, inT(k - 1, yt), z3.Or(*[inT(k - 1, q) for q in Q]))
        res[("E3' y-t in T_{k-1} AND a rule also lands, t=%s" % (t,), d)] = s.check()
for kk, r in res.items(): print(" ", kk, r)
print("RESULT", "PASS" if all(r == z3.unsat for r in res.values()) else "SEE ABOVE")
