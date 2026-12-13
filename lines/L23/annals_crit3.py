"""L23 M10b: cert of L27's exact criterion (lines/L27/STRINGS.md sec. 6) on the real instances.
For each instance (as in annals_s81_inst.py: A = R_i^-, M = T_i^-, B = R_i^+ in Lambda_{C_i} coordinates, orientation
preserved), check: det(B - A, M - A) = 1, e* = the edge vector maximising cross(B - A, .) is unique, and
0 < cross(M - A, e*) < cross(B - A, e*). Record the sector of B - A and the two values.
Usage: python3 annals_crit3.py K"""
import sys
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk
EDG = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
def cr(u, v): return u[0] * v[1] - u[1] * v[0]
def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); st = Counter(); bad = []
    for q in quads.values():
        v21, v32, v13 = q.v; vs, _ = AO.vi0(q)
        off = {0: v32, 1: v13, 2: v21}
        for i, P in enumerate(q.P):
            if P[0] <= 1: continue
            w1, w2 = AO.vi0(quads[P])[0][:2]; D = cr(w1, w2)
            vi0 = vs[i]; Rm2 = gs(vi0, gi(vi0)); Rp2 = ga(vi0, gi(vi0)); Tm2 = gk(-1, gs(off[i], gi(off[i])))
            def co(d2):
                d = (d2[0] // 2, d2[1] // 2); a = cr(d, w2) // D; b = cr(w1, d) // D
                return (a, b) if D > 0 else (b, a)
            B = co(gs(Rp2, Rm2)); M = co(gs(Tm2, Rm2))
            vals = [cr(B, e) for e in EDG]; mx = max(vals); es = [e for e in EDG if cr(B, e) == mx]
            ok = cr(B, M) == 1 and len(es) == 1
            if ok:
                e = es[0]; x, y = cr(M, e), cr(B, e); ok = 0 < x < y
                st["sector of B-A: e*=%s" % (e,)] += 1
                st["(cross(M-A,e*), cross(B-A,e*)) = (%d,%d)" % (x, y) if y <= 6 else "cross(B-A,e*) > 6"] += 1
            st["instances"] += 1; st["criterion 3 holds"] += ok
            if not ok: bad.append((q.C, P, M, B))
    for k in sorted(st): print("  ", k, st[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
