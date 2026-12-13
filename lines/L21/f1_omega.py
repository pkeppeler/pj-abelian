"""L21 f1_omega.py (JC.md sec. 2.24): self-similarity of the (F1) descent. Omega(C) = the set of canonical positions
(x in the frame of the canonical tile T_C, neighbour index k of T_C's world at x) at which x occurs as a JC point with
A of circle C (T0 junctions of generic C0 <= K, A generic). For each such base case, ct_predict (L27, read-only) gives
the string tile U = (C_i, t) owning both of A's squares; x_U = x_A - t is x in U's canonical frame. Closure test:
is (C_i, x_U) again in Omega(C_i) (when C_i is generic and occurs as some A)? and is x_U a two-square two-tile
boundary vertex of T_{C_i}?
Usage: python3 f1_omega.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
from corner_tower import ct_predict

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); base = []
    def world_dir(qY, xY, sqY):
        WY = full_world(qY, (0, 0), (0, 0), 0)
        roots = [i for i, p in enumerate(WY) if p["depth"] == 0]
        other = [s for s in sqs_at(xY) if s not in qY.sq]
        ks = sorted({roots.index([r for r in roots if s in WY[r]["sq"]][0]) - 1 for s in other if any(s in WY[r]["sq"] for r in roots)})
        return ks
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
            if A["C"][0] <= 1 or fd.get(A["C"], False): continue
            qA = quads[A["C"]]; xA = gs(x, A["t"])
            sqA = [gs(s, A["t"]) for s in sq4 if owners[s][0] == Ai]
            ks = world_dir(qA, xA, sqA)
            if len(ks) != 1: continue
            base.append((A["C"], xA, ks[0], tuple(sorted(sqA))))
            u = qA.nb[ks[0]][0]
            other = [gs(s, A["t"]) for s in sq4 if owners[s][0] != Ai]
            sN = [gs(s, u) for s in other]
            WC = full_world(qA, (0, 0), (0, 0), 0)
            k1 = [i for i, p in enumerate(WC) if p["pid"] == 0]
            ownN = [set(i for i in k1 if s in WC[i]["sq"]) for s in sN]
            st[("N = A + u: B's and C's squares lie in ONE level-1 subtile of N (x is not a seam end of N)", bool(ownN[0] & ownN[1]))] += 1
            BC = [W[i] for i in set(ids) if i != Ai]
            cs = [A["C"], BC[0]["C"], BC[1]["C"]]
            def par(c1, c2): return c1 in quads[c2].P if c2 in quads else False
            rel = []
            for (n1, c1), (n2, c2) in [(("A", cs[0]), ("B", cs[1])), (("A", cs[0]), ("C", cs[2])), (("B", cs[1]), ("C", cs[2]))]:
                rel.append(n1 + n2 + (":same" if c1 == c2 else (":%s parent of %s" % (n1, n2) if par(c1, c2) else (":%s parent of %s" % (n2, n1) if par(c2, c1) else ":-"))))
            typ = "two of one circle + a parent circle (T4 type)" if any(r.endswith("same") for r in rel) else "three distinct, mutually parent-related (T5 type)"
            st[("junction triple (A, B, C)", typ)] += 1
    Omega = defaultdict(set)
    for (C, xA, k, sqA) in base: Omega[C].add((xA, k))
    st[("base cases", len(base))] += 1
    st[("distinct (circle, position, k) in Omega", sum(len(v) for v in Omega.values()), "circles", len(Omega))] += 1
    from fractions import Fraction as Fr
    pat = Counter()
    for C, pts in Omega.items():
        qC = quads[C]; vs = AO.vi0(qC)[0]
        v1, v2 = vs[0], vs[1]; det = v1[0] * v2[1] - v1[1] * v2[0]
        for (xA, k) in pts:
            d = (2 * xA[0] - qC.D[0], 2 * xA[1] - qC.D[1])      # doubled offset from centroid
            a = Fr(d[0] * v2[1] - d[1] * v2[0], det); b = Fr(v1[0] * d[1] - v1[1] * d[0], det)
            u = qC.nb[k][0]; ua = Fr(u[0] * v2[1] - u[1] * v2[0], det); ub = Fr(v1[0] * u[1] - v1[1] * u[0], det)
            pat[("u in (v10,v20)", (ua, ub))] += 1
            st[("Omega point: |2x - D| coords in (v10, v20) small?", abs(a) <= 2 and abs(b) <= 2)] += 1
            m2 = (qC.D[0] + u[0], qC.D[1] + u[1])               # 2 * midpoint of centroids of T and T + u
            dev = (2 * xA[0] - m2[0], 2 * xA[1] - m2[1])
            st[("x is exactly the midpoint of cent A and cent N", dev == (0, 0))] += 1
        st[("points per circle", len(pts))] += 1
    for k_, v_ in sorted(pat.items(), key=str): st[k_] += v_
    for (C, xA, k, sqA) in base:
        qA = quads[C]
        preds = [ct_predict(quads, units, get, qA, k, s) for s in sqA]
        if not all(preds) or preds[0][3] != preds[1][3]: st["U not unique"] += 1; continue
        Ci, j, n, t = preds[0]
        xU = gs(xA, t); sqU = [gs(s, t) for s in sqA]
        if Ci[0] <= 1 or fd.get(Ci, False):
            if Ci[0] <= 1: st[("U circle unit",)] += 1; continue
            qU = quads[Ci]; WU = full_world(qU, (0, 0), (0, 0), 0)
            k1 = [i for i, p in enumerate(WU) if p["pid"] == 0]
            ownU = [set(i for i in k1 if s in WU[i]["sq"]) for s in sqU]
            isFord = any(c[0] == 0 for c in qU.P)
            st[("U is FD", "Ford" if isFord else "Diamond", "x_U is a seam end of U (squares in different subtiles)", not (ownU[0] & ownU[1]))] += 1
            continue
        qU = quads[Ci]
        two_sq = all(s in qU.sq for s in sqU) and sum(1 for s in sqs_at(xU) if s in qU.sq) == 2
        ksU = world_dir(qU, xU, sqU)
        inO = (xU, ksU[0]) in Omega[Ci] if (Ci in Omega and len(ksU) == 1) else None
        st[("U generic: x_U two-square boundary vertex of T_U", two_sq, "two-tile in U's world", len(ksU) == 1,
            "(C_i, x_U, k) in Omega(C_i)", inO if Ci in Omega else "C_i never an A")] += 1
    out = ["f1_omega.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "f1_omega_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
