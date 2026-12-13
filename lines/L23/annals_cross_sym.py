"""L23 M10: (CROSS) for every parent slot i (all curvature ranks), proved by a mediant invariant.

Setting (as in annals_s81_inst.py, which follows Def. 7.1 / Lemma 8.1): a proper quadruple q = (C0; P1, P2, P3) with
vectors (v21, v32, v13) (v_jk = v(P_j, P_k), v21 + v32 + v13 = 0), a parent slot i, and in the C_i tiling
    A = R_i^-, B = R_i^+, M = T_i^-,
doubled offsets from cent(T0):  2R_i^-+ = v_i0 -+ i v_i0,  2T_i^- = -(o_i - i o_i),  o = (v32, v13, v21)[i],
v_i0 from Lemma 5.1(b): (v10, v20, v30) = (v13 - i v21, v21 - i v32, v32 - i v13).
Put alpha = A - M, beta = B - M.

Claims, each checked here symbolically with generic Gaussian vectors (sympy, exact):
  ALPHA  (alpha, beta) = (-v21, i v13), (-v32, i v21), (-v13, i v32) for i = 0, 1, 2.
  MOVE   for each slot i and each of the two children of q that keep C_i as a parent (enumerate_quads' rule), the
         child's (alpha', beta') at C_i's new slot is (alpha - beta, beta) or (alpha, beta - alpha).
         So (a, b) := (alpha, -beta) moves by the mediant moves (a + b, b), (a, a + b).
  BASE   for C_i's own quadruple Q_i = (C_i; P1, P2, P3) with vectors (u21, u32, u13) and parent vectors
         e = vi0(Q_i) = (u13 - i u21, u21 - i u32, u32 - i u13) (e1 + e2 + e3 = 0), each of the three children of
         Q_i has (a, b) = (-e_{k+1}, e_{k+2}) (indices mod 3), a pair of CONSECUTIVE edge directions.
  CONE   if a, b lie in a closed sector cone(p, r) of consecutive edge directions and det(a, b) != 0, then with
         t = sign det_{(p,r)}(a, b) the edge direction t(p - r) lies strictly inside the angle between a and -b,
         i.e. between alpha and beta.  (Coefficients (mu1+mu2)/|D|, (lam1+lam2)/|D| > 0; checked symbolically.)
Every quadruple having C_i as a parent descends from Q_i by children that keep C_i (forest uniqueness), so by
BASE + MOVE (cones are closed under +) alpha and -beta always lie in one closed sector; by CONE an edge direction lies
strictly inside the angle A M B; by the Pick reduction (REPORT 10.6 step 2) the edge from M in that direction crosses
the open segment AB. That is (CROSS), for every slot i, with no curvature input.
Numerically (all instances, c <= K): UNI = alpha and -beta lie in a common closed sector, and the sector is the one
predicted by the first step of the descent; MOVEN = the (alpha, beta) of each instance equals the one obtained by
running MOVE from BASE along the actual forest path.
Usage: python3 annals_cross_sym.py K"""
import sys
import sympy as sp
import annals_odo as AO
from annals_odo import ga, gs, gi, gk

I = sp.I
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
fail = []
def need(c, *m):
    if not c: fail.append(m); print("  FAIL", *m)
def eq(p, q): return sp.expand(p - q) == 0

def alpha_beta(v21, v32, v13, i):
    vs = (v13 - I * v21, v21 - I * v32, v32 - I * v13)
    o = (v32, v13, v21)[i]
    vi0 = vs[i]
    Rm2, Rp2, Tm2 = vi0 - I * vi0, vi0 + I * vi0, -(o - I * o)
    return (Rm2 - Tm2) / 2, (Rp2 - Tm2) / 2

def children(v21, v32, v13, P):
    """enumerate_quads: for each rotation, the replaced parent, the new parent tuple and new vectors."""
    out = []
    for (A, (b21, b32, b13)) in (((P[0], P[1], P[2]), (v21, v32, v13)), ((P[1], P[2], P[0]), (v32, v13, v21)),
                                 ((P[2], P[0], P[1]), (v13, v21, v32))):
        out.append((A[0], ("C0", A[1], A[2]), (b21 - I * b32, b32, b13 + I * b32)))
    return out

def symbolic():
    v21 = x1 + I * y1; v32 = x2 + I * y2; v13 = -v21 - v32
    # ALPHA
    exp = {0: (-v21, I * v13), 1: (-v32, I * v21), 2: (-v13, I * v32)}
    for i in range(3):
        al, be = alpha_beta(v21, v32, v13, i)
        need(eq(al, exp[i][0]) and eq(be, exp[i][1]), "ALPHA", i)
    print("  ALPHA: (alpha, beta) per slot as stated  [proved]")
    # MOVE
    P = ("P1", "P2", "P3")
    for i in range(3):
        al, be = alpha_beta(v21, v32, v13, i)
        Ci = P[i]
        kinds = []
        for rep, nP, (n21, n32, n13) in children(v21, v32, v13, P):
            if rep == Ci: continue
            j = nP.index(Ci)
            al2, be2 = alpha_beta(n21, n32, n13, j)
            if eq(al2, al - be) and eq(be2, be): kinds.append("(a-b,b)")
            elif eq(al2, al) and eq(be2, be - al): kinds.append("(a,b-a)")
            else: need(False, "MOVE", i, rep)
        need(sorted(kinds) == ["(a,b-a)", "(a-b,b)"], "MOVE kinds", i, kinds)
    print("  MOVE: the two C_i-keeping children act by (alpha-beta, beta) and (alpha, beta-alpha)  [proved]")
    # BASE
    u21, u32, u13 = v21, v32, v13
    e = (u13 - I * u21, u21 - I * u32, u32 - I * u13)
    need(eq(e[0] + e[1] + e[2], 0), "e sum")
    for rep, nP, (n21, n32, n13) in children(u21, u32, u13, P):
        j = nP.index("C0")             # C_i (the centre of Q_i) is the new parent "C0"
        al, be = alpha_beta(n21, n32, n13, j)
        k = P.index(rep)
        need(eq(al, -e[(k + 1) % 3]) and eq(-be, e[(k + 2) % 3]), "BASE", rep)
    print("  BASE: child of Q_i replacing P_k has (a, b) = (-e_{k+1}, e_{k+2}), consecutive edge directions  [proved]")
    # consecutive: -e_{k+1} = e_k + e_{k+2} lies strictly inside cone(e_k, e_{k+2}), so the cyclic order of the
    # six directions is e_k, -e_{k+1}, e_{k+2}, -e_k, e_{k+1}, -e_{k+2}: (-e_{k+1}, e_{k+2}) are neighbours.
    # CONE
    l1, l2, m1, m2, t = sp.symbols("l1 l2 m1 m2 t", real=True)
    D = l1 * m2 - l2 * m1
    # a = l1 p + l2 r, -b = -(m1 p + m2 r); solve t(p - r) = X a + Y (-b) in (p, r) coordinates
    X, Y = sp.symbols("X Y")
    sol = sp.solve([sp.Eq(X * l1 - Y * m1, t), sp.Eq(X * l2 - Y * m2, -t)], [X, Y], dict=True)[0]
    need(sp.simplify(sol[X] - t * (m1 + m2) / D) == 0 and sp.simplify(sol[Y] - t * (l1 + l2) / D) == 0, "CONE")
    print("  CONE: t(p-r) = t(m1+m2)/D * a + t(l1+l2)/D * (-b); with t = sign D both coefficients > 0  [proved]")

def cr(u, v): return u[0] * v[1] - u[1] * v[0]

def numeric(K):
    quads = AO.enumerate_quads(K)
    # parent pointer in the forest: q.P[0] is the centre of the generating quadruple
    st = {"instances": 0, "UNI": 0, "MOVEN": 0}
    for q in quads.values():
        v21, v32, v13 = q.v
        for i, P in enumerate(q.P):
            if P[0] <= 1: continue
            st["instances"] += 1
            o = (v32, v13, v21)[i]; vs, _ = AO.vi0(q); vi0 = vs[i]
            Rm2 = gs(vi0, gi(vi0)); Rp2 = ga(vi0, gi(vi0)); Tm2 = gk(-1, gs(o, gi(o)))
            al = gs(Rm2, Tm2); be = gs(Rp2, Tm2)
            assert al[0] % 2 == 0 and al[1] % 2 == 0 and be[0] % 2 == 0 and be[1] % 2 == 0
            al = (al[0] // 2, al[1] // 2); be = (be[0] // 2, be[1] // 2)
            a, b = al, gk(-1, be)
            e = AO.vi0(quads[P])[0]
            dirs = [e[0], gk(-1, e[1]), e[2], gk(-1, e[0]), e[1], gk(-1, e[2])]
            def insec(x, p, r):     # x in closed cone(p, r), p, r independent
                D = cr(p, r); return cr(x, r) * D >= 0 and cr(p, x) * D >= 0
            ok = any(insec(a, dirs[k], dirs[(k + 1) % 6]) and insec(b, dirs[k], dirs[(k + 1) % 6]) for k in range(6))
            st["UNI"] += ok
            # MOVEN: walk the forest path from Q_i down to q, applying the moves
            path = []; cur = q
            while cur.C != P:
                path.append(cur); cur = quads.get(cur.P[0]) if cur.P[0] in quads else None
                if cur is None: break
            # path[-1] is the child of Q_i; recompute (a, b) along the path from BASE
            ch = path[-1]; j = ch.P.index(P)
            def ab(qq, jj):
                w21, w32, w13 = qq.v; oo = (w32, w13, w21)[jj]; vv = AO.vi0(qq)[0][jj]
                A_ = gs(gs(vv, gi(vv)), gk(-1, gs(oo, gi(oo)))); B_ = gs(ga(vv, gi(vv)), gk(-1, gs(oo, gi(oo))))
                return (A_[0] // 2, A_[1] // 2), gk(-1, (B_[0] // 2, B_[1] // 2))
            a0, b0 = ab(ch, j)
            k = [Pk for Pk in quads[P].P].index([Pk for Pk in quads[P].P if Pk not in ch.P][0])
            base_ok = a0 == gk(-1, e[(k + 1) % 3]) and b0 == e[(k + 2) % 3]
            A2, B2 = a0, b0
            for nxt in reversed(path[:-1]):
                # nxt replaced one of the two non-C_i parents of its generating quadruple by that quadruple's centre
                prev = quads[nxt.P[0]]
                # which parent was dropped: the one of prev.P not in nxt.P
                dropped = [X for X in prev.P if X not in nxt.P][0]
                jp = prev.P.index(P)
                # MOVE: dropping P_{jp+1} gives (a + b, b), dropping P_{jp+2} gives (a, a + b)
                if dropped == prev.P[(jp + 1) % 3]: A2, B2 = ga(A2, B2), B2
                else: A2, B2 = A2, ga(A2, B2)
            st["MOVEN"] += base_ok and (A2, B2) == (a, b)
            need(ok and base_ok and (A2, B2) == (a, b), "numeric", q.C, P)
    print("  numeric:", st)

if __name__ == "__main__":
    K = int(sys.argv[1])
    print("symbolic:"); symbolic()
    print("numeric (c <= %d):" % K); numeric(K)
    print("RESULT", "PASS" if not fail else "FAIL"); sys.exit(1 if fail else 0)
