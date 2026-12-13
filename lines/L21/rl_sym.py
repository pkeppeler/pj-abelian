"""L21 rl_sym.py (JC.md sec. 2.12): the (R->L) step symbolically, for every generic proper quadruple at once.
Imports L23's symbolic tables read-only (lines/L23/annals_96sym.py: v[(i,j)], a[(i,j)] in the {v21, v32} basis from
Lemma 5.1 (a)-(c); Def. 7.1 slot placements pl["Tj+-"] = (circle j, centroid offset, slope offset)).
Parent X = the tile of C0 (placement 0), Y = X + e (v_0k, a_0k), an R step of C0 in direction k (Annals sec. 9: R
adjacency = same circle, offset +-v(C,P) with slope +-a(C,P)). Children: X.T_j^s and Y.T_j^{s'}.
Test, as identities in the basis: is (Y.T_j^{s'}) - (X.T_j^s) = +-(v(P,j), a(P,j)) (L step of C_j, P a parent of C_j
known in the configuration), or R, or nothing.  Also prints D1 = e(a_0k - A_{C_j} v_0k) is NOT available here (A_{C_j}
is not in the symbolic basis); the L test is the full slope+centroid statement.
Usage: python3 rl_sym.py"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_96sym as S

def main():
    v, a, pl, P = S.v, S.a, S.pl, S.PARENTS
    rows = []
    for j in (1, 2, 3):
        for s in "+-":
            for s2 in "+-":
                for k in (1, 2, 3):
                    for e in (1, -1):
                        eg = S.gq(e)
                        cx, sx = pl["T%d%s" % (j, s)][1], pl["T%d%s" % (j, s)][2]
                        cy = S.vadd(S.vscale(eg, v[(0, k)]), pl["T%d%s" % (j, s2)][1])
                        sy = S.vadd(S.vscale(eg, a[(0, k)]), pl["T%d%s" % (j, s2)][2])
                        dD = S.vadd(cy, S.vneg(cx)); dS = S.vadd(sy, S.vneg(sx))
                        rel = []
                        for Pp in P[j]:
                            for sg in (1, -1):
                                g = S.gq(sg)
                                if dD == S.vscale(g, v[(Pp, j)]) and dS == S.vscale(g, a[(Pp, j)]): rel.append("L(P=C%d,%+d)" % (Pp, sg))
                                if dD == S.vscale(g, v[(j, Pp)]) and dS == S.vscale(g, a[(j, Pp)]): rel.append("R(P=C%d,%+d)" % (Pp, sg))
                        # centroid-only match (slope ignored), to separate the two halves
                        cen = [("v(C%d,C%d)%+d" % (Pp, j, sg)) for Pp in P[j] for sg in (1, -1) if dD == S.vscale(S.gq(sg), v[(Pp, j)])]
                        rows.append((j, s, s2, k, e, rel, cen))
    for r in rows:
        if r[5] or r[6]:
            print("T%d%s -> T%d%s, parent R step e=%+d v_0%d: %s | centroid matches L vector: %s" % (r[0], r[1], r[0], r[2], r[4], r[3], r[5] or "-", r[6] or "-"))
    print("known parents in the configuration:", P)

if __name__ == "__main__":
    main()
