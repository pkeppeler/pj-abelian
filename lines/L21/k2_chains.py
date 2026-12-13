"""L21 K2: independent chain finder at the k = 2 points of generic tiles (lines/L21/K2.md).
For a generic circle C0 (tile T0 = T_{C0}, ref8 tiles, referee 10's toppling odometer g):
pieces = all iterated non-degenerate subtiles of T0 (T0 excluded) to depth DEPTH, each with its global extension G_P.
A CHAIN is a class of pieces of one circle C' with identical global extensions (same circle, shift congruent mod
Lambda_{C'}, G equal at three non-collinear points; then G - G' is affine and vanishes, Lemma 10.1).
K2(x): x in int T0, k(x) = 2, x != cent(T0): some chain covers Nbar(x) (union of member footprints) with x on the
boundary of a member. Records, for each k = 2 point: found?, the minimal depth, the chain's circle relative to the
two level-1 subtiles S, S' at x (parent of the seam pair? which one?), the seam type (S-adjacent T_i^s|T_j^-s;
T_1^s|T_m^s same sign; T_1^+|T_1^-), and the number of members used.
Usage: python3 k2_chains.py K DEPTH [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r2_dom as RD
R8 = RD.R8; R10 = RD.R10
ga, gs = RD.ga, RD.gs
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def main(K, DEPTH):
    quads, tiles, get = R8.build(K)
    order = sorted(tiles, key=lambda C: (C[0], C[1])); G = {}
    for C in order:
        T = tiles[C]; T.lap = R8.lap_pattern(T, get); fI = R8.inner(T.S); fT = R8.foot(T.S)
        G[C] = R10.odometer(T, {x: (T.lap[x] if x in fI else 1) for x in fT})
    st = Counter(); fails = []; ex = {}
    for C in order:
        T = tiles[C]; cs = sorted(p[0] for p in T.quad[1:4])
        if cs[0] == 0 or cs[1] == 1: continue
        g = G[C]
        pieces = []
        def rec(P, sh, depth, top, parent=None):
            for i, (Q, sh2, pt) in enumerate(tiles[P].subs):
                if sh2 is None: continue
                t = ga(sh, sh2); S = frozenset(R8.shift(get(Q).S, t)); V = frozenset(R8.foot(S))
                lab = top if top else (i // 2 + 1, "+-"[i % 2])
                gp = RD.unit_odo(Q) if Q[0] == 1 else G[Q]
                d = {y: g(y) - gp(gs(y, t)) for y in V}; y0 = min(V); exx = eyy = None
                for y in V:
                    if exx is None and ga(y, (1, 0)) in d: exx = d[ga(y, (1, 0))] - d[y]
                    if eyy is None and ga(y, (0, 1)) in d: eyy = d[ga(y, (0, 1))] - d[y]
                # chain key: circle, t mod Lambda_Q, and the extension's values at 3 fixed points
                if Q[0] == 1: tm = (0, 0)
                else:
                    v1, v2, _ = R8.lattice_of(tiles[Q]); det = v1[0] * v2[1] - v1[1] * v2[0]
                    from fractions import Fraction as Fr
                    a_ = Fr(t[0] * v2[1] - t[1] * v2[0], det); b_ = Fr(v1[0] * t[1] - v1[1] * t[0], det)
                    tm = (a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator))
                ext = lambda z, gp=gp, t=t, d0=d[y0], exx=exx, eyy=eyy, y0=y0: gp(gs(z, t)) + d0 + exx * (z[0] - y0[0]) + eyy * (z[1] - y0[1])
                key = (Q, tm, tuple(ext(p) for p in ((0, 0), (1, 0), (0, 1))))
                me = dict(P=Q, t=t, S=S, V=V, inner=frozenset(R8.inner(S)), depth=depth, top=lab, key=key, kids=[])
                pieces.append(me)
                if parent is not None: parent["kids"].append(me)
                if depth < DEPTH and Q[0] > 1: rec(Q, t, depth + 1, lab, me)
        rec(C, (0, 0), 1, None, None)
        lvl1 = [p for p in pieces if p["depth"] == 1]
        fI = R8.inner(T.S)
        W = [x for x in fI if not any(x in p["inner"] for p in lvl1)]
        p2 = T.cen2; cen = (p2[0] // 2, p2[1] // 2) if p2[0] % 2 == 0 and p2[1] % 2 == 0 else None
        chains = {}
        for p in pieces: chains.setdefault(p["key"], []).append(p)
        for x in W:
            subs_x = [p for p in lvl1 if x in p["V"]]
            if len(subs_x) != 2 or x == cen: continue
            a, b = sorted(p["top"] for p in subs_x)
            if a[0] == b[0] == 1: stype = "T1+|T1-"
            elif a[0] != b[0] and a[1] != b[1]: stype = "S-adjacent T_i^s|T_j^-s"
            else: stype = "same sign T_i^s|T_j^s"
            nb = [x] + [ga(x, e) for e in N4]
            sqx = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            cnt = sorted((sum(q in p["S"] for q in sqx) for p in subs_x), reverse=True)
            split = "+".join(map(str, cnt))
            if cnt[0] == 3 or (cnt[0] == 4): stype = stype + " [split " + split + ": one subtile covers Nbar(x)]"
            else: stype = stype + " [split " + split + "]"
            best = None
            for key, mem in chains.items():
                mx = [m for m in mem if x in m["V"]]
                if not mx: continue
                cov = set().union(*(m["V"] for m in mem if any(z in m["V"] for z in nb)))
                if not all(z in cov for z in nb): continue
                if not any(x in m["V"] and x not in m["inner"] for m in mem): continue
                used = [m for m in mem if any(z in m["V"] for z in nb)]
                dep = max(m["depth"] for m in used)
                circ = key[0]
                rel = "circle of " + ("S" if circ == subs_x[0]["P"] or circ == subs_x[1]["P"] else "a smaller circle")
                cand = (dep, len(used), rel, circ[0])
                if best is None or cand < best: best = cand
            if "2+2" in stype:
                # descent with chain keys (same key = same global extension)
                A_, B_ = subs_x
                def own_(p): return [q for q in sqx if q in p["S"]]
                while True:
                    if A_["key"] == B_["key"]: jd = None; break
                    mv = False
                    for side in (0, 1):
                        Y = (A_, B_)[side]; oy = own_(Y)
                        ch = [z for z in Y["kids"] if any(q in z["S"] for q in oy)]
                        if len(ch) == 1:
                            if side == 0: A_ = ch[0]
                            else: B_ = ch[0]
                            mv = True; break
                    if not mv:
                        capped = any(Y["P"][0] > 1 and not Y["kids"] for Y in (A_, B_))
                        jd = "cap" if capped else max(A_["depth"], B_["depth"]); break
                if jd == "cap": st["descent hit the depth cap (no conclusion)"] += 1
                elif jd is None: st["descent: the two sides become one chain"] += 1
                if jd is not None and jd != "cap":
                    # minimal depth of a chain owning a diagonal pair: max depth of the two owning members
                    bestd = None
                    for key, mem in chains.items():
                        for (q1, q2) in ((sqx[0], sqx[2]), (sqx[1], sqx[3])):
                            m1 = [m["depth"] for m in mem if q1 in m["S"]]; m2 = [m["depth"] for m in mem if q2 in m["S"]]
                            if m1 and m2:
                                dd = max(min(m1), min(m2))
                                if bestd is None or dd < bestd: bestd = dd
                    st[f"double junction at depth {jd}: diagonal chain needs depth {bestd} (excess {None if bestd is None else bestd - jd})"] += 1
                dg = False
                for key, mem in chains.items():
                    ow = [any(q in m["S"] for m in mem) for q in sqx]
                    if (ow[0] and ow[2]) or (ow[1] and ow[3]): dg = True; break
                st[f"2+2 points: a chain owns a diagonal pair of squares at x: {dg}"] += 1
            if best is None:
                fails.append(("K2 no chain", C, x, stype)); st[f"{stype}: NO chain"] += 1
            else:
                st[f"{stype}: chain found, min depth {best[0]}, {best[2]}"] += 1
    out = [f"k2_chains.py: K = {K}, depth <= {DEPTH}, generic circles"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"k2_chains_{K}_d{DEPTH}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
