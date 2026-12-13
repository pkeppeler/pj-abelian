"""L25: (BS) boundary seams of a decomposition are subtile-lattice seams.

For every circle C with 1 < c <= K (generic AND Ford/Diamond: the A3 descent passes through pieces of every kind),
canonical tile T_C with its Def. 7.1/9.3 decomposition, and every x in dT_C:
  BS1  at most two distinct non-degenerate subtiles own squares at x (no triple point of the decomposition on dT_C);
  BS2  if two do, they are S-related (subtile-lattice adjacent, one direction or the other), never L/R/same-index;
  BS3  (all circles, FD included) at x in dT_C where T_C owns exactly 3 squares and no single subtile owns both END
       squares of that arc, the owners of the two end squares are S-related.  (This is what the A3 descent uses.)
  BS1, BS2 hold for generic circles and fail for Ford/Diamond tiles (at points where T_C owns 2 squares); BS3 is the
  form needed and is checked for every circle.
Usage: python3 bs_check.py K
"""
import sys, time
from collections import Counter
from l25common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        kind = "fd" if W.is_fd(q) else "gen"
        T = place(q, (0, 0), (0, 0))
        sl = subs_of(T)
        inn, bd = interior_boundary(q.sq)
        st["circles_" + kind] += 1
        for x in bd:
            sq = sqs_at(x)
            o = [i for i, s in enumerate(sq) if s in q.sq]
            if len(o) == 3:
                miss = [i for i in range(4) if i not in o][0]
                e1, e2 = sq[(miss + 1) % 4], sq[(miss + 3) % 4]
                if not any(e1 in k[3] and e2 in k[3] for (k, lab) in sl):
                    ka = [(k, lab) for (k, lab) in sl if e1 in k[3]]; kb = [(k, lab) for (k, lab) in sl if e2 in k[3]]
                    good = any("S" in W.rel(a, b) for (a, _) in ka for (b, _) in kb)
                    st["BS3_concave_split_" + kind] += 1
                    if not good:
                        st["BS3_FAIL_" + kind] += 1
                        bad.append(("BS3", kind, q.C, q.P, x, [l for _, l in ka], [l for _, l in kb]))
            ow = [(k, lab) for (k, lab) in sl if any(s in k[3] for s in sq)]
            # overlap squares (T_1^+ n T_1^-) cannot be at x in dT (foot(Q) in int T, P1/R2_upper 4.2 (i)); check
            st["bd_points_%d_subtiles_%s" % (len(ow), kind)] += 1
            if len(ow) > 2:
                bad.append(("BS1", q.C, x, [l for (_, l) in ow])); continue
            if len(ow) == 2:
                (a, la), (b, lb) = ow
                r = W.rel(a, b)
                ok = "S" in r and la[0] != lb[0] and la[1] != lb[1]
                st["BS2_pairs_" + kind] += 1
                if not ok:
                    bad.append(("BS2", kind, q.C, q.P, x, la, lb, tuple(sorted(r))))
                    st["BS2_FAIL_" + kind] += 1
        # BS3: walk the boundary squares in cyclic order is not needed for the proof; record sign alternation via pairs
    for k in sorted(st): print("  ", k, st[k])
    for b in [b for b in bad if b[1] == "gen"][:20]: print("FAIL", b)
    for b in [b for b in bad if b[1] == "fd"][:6]: print("FAIL", b)
    print("K =", K, "failures", len(bad), "time %.1fs" % (time.time() - t0))
    print("RESULT generic", "PASS" if not st["BS2_FAIL_gen"] and not st["BS3_FAIL_gen"] and not st["BS3_FAIL_fd"] and not any(b[0] == "BS1" for b in bad) else "FAIL")

if __name__ == "__main__":
    main()
