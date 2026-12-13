"""Referee 10: errata (D) of the Annals (arXiv 1309.3267v4), sec. 5.3 and Def. 9.3. Self-contained.

1. Base a-vectors. Run the sec. 5.3 recursion (successor rule for v and a) from the base quadruple
   ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1)) with z = 0 and test, for every proper quadruple with c_0 <= K,
     (5.1d)  2 v_kj a_kj = w_k + w_j      for the parent pairs,
     (5.x)   a_i0 = A_{C0} v_i0           with a_i0 from (5.1b) a_10 = a_13 + i a_21 etc.
   for (P) the printed base a(C3,C2)=1, a(C2,C1)=z, a(C1,C3)=-1-z and (F) a(C3,C2)=-1, a(C2,C1)=1+z+i, a(C1,C3)=-z-i.
   Also the paper's well-definedness remark: the successor of the base quadruple for z is the base quadruple for z-i.
2. v(C,C') well defined? Collect every value the recursion assigns to each ordered tangent pair (parent pairs of every
   quadruple, and child-parent pairs v_i0 by (5.1b), v_0i = i v_i0 by (5.1c)) and report conflicts.
3. Def. 9.3 unit odometer: for C = (1,1+2z) the mixed difference h(0)+h(1+i)-h(1)-h(i) of any integer function with
   quadratic part (1/2) x^t A_C x is the off-diagonal entry of A_C, i.e. Im(z), not Im(z)/2 (also checked on the
   toppled odometers in ref10_web.py: 'unit subodometer twist == Im(z)').
Usage: python3 ref10_errata.py K
"""
import sys
from fractions import Fraction as Fr
from collections import defaultdict

def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, b): return (a[0] - b[0], a[1] - b[1])
def gk(k, a): return (k * a[0], k * a[1])
I = (0, 1); MI = (0, -1)

def Av(C, v):
    c, w = C
    return (Fr((1 + w[0]) * v[0] + w[1] * v[1], 2 * c), Fr(w[1] * v[0] + (1 - w[0]) * v[1], 2 * c))

def soddy(C1, C0, C2, C3):
    return (2 * (C0[0] + C2[0] + C3[0]) - C1[0], gs(gk(2, ga(ga(C0[1], C2[1]), C3[1])), C1[1]))

def run(K, base_a, label):
    z = (0, 0)
    C0 = (1, (1, 0)); C1 = (1, (1, 2)); C2 = (0, (1, 0)); C3 = (0, (-1, 0))
    v = {(C3, C2): (0, 0), (C2, C1): (1, 0), (C1, C3): (-1, 0)}
    a = {(C3, C2): base_a[0], (C2, C1): base_a[1], (C1, C3): base_a[2]}
    todo = [(C0, C1, C2, C3)]
    fails = defaultdict(int); first = {}; nq = 0
    seen_v = defaultdict(set)
    def rec(k, e):
        fails[k] += 1
        if k not in first: first[k] = e
    while todo:
        Q0, Q1, Q2, Q3 = todo.pop()
        for (P1, P2, P3) in ((Q1, Q2, Q3), (Q2, Q3, Q1), (Q3, Q1, Q2)):
            N = soddy(P1, Q0, P2, P3)
            if N[0] <= Q0[0] or N[0] > K: continue
            # successor (N, Q0, P2, P3): parents C1' = Q0, C2' = P2, C3' = P3
            v32 = v[(P3, P2)]; a32 = a[(P3, P2)]
            v[(P2, Q0)] = gs(v[(P2, P1)], gm(I, v32)); a[(P2, Q0)] = ga(a[(P2, P1)], gm(I, a32))
            v[(Q0, P3)] = ga(v[(P1, P3)], gm(I, v32)); a[(Q0, P3)] = gs(a[(P1, P3)], gm(I, a32))
            nq += 1
            par = (Q0, P2, P3)
            vv = {(P3, P2): v32, (P2, Q0): v[(P2, Q0)], (Q0, P3): v[(Q0, P3)]}
            aa = {(P3, P2): a32, (P2, Q0): a[(P2, Q0)], (Q0, P3): a[(Q0, P3)]}
            for (X, Y), vxy in vv.items():
                lhs = gk(2, gm(vxy, aa[(X, Y)])); rhs = ga(X[1], Y[1])
                if vxy != (0, 0) and lhs != rhs: rec('(5.1d) 2 v_kj a_kj != w_k + w_j', (N, X, Y, vxy, aa[(X, Y)]))
            # child-parent vectors (5.1b): v_10 = v_13 - i v_21, a_10 = a_13 + i a_21, and rotations
            C_1, C_2, C_3 = par
            for (Ci, Cj, Ck) in ((C_1, C_2, C_3), (C_2, C_3, C_1), (C_3, C_1, C_2)):
                vi0 = gs(vv_get(vv, Ci, Ck), gm(I, vv_get(vv, Cj, Ci)))
                ai0 = ga(vv_get(aa, Ci, Ck), gm(I, vv_get(aa, Cj, Ci)))
                seen_v[(Ci, N)].add(vi0); seen_v[(N, Ci)].add(gm(I, vi0))
                A = Av(N, vi0)
                if (A[0], A[1]) != (Fr(ai0[0]), Fr(ai0[1])): rec('a_i0 != A_C0 v_i0', (N, Ci, vi0, ai0, (str(A[0]), str(A[1]))))
            for (X, Y), vxy in vv.items(): seen_v[(X, Y)].add(vxy)
            todo.append((N, Q0, P2, P3))
    conf = {k: s for k, s in seen_v.items() if len(s) > 1}
    signonly = all(len(s) == 2 and gk(-1, next(iter(s))) in s for s in conf.values())
    print(f"[{label}] base a(C3,C2), a(C2,C1), a(C1,C3) = {base_a}; quadruples with c0 <= {K}: {nq}")
    for k in sorted(fails): print(f"   FAIL {k}: {fails[k]}   first: {first[k]}")
    if not fails: print("   all relations hold")
    print(f"   ordered pairs given more than one v: {len(conf)}; all of them differ only by sign: {signonly}")
    for k in list(conf)[:4]: print("     e.g.", k, sorted(conf[k]))
    lines = sum(1 for (X, Y) in conf if X[0] == 0 or Y[0] == 0)
    print(f"   of which involve a line: {lines}")

def vv_get(d, X, Y):
    if (X, Y) in d: return d[(X, Y)]
    raise KeyError((X, Y))

def welldef(base):
    """successor of base(z) vs base(z - i), z = 0: a(C2,C0) and a(C0,C3) from the successor rule."""
    a32, a21, a13 = base(0, 0)
    succ = (ga(a21, gm(I, a32)), gs(a13, gm(I, a32)))           # a(C2,C0), a(C0,C3)
    b32, b21, b13 = base(0, -1)                                   # base for z' = z - i
    return succ, (b21, b13)

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    P = lambda x, y: ((1, 0), (x, y), (-1 - x, -y))
    F = lambda x, y: ((-1, 0), (1 + x, y + 1), (-x, -y - 1))
    run(K, P(0, 0), "printed (P)")
    run(K, F(0, 0), "corrected (F)")
    for nm, b in (("printed (P)", P), ("corrected (F)", F)):
        s, t = welldef(b)
        print(f"well-definedness {nm}: successor of base(z=0) gives a(C2,C0), a(C0,C3) = {s}; base(z=-i) has {t}: {'OK' if s == t else 'MISMATCH'}")
    # unit odometer twist: A_C for C = (1, 1+2z) has off-diagonal entry w_2 / 2 = Im(z)
    for zz in ((0, 0), (0, 1), (3, -2)):
        w = (1 + 2 * zz[0], 2 * zz[1])
        print(f"C = (1, {w}): off-diagonal A_12 = {Fr(w[1], 2)} = Im(z) = {zz[1]}; printed Def. 9.3 value Im(z)/2 = {Fr(zz[1], 2)}")
