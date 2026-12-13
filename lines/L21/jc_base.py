"""L21 jc_base.py (JC.md sec. 2.23): the base case of (F1), Y = A, located in A's C_i boundary string with L27's API
(lines/L27/corner_tower.py: ct_predict, read-only). At each T0 junction x (generic C0 <= K) with A (two squares) generic:
in A's canonical frame, k = the neighbour index of A's world owning the other two squares (two-tile point); for each of
A's two squares s, ct_predict(q_A, k, s) = (C_i, j, n, t). (F1) at Y = A <=> both squares give the same j.
Usage: python3 jc_base.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
from corner_tower import ct_predict

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if len(set(ids)) != 3: continue
            Ai = [i for i in set(ids) if ids.count(i) == 2][0]; A = W[Ai]
            if A["C"][0] <= 1 or fd.get(A["C"], False):
                st[("A not generic", "unit" if A["C"][0] <= 1 else "FD")] += 1; continue
            qA = quads[A["C"]]
            sqA = [gs(s, A["t"]) for s in sq4 if owners[s][0] == Ai]
            xA = gs(x, A["t"])
            WA = full_world(qA, (0, 0), (0, 0), 0)
            roots = [i for i, p in enumerate(WA) if p["depth"] == 0]
            other = [gs(s, A["t"]) for s in sq4 if owners[s][0] != Ai]
            assert all(s in qA.sq for s in sqA), "A placement is a pure translation?"
            ks = sorted({roots.index([r for r in roots if s in WA[r]["sq"]][0]) - 1 for s in other})
            if len(ks) != 1: st[("not a two-tile point in A's world", len(ks))] += 1; continue
            k = ks[0]
            preds = [ct_predict(quads, units, get, qA, k, s) for s in sqA]
            if any(p is None for p in preds): st[("ct_predict None",)] += 1; ex.append((q.C, x)); continue
            (C1, j1, n1, t1), (C2, j2, n2, t2) = preds
            same = (j1 == j2 and t1 == t2)
            j = j1
            posn = "end tile (j = 1 or n-1)" if j in (1, n1 - 1) else ("middle" if 2 <= j <= n1 - 2 else "?")
            st[("Y = A: one string tile owns both squares", same, "c_i", ">1" if C1[0] > 1 else "1", "position", posn if same else "-")] += 1
            st[("string length n", n1, "j", j1 if same else (j1, j2))] += 1
            # N = A + u: its squares s_B, s_C moved to the canonical frame (minus u), direction -u
            u = qA.nb[k][0]
            kb = [kk for kk in range(6) if qA.nb[kk][0] == gk(-1, u)]
            if len(kb) == 1:
                sN = [gs(s, u) for s in other]
                pN = [ct_predict(quads, units, get, qA, kb[0], s_) for s_ in sN]
                if all(pN):
                    sameN = pN[0][1] == pN[1][1] and pN[0][3] == pN[1][3]
                    st[("N's squares s_B, s_C in ONE string tile of N", sameN, "A's squares in one tile", same)] += 1
                else:
                    st[("N prediction None", tuple(p_ is None for p_ in pN))] += 1
            if not same and len(ex) < 6: ex.append((q.C, x, A["C"], preds))
    out = ["jc_base.py: K = %d, generic C0, T0 junctions, Y = A" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    out += ["  note: %s" % (e,) for e in ex]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "jc_base_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
