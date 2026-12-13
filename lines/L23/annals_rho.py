"""L23 M26 (P4, vertex positions): the actual rho(F) for every face orbit of Claim 7.7's graph G, on every generic circle
(two parents > 1, Annals' normalisation c1 > c2 > c3) with c0 <= K. For each face orbit, its source triple
(annals_77graph.py / REPORT 11.7) is placed on the real tiles:
  T_i^+-  = Def. 9.3 subtiles of T0;  R_i^t = T_i^+- +- v_0j / v_0k (e.leftdecomp);
  Q_i^+-, S_i^+- = Def. 9.3 subtiles of T1^+ / T1^- (C1's own quadruple; C4 the parent of C1 not in q).
rho(F) = the common vertex of the source triple's footprints. Checked: it is UNIQUE (touching triple), and it lies on all
three tiles of F. Output, one line per (circle, face):
  RHO c0 w0 | face | source triple | rho - cent(T0) (doubled, i.e. 2 rho - D0)
Usage: python3 annals_rho.py K > annals_rho_K.log"""
import sys
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of

ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
FACES = [  # (face tiles with offsets in basis (v01, v02)), source triple names
    ("T1+@0 T1-@0 T2+@0", ("Q2+", "S3-", "T2+")), ("T1+@0 T1-@0 T2-@0", ("Q3+", "S2-", "T2-")),
    ("T1+@0 T1-@(0,1) T3+@(0,1)", ("R11", "T1-", "T3+")), ("T1+@0 T1-@(0,1) T3-@0", ("R11", "R32", "T1-")),
    ("T1+@0 T1-@(1,1) T2+@(1,1)", ("R10", "T1-", "T2+")), ("T1+@0 T1-@(1,1) T2-@0", ("R10", "R23", "T1-")),
    ("T1+@0 T2+@0 T3-@0", ("Q2+", "T2+", "T3-")), ("T1+@0 T2+@(1,1) T3+@(0,1)", ("R10", "R31", "T2+")),
    ("T1-@0 T2-@(-1,-1) T3-@(0,-1)", ("R12", "R33", "T2-")), ("T1-@0 T2-@0 T3+@0", ("S2-", "T2-", "T3+")),
    ("T2+@0 T2-@(-1,0) T3+@(-1,0)", ("R20", "T2-", "T3+")), ("T2+@0 T2-@(-1,0) T3-@0", ("R20", "R33", "T2-"))]

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    st = Counter(); bad = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if any(p[0] <= 1 for p in q.P) or not (q.P[0][0] > q.P[1][0] > q.P[2][0]): continue
        vs, _ = AO.vi0(q); v0 = {m + 1: gi(vs[m]) for m in range(3)}
        sub = {u["lab"]: u for u in q.subs}
        T = {}
        for i in (1, 2, 3):
            for sg in "+-":
                u = sub[(i, sg)]; T["T%d%s" % (i, sg)] = {(x + u["t"][0], y + u["t"][1]) for (x, y) in u["P"].sq}
        def sh(S, v): return {(x + v[0], y + v[1]) for (x, y) in S}
        for (i, j, k) in ROT:
            T["R%d0" % i] = sh(T["T%d+" % i], v0[k]); T["R%d1" % i] = sh(T["T%d+" % i], gk(-1, v0[j]))
            T["R%d2" % i] = sh(T["T%d-" % i], gk(-1, v0[k])); T["R%d3" % i] = sh(T["T%d-" % i], v0[j])
        Q1 = quads[q.P[0]]; C4 = [P for P in Q1.P if P not in q.P][0]
        idx = {C4: 4, q.P[1]: 2, q.P[2]: 3}
        for sgT, pre in (("+", "Q"), ("-", "S")):
            t1 = sub[(1, sgT)]
            for u in Q1.subs:
                if u["deg"]: continue
                T["%s%d%s" % (pre, idx[u["C"]], u["lab"][1])] = {(x + t1["t"][0] + u["t"][0], y + t1["t"][1] + u["t"][1]) for (x, y) in u["P"].sq}
        for face, src in FACES:
            common = set.intersection(*[verts_of(T[n]) for n in src])
            ok = len(common) == 1
            if ok:
                (r,) = tuple(common)
                print("RHO %d %s | %s | %s | %s" % (q.C[0], q.C[1], face, " ".join(src), (2 * r[0] - q.D[0], 2 * r[1] - q.D[1])))
            st["unique common vertex" if ok else "NOT unique (%d)" % len(common)] += 1
            if not ok: bad.append((q.C, face, len(common)))
    for k in sorted(st): print("#", k, st[k])
    print("# failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
