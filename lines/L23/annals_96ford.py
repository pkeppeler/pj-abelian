"""L23 M17: Lemma 9.6 at Ford circles c > 4 (edge-contact pairs): reduction to the symbolic identities of sec. 9.3.

For every Ford circle C0 (a line parent), 4 < c0 <= K, collect every Lemma 9.6 pair with EDGE contact (corner contacts
are irrelevant for otileR, REPORT 10.10):
  R-part: subodometer (j, +-) of the right-lattice neighbour h0 + sg v_{0,i}; 9.6 claims S-adjacency to h0.
  S-part: subodometer (j, +-) of h0 against the S-adjacent placement of parent C_i at rotation s; 9.6 claims L/L*/S.
Map each pair to Annals' labels (Def. 7.1 / e.leftdecomp, the labels of `annals_96sym.py`):
  - line in slot 3 (q.P[2] a line): Annals' normalisation holds as is (C1 = q.P[0] the youngest, C2 a parent of C1,
    C3 = the line a parent of C2; checked). The S-placement (C_i, s) is R_i^t with t = (s + 1) mod 4 (from the
    96sym log: R_i^0 at s = 3, R_i^1 at s = 0, R_i^2 at s = 1, R_i^3 at s = 2), and subodometer (j, +-) is T_j^+-.
    A right-neighbour subtile (j, sgn) of h0 + sg v_{0,m} is R_j^0 (+, m = j+2, sg = +), R_j^1 (+, j+1, -),
    R_j^2 (-, j+2, -), R_j^3 (-, j+1, +).
  - line in slot 2: the mirror image (sec. 5 conjugation symmetry, as Annals uses it): swap slots 2 <-> 3 and
    s -> 3 - s, then map as above.
Checks (exit 1 on failure):
  RMAP  every R-part edge pair is one of the 12 R_j^t; the conclusion (S-adjacency to h0) is the sec. 9.3 identity.
  SMAP  every S-part edge pair is one of the 18 figure T-R pairs of `annals_96sym.log`, and the relation found on the
        real circle (L or S) is the one 96sym proves for that pair.
  COMP  the Ford pair list equals exactly the figure list minus the pairs involving the line (T_3, R_3^t): 10 S-part
        pairs and 8 R-part pairs (R_1^t, R_2^t). This is the Ford analogue of T6 (completeness), [cert] here.
Since 96sym's identities use only Lemma 5.1 (a)-(c) in the basis {v21, v32, a21, a32}, which holds for proper
quadruples with a line, the conclusions are identities for every Ford circle in that normalisation.
Usage: python3 annals_96ford.py K"""
import sys, re
from collections import Counter
from fractions import Fraction as Fr
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, gi, gk

def mi(z): return (z[1], -z[0])
def edge(V): return any((x[0] + 1, x[1]) in V or (x[0], x[1] + 1) in V for x in V)

def fig_pairs(path="annals_96sym.log"):
    out = {}
    for line in open(path):
        m = re.match(r"\s*T-R (R\d\d) (T\d[+-]) -> \['(.*)'\]", line)
        if m: out[(m.group(1), m.group(2))] = "L" if m.group(3).startswith("L") else "S"
    assert len(out) == 18, len(out)
    return out

def main():
    K = int(sys.argv[1]); FIG = fig_pairs()
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    V, _ = AW.collect_vectors(quads)
    def rel(p1, p2):
        if p1[0][0] > 1 or p2[0][0] > 1: return AW.relation(p1, p2, quads, V)
        # unit-unit: left-lattice adjacency of unit odometers (R14-5, REPORT 10.11): same unit circle,
        # cent offset +-e and slope offset +-A_C e, e in {-1-i, 1, i}
        if p1[0] != p2[0]: return set()
        dD = gs(p2[1], p1[1]); dS = (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]); A = AO.AC(p1[0])
        for e in ((-1, -1), (1, 0), (0, 1)):
            for sg in (1, -1):
                Ae = AO.Av(A, gk(sg, e))
                if dD == gk(2 * sg, e) and dS == (Fr(Ae[0]), Fr(Ae[1])): return {"L"}
        return set()
    st = Counter(); bad = []
    expected_S = {k: v for k, v in FIG.items() if "3" not in k[1] and not k[0].startswith("R3")}
    expected_R = {"R%d%d" % (j, t) for j in (1, 2) for t in range(4)}
    for q in quads.values():
        if not any(p[0] == 0 for p in q.P) or q.C[0] <= 4: continue
        ls = [i for i, p in enumerate(q.P) if p[0] == 0][0]
        if ls == 0: bad.append(("line in slot 1", q.C)); continue
        mirror = ls == 1
        # slot relabelling to Annals indices 1..3
        lab = (lambda i: {0: 1, 1: 3, 2: 2}[i]) if mirror else (lambda i: i + 1)
        smap = (lambda s: 3 - s) if mirror else (lambda s: s)
        A1 = q.P[0]; A2 = q.P[2] if mirror else q.P[1]
        if not (A1[0] > A2[0]): bad.append(("normalisation c1 > c2", q.C))
        h0 = AW.place(q, (0, 0), (0, 0)); subs0 = AW.subs_of(h0); vs, as_ = AO.vi0(q)
        foundS = {}; foundR = set()
        for i in range(3):
            for sg in (1, -1):
                h = AW.place(q, gk(sg, gi(vs[i])), gk(sg, mi(as_[i])))
                for (s_, lb) in AW.subs_of(h):
                    c = s_[4] & h0[4]
                    if not (c and edge(c)): continue
                    j, sgn = lab(lb[0] - 1), lb[1]; m = lab(i)
                    # mirror conjugation also reverses the orientation of the right-lattice translation
                    sgm = -sg if mirror else sg
                    t = None
                    if sgn == "+" and m == (j + 1) % 3 + 1 and sgm == 1: t = 0
                    if sgn == "+" and m == j % 3 + 1 and sgm == -1: t = 1
                    if sgn == "-" and m == (j + 1) % 3 + 1 and sgm == -1: t = 2
                    if sgn == "-" and m == j % 3 + 1 and sgm == 1: t = 3
                    r = rel(s_, h0)
                    name = "R%d%d" % (j, t) if t is not None else None
                    ok = name is not None and "S" in r
                    st["RMAP ok"] += ok
                    if not ok: bad.append(("RMAP", q.C, i, sg, lb, name, r))
                    foundR.add(name)
        for i in range(3):
            Ci = q.P[i]
            if Ci[0] == 0: continue
            Pi = get(Ci); sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i]))
            for s in range(4):
                dv, da = sv, sa
                for _ in range(s): dv = gi(dv); da = mi(da)
                tt = gs(ga(q.D, dv), Pi.D); t_ = (tt[0] // 2, tt[1] // 2)
                Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2)); al = (int(Sh[0] - Pi.S[0]), int(Sh[1] - Pi.S[1]))
                h = AW.place(Pi, t_, al)
                for (s_, lb) in subs0:
                    c = s_[4] & h[4]
                    if not (c and edge(c)): continue
                    Rn = "R%d%d" % (lab(i), (smap(s) + 1) % 4); Tn = "T%d%s" % (lab(lb[0] - 1), lb[1])
                    r = rel(h, s_); typ = "L" if "L" in r else ("S" if "S" in r else None)
                    ok = (Rn, Tn) in FIG and FIG[(Rn, Tn)] == typ
                    st["SMAP ok"] += ok
                    if not ok: bad.append(("SMAP", q.C, i, s, lb, Rn, Tn, r, FIG.get((Rn, Tn))))
                    foundS[(Rn, Tn)] = typ
        okc = foundS == expected_S and foundR == expected_R
        st["COMP (pair list = figure minus line pairs)"] += okc
        if not okc: bad.append(("COMP", q.C, sorted(foundS), sorted(x for x in foundR if x)))
        st["Ford circles, line slot %d" % (ls + 1)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("expected S-part pairs:", sorted(expected_S.items()))
    print("failures:", len(bad), bad[:6]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
