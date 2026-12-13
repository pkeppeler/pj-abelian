"""L21 c4z_layout.py (JC.md sec. 2.41): the [cert] inputs of c4z3.py, for every generic X with c4(X) = 0 up to K.
 (L1) canonical layout: X's six level-1 blocks equal the canonical boxes (c4z3.py header) after one D4 map g of the tile.
 (L2) orientation of every Ford block B in the canonical frame: B's level-2 subtiles (with signs) are fcz3's layout
      (q1 = max, q2 = min of B's two nonzero parents) mapped about B's centre by D4 h5/h7 if B's LINE parent is in B's
      slot 2 (index 1), by h1/h3 if in slot 3 (index 2) ("own-slot rule").
 (L3) T1+-: line slot is 3 iff a > b. For T2+-/T3+- of denominator m > o (o = partner denominator): line slot is 3 iff o < m - o (T2), o > m - o (T3).
Prints raw tallies, then RULE lines with counts and violations. L27/L24 builders read-only.
Usage: python3 c4z_layout.py K [--log]"""
import sys, os, math
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
K = int(sys.argv[1])
quads, units, globs, laps, fd, get = build_all(K)
D4 = [lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (-x, -y), lambda x, y: (y, -x),
      lambda x, y: (-x, y), lambda x, y: (y, x), lambda x, y: (x, -y), lambda x, y: (-y, -x)]
def canon(n, a, b):
    return {(1, '+'): ((-n, 0), (-a, n - a)), (1, '-'): ((0, n), (-b, n - b)), (2, '+'): ((0, a), (-n, a - n)),
            (2, '-'): ((-a, 0), (b, n)), (3, '+'): ((0, b), (a, n)), (3, '-'): ((-b, 0), (-n, b - n))}
def sqset(box):
    (x0, x1), (y0, y1) = box
    return {(x, y) for x in range(x0, x1) for y in range(y0, y1)}
def tsq(g, S, c):   # transform squares (lower-left ints) about centroid c (doubled D) ; square center transform
    out = set()
    for (x, y) in S:
        cx, cy = 2 * x + 1 - c[0], 2 * y + 1 - c[1]
        tx, ty = g(cx, cy)
        out.add(((tx - 1) // 2, (ty - 1) // 2))
    return out
st = Counter(); RULE = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    if 2 * sum(p[0] for p in q.P) - q.C[0] != 0: continue
    W = full_world(q, (0, 0), (0, 0), 0)
    subs = {W[i]["lab"]: W[i] for i, p in enumerate(W) if p["pid"] == 0}
    dens = [math.isqrt(p[0]) for p in q.P]
    n, a, b = dens
    found = []
    for gi_, g in enumerate(D4):
        for (aa, bb) in ((a, b),):
            cn = canon(n, aa, bb)
            if all(tsq(g, subs[l]["sq"], q.D) == sqset(cn[l]) for l in cn): found.append(gi_)
    RULE[("L1 canonical layout", "ok" if found and n == a + b else "VIOLATION")] += 1
    st[("c4=0 X", "n = a + b", n == a + b, "D4 classes matching canonical layout", tuple(found))] += 1
OUT = ["c4z_layout.py: K = %d" % K]
for k, v in sorted(st.items(), key=str): OUT.append("  %s %s" % (k, v))
# ---- per-block internal Ford layout and line axis, in the canonical frame
def fcz(m, m1, m2):   # fcz3 layout, blocks as (x-range, y-range) relative to F's corner, F = [0,m)^2
    return {"E1": ((0, m1), (0, m1)), "E2": ((m2, m), (m2, m)), "E3": ((m1, m), (0, m2)), "E4": ((0, m2), (m1, m))}
st2 = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    if 2 * sum(p[0] for p in q.P) - q.C[0] != 0: continue
    W = full_world(q, (0, 0), (0, 0), 0)
    subs = {W[i]["lab"]: (i, W[i]) for i, p in enumerate(W) if p["pid"] == 0}
    dens = [math.isqrt(p[0]) for p in q.P]; n, a, b = dens
    gi_ = [k for k, g in enumerate(D4) if all(tsq(g, subs[l][1]["sq"], q.D) == sqset(canon(n, a, b)[l]) for l in canon(n, a, b))][0]
    g = D4[gi_]
    for lab, (idx, B) in subs.items():
        m = math.isqrt(B["C"][0])
        if m <= 1: st2[("block", lab, "unit")] += 1; continue
        qB = quads[B["C"]]
        fpar = sorted([math.isqrt(c[0]) for c in qB.P if c[0] > 0], reverse=True)
        m1, m2 = fpar[0], (fpar[1] if len(fpar) > 1 else 0)
        Bsq = tsq(g, B["sq"], q.D); bx0 = min(x for x, y in Bsq); by0 = min(y for x, y in Bsq)
        kids = [W[j] for j, p in enumerate(W) if p["pid"] == idx]
        ksq = [frozenset((x - bx0, y - by0) for (x, y) in tsq(g, k_["sq"], q.D)) for k_ in kids]
        # labelled match: sub-block squares + sign; fcz3 signs: E1,E3 one sign, E2,E4 the other
        ksign = {frozenset((x - bx0, y - by0) for (x, y) in tsq(g, k_["sq"], q.D)): k_["lab"][1] for k_ in kids}
        lorient = []
        for h_, hfun in enumerate(D4):
            lay = fcz(m, m1, m2); mp = {}
            for nm_, ((x0, x1), (y0, y1)) in lay.items():
                S = {(x, y) for x in range(x0, x1) for y in range(y0, y1)}
                mp[nm_] = frozenset(((hfun(2 * x + 1 - m, 2 * y + 1 - m)[0] + m - 1) // 2, (hfun(2 * x + 1 - m, 2 * y + 1 - m)[1] + m - 1) // 2) for (x, y) in S)
            if set(mp.values()) != set(ksign): continue
            sg = {nm_: ksign[mp[nm_]] for nm_ in mp}
            if sg["E1"] == sg["E3"] and sg["E2"] == sg["E4"] and sg["E1"] != sg["E2"]: lorient.append(h_)
        if lab[0] in (2, 3):
            other = b if lab[0] == 2 else a
            rel = "parents {other, m-other}" if sorted([m1, m2]) == sorted([other, m - other]) else ("m < other" if m < other else "m > other, parents not {other, m-other}")
            pd = [math.isqrt(c[0]) for c in qB.P]
            st2[("T23 line slot", lab, "a<b" if a < b else "a>b", "line slot", tuple(i for i in range(3) if pd[i] == 0), "m vs other", "m<other" if m < other else "m>other", "P1 den = max?", pd[0] == max(pd))] += 1
            if lab == (2, '+') and a > b:
                own_ = []
                for ls in ((0, b - 1), (0, b)):
                    kk = [k_["lab"] for k_ in kids if ls in {(x - bx0, y - by0) for (x, y) in tsq(g, k_["sq"], q.D)}]
                    own_.append(tuple(kk))
                st2[("T2+ a>b junction (0,-a) owners", "o<m-o" if b < a - b else "o>m-o", "line idx", tuple(i for i in range(3) if pd[i] == 0), tuple(own_), "h", tuple(lorient))] += 1
            if m > other:
                st2[("T23 m>o rule per label", lab, "o < m-o" if other < m - other else ("o > m-o" if other > m - other else "o = m-o"), "line slot idx", tuple(i for i in range(3) if pd[i] == 0))] += 1
                st2[("T23 m>o rule", "o < m-o" if other < m - other else ("o > m-o" if other > m - other else "o = m-o"), "line slot idx", tuple(i for i in range(3) if pd[i] == 0), "slot of o", tuple(i for i in range(3) if pd[i] == other))] += 1
            RULE[("L2 own-slot rule, T2/T3", "ok" if (set(lorient) >= ({5, 7} if pd[1] == 0 else {1, 3}) if pd[0] else False) else "VIOLATION")] += 1
            if m > other and other != m - other:
                exp = (other < m - other) if lab[0] == 2 else (other > m - other)
                RULE[("L3 T2/T3 line-slot rule (m > o, o != m - o)", "ok" if (pd[2] == 0) == exp else "VIOLATION")] += 1
            st2[("own-slot rule", "P2<P3" if pd[1] < pd[2] else ("P2>P3" if pd[1] > pd[2] else "P2=P3"), "zero slot", tuple(i for i in range(3) if pd[i] == 0), "h", tuple(lorient))] += 1
            st2[("T23 labelled orientation", lab, "a<b" if a < b else "a>b", rel, "D4 h with fcz3 labels", tuple(lorient), "m1==m2", m1 == m2)] += 1
        if lab[0] == 1:
            pd = [math.isqrt(c[0]) for c in qB.P]
            RULE[("L3 T1 line-slot rule: line in slot 3 iff a > b", "ok" if (pd[2] == 0) == (a > b) else "VIOLATION")] += 1
            RULE[("L2 own-slot rule, T1", "ok" if set(lorient) >= ({5, 7} if pd[1] == 0 else {1, 3}) else "VIOLATION")] += 1
            st2[("own-slot rule T1", "P2<P3" if pd[1] < pd[2] else "P2>P3", "zero slot", tuple(i for i in range(3) if pd[i] == 0), "h", tuple(lorient))] += 1
        if lab[0] == 1: st2[("T1 labelled orientation", lab, "a<b" if a < b else "a>b", "X class", gi_, "D4 h with fcz3 labels", tuple(lorient))] += 1
        orient = []
        for h_, hfun in enumerate(D4):
            lay = fcz(m, m1, m2)
            # apply h about the block centre (m/2, m/2): square centre (2x+1-m, 2y+1-m)
            tl = set()
            for nm_, ((x0, x1), (y0, y1)) in lay.items():
                S = {(x, y) for x in range(x0, x1) for y in range(y0, y1)}
                tl.add(frozenset(((hfun(2 * x + 1 - m, 2 * y + 1 - m)[0] + m - 1) // 2, (hfun(2 * x + 1 - m, 2 * y + 1 - m)[1] + m - 1) // 2) for (x, y) in S))
            if tl == set(ksq): orient.append(h_)
        # line axis: neighbour vector of the line parent, transformed
        ku = [k for k in range(6) if qB.P[k // 2][0] == 0]
        u = qB.nb[ku[0]][0] if ku else None
        uax = None
        if u is not None:
            tu = g(2 * u[0], 2 * u[1]); uax = "horizontal (x)" if tu[1] == 0 else ("vertical (y)" if tu[0] == 0 else "other")
        coset = "A" if 0 in orient else ("B" if 1 in orient else "?")
        if len(orient) == 8: coset = "sym"
        st2[("block", lab, "X class", gi_, "coset", coset, "line axis", uax)] += 1
        if lab[0] == 1: st2[("T1 rule", lab, "coset", coset, "a<b" if a < b else "a>b")] += 1
for k, v in sorted(st2.items(), key=str): OUT.append("  %s %s" % (k, v))
for k, v in sorted(RULE.items(), key=str): OUT.append("RULE %s %s" % (k, v))
NEED = ["L1 canonical layout", "L2 own-slot rule, T1", "L2 own-slot rule, T2/T3", "L3 T1 line-slot rule: line in slot 3 iff a > b",
        "L3 T2/T3 line-slot rule (m > o, o != m - o)"]
gate_nonvac = all(RULE[(r, "ok")] > 0 for r in NEED)            # every rule witnessed
OUT.append("GATE every rule witnessed (non-vacuous): %s" % ("PASS" if gate_nonvac else "FAIL"))
OK = gate_nonvac and not any(k[-1] == "VIOLATION" for k in RULE)
OUT.append("RESULT " + ("PASS" if OK else "FAIL"))
print("\n".join(OUT))
if "--log" in sys.argv: open(os.path.join(_h, "c4z_layout_%d.log" % K), "w").write("\n".join(OUT) + "\n")
sys.exit(0 if OK else 1)
