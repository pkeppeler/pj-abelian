"""L27 W2.md 10.12 (DT): the Diamond terminal.  For every Diamond circle Q = D_k (two unit parents) with c <= K, and
every T4 / T5 instance of Q (Annals Lemma 7.3 placements: centre X = T_Q; T4: Y = T_Q at i^s v_i, Z = parent i at
i^s (v_i + i v_i); T5: Y = parent i at i^s (v_i + i v_i), Z = parent j at i^s (v_j - i v_j); doubled centroids as in
L23 annals_succ.instance), compute the common vertex set of (X, Y, Z). Where it is one vertex x, check for every
member M that is a Diamond tile (D_m, m >= 2) and owns exactly two squares at x whether those squares lie in one
Def. 9.3 piece of M (pole / non-split) or in two pieces (split tip). Also records the four-square cover at x.
Usage: python3 diamond_term.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter

def main():
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2 and all(p[0] > 0 for p in quads[C].P)
    def place(C, Dt):
        g = get(C); t = ((Dt[0] - g.D[0]) // 2, (Dt[1] - g.D[1]) // 2)
        assert (Dt[0] - g.D[0]) % 2 == 0 and (Dt[1] - g.D[1]) % 2 == 0
        return {(a + t[0], b + t[1]) for (a, b) in g.sq}, t
    def pieces(C, t):
        if C[0] == 1: return []
        return [{(a + t[0] + u["t"][0], b + t[1] + u["t"][1]) for (a, b) in u["P"].sq} for u in quads[C].subs if not u["deg"]]
    def rot(s_, v):
        for _ in range(s_): v = gi(v)
        return v
    st = Counter(); bad = []; series = {}
    ptype = lambda P: "U%d" % P[1][1] if P[0] == 1 else "D" 
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdia(Q.C): continue
        k = [m for m in range(1, 40) if 2 * m * (m + 1) == Q.C[0]]
        vs, _ = AO.vi0(Q); par = list(zip(Q.P, vs))
        X = (Q.C, Q.D)
        insts = []
        for s_ in range(4):
            for (Pi, vi) in par:
                insts.append(("T4", s_, (Q.C, ga(Q.D, rot(s_, gk(2, vi)))), (Pi, ga(Q.D, rot(s_, ga(vi, gi(vi)))))))
                for (Pj, vj) in par:
                    if Pj != Pi:
                        insts.append(("T5", s_, (Pi, ga(Q.D, rot(s_, ga(vi, gi(vi))))), (Pj, ga(Q.D, rot(s_, gs(vj, gi(vj)))))))
        for kind, s_, Y, Z in insts:
            mem = []
            for (C, Dt) in (X, Y, Z):
                sq, t = place(C, Dt); mem.append((C, sq, t))
            common = set.intersection(*[verts_of(m[1]) for m in mem])
            if len(common) != 1: st[("instance with", len(common), "common vertices", kind)] += 1; continue
            (x,) = tuple(common)
            sqx = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            cover = all(sum(s in m[1] for m in mem) == 1 for s in sqx)
            st[("touching instance; four squares owned once each", kind, cover)] += 1
            for role, (C, sq, t) in zip(("X", "Y", "Z"), mem):
                if not isdia(C): continue
                two = [s for s in sqx if s in sq]
                if len(two) != 2: st[("Diamond member", kind, role, "owns", len(two), "squares at x")] += 1; continue
                hold = [i for i, p in enumerate(pieces(C, t)) if any(s in p for s in two)]
                res = "pole (one piece)" if len(hold) == 1 else "SPLIT TIP"
                st[("Diamond member owning two squares", kind, "s%2", s_ % 2, role, res)] += 1
                g = get(C); cen = (g.D[0] + 2 * t[0], g.D[1] + 2 * t[1]); off = (2 * x[0] - cen[0], 2 * x[1] - cen[1])
                chain = "w>c" if Q.C[1][0] > Q.C[0] else "w<c"
                key = (chain, kind, s_, tuple(ptype(P) for (P, _) in [(Y[0], 0), (Z[0], 0)]), role)
                series.setdefault(key, []).append((k[0], off, res))
                if res == "SPLIT TIP" and len(bad) < 10: bad.append((Q.C, kind, s_, role, C))
    for kk in sorted(st, key=str): print("  ", kk, st[kk])
    for b in bad: print("SPLIT", b)
    # affinity in k of the doubled offset x - cent(M), per key; and constancy of the verdict
    naff = nconst = 0
    for key, ser in sorted(series.items(), key=str):
        ser.sort(); (k1, o1, _), (k2, o2, _) = ser[0], ser[1]
        d = ((o2[0] - o1[0]) // (k2 - k1), (o2[1] - o1[1]) // (k2 - k1))
        aff = all(o == (o1[0] + d[0] * (kk - k1), o1[1] + d[1] * (kk - k1)) for kk, o, _ in ser)
        const = len({r for _, _, r in ser}) == 1
        naff += aff; nconst += const
        print("SERIES", key, "k=%d..%d" % (ser[0][0], ser[-1][0]), "offset(k) = (%d,%d) + (k-%d)(%d,%d)" % (o1[0], o1[1], k1, d[0], d[1]), "AFFINE" if aff else "NOT AFFINE", ser[0][2], "const" if const else "VARIES")
    print("series:", len(series), "affine:", naff, "verdict constant:", nconst)
    print("RESULT", "PASS (no split tip)" if not bad else "SPLIT TIPS FOUND")

if __name__ == "__main__":
    main()
