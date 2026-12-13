"""L21 up_rho.py (JC.md sec. 2.37): fifth open item, step (a). Extend L23's P4 rho check (lines/L23/annals_rho.py,
annals_succ.py: config, FACES, mren; imported read-only) to quadruples with exactly ONE unit parent (and no line).
For each such circle q (c0 <= K): parent order (which slot holds the unit), and for the Annals face order and the mirror
relabelling (slots 2<->3, R index (1,0,3,2)): how many of the 12 Claim 7.7 faces have a UNIQUE common vertex.
Usage: python3 up_rho.py K [--log]"""
import sys, os
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_odo as AO
import annals_rho as R
import annals_succ as S
from annals_odo import verts_of

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    R.QUADS = quads
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        cs = [p[0] for p in q.P]
        if any(c == 0 for c in cs) or cs.count(1) != 1: continue
        slot = cs.index(1)
        order = "c(P0)>c(P1)>c(P2)" if cs[0] > cs[1] > cs[2] else ("c(P0)>c(P2)>c(P1)" if cs[0] > cs[2] > cs[1] else "other: %s" % cs)
        try:
            T, META = S.config(q, quads)
        except Exception as e:
            st[("config fails", type(e).__name__, "unit slot", slot)] += 1; continue
        res = {}
        for lab, table in (("Annals", list(R.FACES)), ("mirror", [(f, tuple(S.mren(n) for n in src)) for f, src in R.FACES])):
            n_ok = 0; bad = []
            for face, src in table:
                if any(n not in T for n in src): bad.append((face, "missing piece")); continue
                common = set.intersection(*[verts_of(T[n]) for n in src])
                if len(common) == 1: n_ok += 1
                else: bad.append((face, len(common)))
            res[lab] = (n_ok, bad)
        best = max(res, key=lambda k: res[k][0])
        st[("unit slot", slot, "order", order, "Annals unique faces", res["Annals"][0], "mirror unique faces", res["mirror"][0])] += 1
        if max(r[0] for r in res.values()) < 12 and len(ex) < 8: ex.append((q.C, slot, order, res[best][1][:4]))
    out = ["up_rho.py: K = %d, quadruples with exactly one unit parent" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    out += ["  degenerate example: %s" % (e,) for e in ex]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "up_rho_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
