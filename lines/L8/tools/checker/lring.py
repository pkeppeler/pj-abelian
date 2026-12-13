"""Exact Python mirror of SandpileL8/Checker/Ring.lean P2 operations (no trimming), and the YTest polynomials."""
Z3 = (0, 0, 0)
def qs_add(x, y): return (x[0]+y[0], x[1]+y[1], x[2]+y[2])
def qs_neg(x): return (-x[0], -x[1], -x[2])
def qs_mul(x, y):
    p0 = x[0]*y[0]; p1 = x[0]*y[1]+x[1]*y[0]; p2 = x[0]*y[2]+x[1]*y[1]+x[2]*y[0]; p3 = x[1]*y[2]+x[2]*y[1]; p4 = x[2]*y[2]
    return (p0+8*p3+8*p4, p1+6*p3+14*p4, p2+p3+7*p4)
def addW(p, q):
    out = []
    for i in range(max(len(p), len(q))):
        if i < len(p) and i < len(q): out.append(qs_add(p[i], q[i]))
        elif i < len(p): out.append(p[i])
        else: out.append(q[i])
    return out
def scaleW(c, p): return [qs_mul(c, x) for x in p]
def mulW(p, q):
    if not p: return []
    return addW(scaleW(p[0], q), [Z3] + mulW(p[1:], q))
def add(P, Q):
    out = []
    for i in range(max(len(P), len(Q))):
        if i < len(P) and i < len(Q): out.append(addW(P[i], Q[i]))
        elif i < len(P): out.append(P[i])
        else: out.append(Q[i])
    return out
def neg(P): return [[qs_neg(x) for x in r] for r in P]
def sub(P, Q): return add(P, neg(Q))
def mulRow(r, Q): return [mulW(r, q) for q in Q]
def mul(P, Q):
    if not P: return []
    return add(mulRow(P[0], Q), [[]] + mul(P[1:], Q))
def const(c): return [[c]]
ONE = (1, 0, 0)
varS = [[], [ONE]]
def pow_(P, n):
    if n == 0: return const(ONE)
    return mul(P, pow_(P, n-1))
def substRow(Qn, Qd, n, r):
    if not r: return []
    return add(mul(const(r[0]), pow_(Qd, n)), mul(Qn, substRow(Qn, Qd, max(n-1, 0), r[1:])))
def subst2(Qn, Qd, n, P):
    if not P: return []
    return add(substRow(Qn, Qd, n, P[0]), mul(varS, subst2(Qn, Qd, n, P[1:])))
def ofInt(k): return (k, 0, 0)
def crossP4(Xa, Ya, Wa, Xb, Yb, Wb, Xc, Yc, Wc, Xd, Yd, Wd):
    return sub(mul(sub(mul(Xb, Wa), mul(Xa, Wb)), sub(mul(Yd, Wc), mul(Yc, Wd))),
               mul(sub(mul(Yb, Wa), mul(Ya, Wb)), sub(mul(Xd, Wc), mul(Xc, Wd))))
def degS(P): return len(P) - 1
def degW(P):
    m = 0
    for r in P: m = max(m, len(r) - 1)
    return m
def toQT(P): return [[(x[0], 2*x[1], 4*x[2]) for x in r] for r in P]
def rowsLe(n, P): return all(len(r) <= n+1 for r in P)
def isZeroP(P): return all(x == Z3 for r in P for x in r)
def colP(j, C): return [[(r[j] if j < len(r) else Z3)] for r in C]
def subst2q(A, B, D, C): return add(add(mul(colP(0, C), A), mul(colP(1, C), B)), mul(colP(2, C), D))
