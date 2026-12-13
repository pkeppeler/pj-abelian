"""Referee 15, items 1-2: independent census of (SS) and (LE) on R14's from-LaTeX engine
(analysis/referee_14/r14_96.py: Def. 7.1 tiles, e.lattice.induct v/a data, Def. 9.3 subtiles; it imports nothing
from lines/, and neither does this script).

For every Ford circle C0 with c0 <= K (all proper quadruples of the z = 0 translation class, both lines, both line
slots), F = canonical tile, its Def. 9.3 subtiles, and the eight S-adjacent placements h(i, s) of its non-line
parents (cent offset i^s (v_i0 + v_0i)/2, slope offset (-i)^s (a_i0 + a_0i)/2):
  - every vertex x where F owns exactly two squares, classified: plain side / same-sign seam end / opposite-sign
    seam end (the two inside squares in subtiles with labels of equal / different sign);
  - every diagonal pair (F-square s_a, h-square s_b): 9.6D failure iff NO subtile of F owning s_a has L* (any
    lattice step, slope A_C lam), R (right-lattice step) or S (either direction) with h.
(SS): every failure is at a same-sign seam end.
(LE): at every failure, if h owns exactly one square at x (a corner configuration), the inside square
edge-adjacent to h's square has a unique owner E', and h, E' are Annals-L related (strict: +-(v, a)(P, C_i) for
a parent P of C_i; for a unit C_i, L*), and P is the line.
Usage: python3 -I r15_sscensus.py K"""
import sys, io, os, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "300"
R14 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_14", "r14_96.py")
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open(R14).read(), "r14_96.py", "exec"), G)
AQ, TILE, place, subs, verts = G["AQ"], G["TILE"], G["place"], G["subs"], G["verts"]
add, sub, mi, mmi, sc, vi0, ai0 = G["add"], G["sub"], G["mi"], G["mmi"], G["sc"], G["vi0"], G["ai0"]
rel_L, rel_L_strict, rel_S, pva, parents_of = G["rel_L"], G["rel_L_strict"], G["rel_S"], G["pva"], G["parents_of"]

def rel_R(p, q):   # same circle, offset +-v(C, P) = +-i v(P, C), slope +-a(C, P) = -+i a(P, C)
    if p["C"] != q["C"] or p["C"][0] <= 1: return False
    d = sub(q["X"], p["X"]); dS = sub(q["S"], p["S"])
    for (v, a) in pva(p["C"]):
        for t in (1, -1):
            if d == sc(2 * t, mi(v)) and dS == sc(2 * t, mmi(a)): return True
    return False
def related(k, h): return rel_L(k, h) or rel_R(k, h) or rel_S(k, h) or rel_S(h, k)
def lstep_which(h, e):
    """which parent P of C gives h -> e an Annals L step; '*' if C is a unit and only L* holds."""
    C = h["C"]; d = sub(e["X"], h["X"]); dS = sub(e["S"], h["S"])
    if C[0] == 1: return "*" if rel_L(h, e) else None
    for P, (v, a) in zip(parents_of(C), pva(C)):
        for t in (1, -1):
            if d == sc(2 * t, v) and dS == sc(2 * t, a): return "line" if P[0] == 0 else "circle"
    return None

st = Counter(); bad = []
nford = Counter()
for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
    P = q[1]
    if not any(p[0] == 0 for p in P): continue
    if C0 not in TILE: continue
    slot = [j for j in range(3) if P[j][0] == 0][0]
    nford["c=4" if C0[0] == 4 else "c>4"] += 1
    h0 = place(C0, TILE[C0][1], (0, 0)); S0 = subs(h0)
    own = {}
    for (k, lab) in S0:
        for s_ in k["sq"]: own.setdefault(s_, []).append((k, lab))
    V = vi0(*q[2]); Aa = ai0(*q[3])
    plc = []
    for i in range(3):
        if P[i][0] < 1: continue
        sv = add(V[i], mi(V[i])); sa = add(Aa[i], mmi(Aa[i]))
        for s in range(4):
            plc.append(((i, s), place(P[i], add(h0["X"], sv), sa)))
            sv = mi(sv); sa = mmi(sa)
    T0 = h0["sq"]
    for x in verts(T0):
        around = [(x[0] + dx, x[1] + dy) for dx in (-1, 1) for dy in (-1, 1)]
        ins = [s_ for s_ in around if s_ in T0]
        if len(ins) != 2: continue
        labs = [tuple(sorted(l for (_, l) in own[s_])) for s_ in ins]
        if labs[0] == labs[1]: typ = "plain"
        else:
            assert len(labs[0]) == 1 and len(labs[1]) == 1, ("overlap square on the boundary", C0, x)
            typ = "same-sign" if labs[0][0][1] == labs[1][0][1] else "opposite-sign"
        st[("vertex", typ, C0[0] == 4)] += 1
        for (ih, h) in plc:
            for sa_ in ins:
                sb = (2 * x[0] - sa_[0], 2 * x[1] - sa_[1])       # diagonal square
                if sb not in h["sq"]: continue
                fail = not any(related(k, h) for (k, _) in own[sa_])
                st[("pair", typ, "c=4" if C0[0] == 4 else "c>4", "FAIL" if fail else "ok")] += 1
                if fail and typ != "same-sign": bad.append(("SS", C0, x, ih))
                if fail:
                    nh = sum(1 for s_ in around if s_ in h["sq"])
                    if nh != 1: st[("failure with h owning %d squares at x" % nh,)] += 1; continue
                    # E' = owner of the inside square edge-adjacent to sb (= the inside square other than sa_)
                    e_sq = [s_ for s_ in ins if s_ != sa_][0]
                    assert (e_sq[0] == sb[0]) != (e_sq[1] == sb[1])
                    E = own[e_sq]
                    if len(E) != 1: bad.append(("LE: E' not unique", C0, x)); continue
                    w = lstep_which(h, E[0][0])
                    st[("LE", "c=4" if C0[0] == 4 else "c>4", "line slot %d" % (slot + 1), "L via", w)] += 1
                    if w not in ("line", "*"): bad.append(("LE", C0, x, ih, w))
print("K =", K, "Ford circles:", dict(nford))
for k in sorted(st, key=str): print("  ", k, st[k])
print("violations:", len(bad))
for b in bad[:10]: print("   ", b)
print("RESULT", "PASS" if not bad else "FAIL")
