"""L27 (P)-D-entry, level 1: at every top-level junction x of a generic T0 whose two-square subtile A = T_j^s is a
Diamond tile, record (doubled coordinates, cent = centroid):
  tau = x - cent(A); radial r = cent(A) - cent(T0); the four tips of A split into poles (non-split) and split tips.
Candidate invariants:
  (C0) x is a pole of A;
  (C1) x is the tip of A with the largest dot product with -r (the tip facing T0's centre), uniquely;
  (C2) the pole axis is strictly closer to the radial line than the split axis: |pole . r| > |split . r|.
(C1) and (C2) together imply (C0). Records also the move type: how C0 was generated from its parent quadruple
(which slot was replaced), and whether the parent quadruple also had D as a parent.
Usage: python3 dentry.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    isdia = lambda C: C in quads and fd[C] and not isford[C]
    st = Counter(); fails = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
    tipcache = {}
    def tips(C):
        if C not in tipcache:
            qa = quads[C]; inn, bd = interior_boundary(qa.sq)
            tp = [v for v in bd if sum(1 for s in sqs_at(v) if s in qa.sq) == 2]
            def is_split(v):
                ms = [s for s in sqs_at(v) if s in qa.sq]
                return len({i for i, u in enumerate(qa.subs) if not u["deg"] for s in ms if s in u["sq"]}) == 2
            tipcache[C] = ([gs(gk(2, v), qa.D) for v in tp if not is_split(v)], [gs(gk(2, v), qa.D) for v in tp if is_split(v)])
        return tipcache[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        subs = [u for u in q.subs if not u["deg"]]
        for x in q.h:
            sq4 = sqs_at(x); own = [[i for i, u in enumerate(subs) if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]; rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                A = subs[labs[rest[0]]]
                if not isdia(A["C"]): continue
                qa = quads[A["C"]]
                DA = ga(qa.D, gk(2, A["t"])); tau = gs(gk(2, x), DA); r = gs(DA, q.D)
                poles, splits = tips(A["C"])
                c0 = tau in poles
                alltips = poles + splits
                best = max(dot(t, gk(-1, r)) for t in alltips)
                c1 = dot(tau, gk(-1, r)) == best and sum(1 for t in alltips if dot(t, gk(-1, r)) == best) == 1
                c2 = abs(dot(poles[0], r)) > abs(dot(splits[0], r))
                unit_par = any(P[0] == 1 for P in q.P)
                st[("C0 pole", c0, "C1 facing centre", c1, "C2 pole axis closer to radial", c2)] += 1
                st[("by C0 having a unit parent", unit_par, "C1", c1, "C2", c2)] += 1
                if not (c0 and c1 and c2) and len(fails) < 6: fails.append((q.C, x, A["lab"], tau, r, poles, splits))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
