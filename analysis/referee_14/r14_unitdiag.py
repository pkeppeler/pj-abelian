"""R14 sec. 14: which diagonal makes the C_i strings (c_i = 1) consist of actual unit pieces of C_i?
Own code (r14_96 / r14_strings machinery). For every generic C0 <= K with a unit parent C_i, both directions:
the string R^- -> R^+ in Z^2 with edges +-1, +-i, +-delta (delta = 1+i or 1-i), and whether every interior tile is a
unit piece of C_i in T0's Def. 9.3 hierarchy (recursive subtiles down to units). Also: 8.1's concatenation and M10's
sector invariant (UNI) under each diagonal. Usage: python3 -I r14_unitdiag.py K"""
import sys, io, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "300"
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open("r14_96.py").read(), "r14_96.py", "exec"), G)
SG = {}
src = open("r14_strings.py").read()
seg = src[src.index("def strings(A, B, N, cap=3):"):src.index("stats = defaultdict(int); fails = []")]
exec("from collections import defaultdict\n" + "\n".join(l for l in src.splitlines() if l.startswith("def add") or l.startswith("def sub") or l.startswith("def cross") or l.startswith("def dot")) + "\n" + seg, SG)
strings = SG["strings"]
AQ, TILE, place, subs = G["AQ"], G["TILE"], G["place"], G["subs"]
add, sub, mi, vi0 = G["add"], G["sub"], G["mi"], G["vi0"]
def unit_pieces(h, out):
    if h["C"][0] == 1:
        for s in h["sq"]: out.setdefault(s, set()).add(h["C"])
        return
    for k, _ in subs(h): unit_pieces(k, out)
import math
def sectors(N):
    Lst = sorted(N, key=lambda n: math.atan2(n[1], n[0]))
    return [(Lst[j], Lst[(j + 1) % len(Lst)]) for j in range(len(Lst))]
def in_cone(x, p, r): return G["cross"](p, x) >= 0 and G["cross"](x, r) >= 0
G["sectors"], G["in_cone"] = sectors, in_cone
st = Counter()
for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
    P = q[1]
    if any(p[0] == 0 for p in P) or sum(p[0] == 1 for p in P) >= 2: continue      # generic only
    h0 = place(C0, TILE[C0][1], (0, 0)); up = {}; unit_pieces(h0, up)
    V = vi0(*q[2]); vkj = {0: q[2][1], 1: q[2][2], 2: q[2][0]}
    for s in range(3):
        Ci = P[s]
        if Ci[0] != 1: continue
        role = "(1,1)" if Ci[1] == (1, 0) else "(1,1+2i)"
        for sgn in (1, -1):
            Vi = G["sc"](sgn, V[s])            # direction +-v_i0 (the R^-/R^+ roles swap with the sign)
            A = add(h0["X"], sub(Vi, mi(Vi))); B = add(h0["X"], add(Vi, mi(Vi)))
            M = add(h0["X"], G["neg"](G["sc"](sgn, sub(vkj[s], mi(vkj[s])))))
            for dname, dl in (("1+i", (2, 2)), ("1-i", (2, -2))):
                N = {(2, 0), (-2, 0), (0, 2), (0, -2), dl, G["neg"](dl)}
                sAB, _ = strings(A, B, N); sAM, _ = strings(A, M, N); sMB, _ = strings(M, B, N)
                if len(sAB) != 1: st[(role, dname, "no unique string")] += 1; continue
                inner = sAB[0][1:-1]
                ok = all(Ci in up.get(t, set()) for t in inner)
                st[(role, dname, "interior tiles all unit pieces of C_i" if ok else "some interior tile NOT a C_i piece")] += 1
                if len(sAM) == 1 and len(sMB) == 1 and sAM[0] + sMB[0][1:] == sAB[0]: st[(role, dname, "concat")] += 1
                a_, b_ = sub(A, M), sub(M, B)
                uni = any(G["in_cone"](a_, p_, r_) and G["in_cone"](b_, p_, r_) for p_, r_ in G["sectors"](N))
                st[(role, dname, "UNI (M10 sector invariant)" if uni else "UNI FAILS")] += 1
                # translation-invariant rule: delta = +-v(U, C_i), U = the other unit circle of C0's gap (the other unit
                # circle among C0's unit ancestors: here the other big circle of the z = 0 gap)
                U = (1, (1, 2)) if Ci[1] == (1, 0) else (1, (1, 0))
                vUC = (-1, -1) if U[1] == (1, 2) else (1, -1)    # v((1,1+2i),(1,1)) = v10(base) = -1-i ; v((1,1),(1,1+2i)) = i*(-1-i) = 1-i
                rule = "1+i" if vUC in ((1, 1), (-1, -1)) else "1-i"
                if rule == dname: st[(role, "rule +-v(U,C_i) picks", dname)] += 1
for k_ in sorted(st): print(" ", k_, st[k_])
