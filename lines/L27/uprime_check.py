"""L27 certificate for (U') via circle-correct G1 strings (UPRIME.md). For generic C0 <= K with a unit parent C_i and each neighbour T0' = T0 + u
(u = +-v_i0): the pi-bordering unit squares (squares on either side of an edge separating T0 from T0') versus the
tiles of the G1 strings R (D_- -> D_+) and S (D_+ -> D_-) in Lambda_{C_i} = Z^2.
Usage: python3 uprime_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from corner_tower import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        for k in range(6):
            Ci = q.P[k // 2]
            if Ci[0] != 1: continue
            u = q.nb[k][0]
            T = q.sq; Tp = {ga(s, u) for s in q.sq}
            # edges separating T from T': pairs of edge-adjacent squares, one in each
            border = set()
            for s in T:
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    s2 = ga(s, d)
                    if s2 in Tp: border |= {s, s2}
            Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
            R = ct_string(quads, Ci, Dm, Dp, q.C); S = ct_string(quads, Ci, Dp, Dm, q.C)
            tiles = lambda path: {((c[0] - 1) // 2, (c[1] - 1) // 2) for c in path[1:-1]}
            tR, tS = tiles(R), tiles(S)
            st[("border squares in T", "all are interior R tiles", all(s in tR for s in border if s in T))] += 1
            st[("border squares in T'", "all are interior S tiles", all(s in tS for s in border if s in Tp))] += 1
            st[("R interior tiles inside T", tR <= T)] += 1
            st[("S interior tiles inside T'", tS <= Tp)] += 1
            st[("R interior tiles all border pi", tR <= border)] += 1
            st[("R interior tiles == T-side border squares", tR == {b for b in border if b in T})] += 1
            vT = verts_of(T) & verts_of(Tp)
            st[("(SP) T0 n T0' == int R n int S (vertex sets)", vT == (verts_of(tR) & verts_of(tS)))] += 1
            # (U'-b) every interior R / S tile is an actual unit piece of C_i of T0 / T0'; (U'-c) one L* class
            W = full_world(q, (0, 0), (0, 0), 0)
            top = {}
            for i_, p in enumerate(W): top[i_] = i_ if p["pid"] is None else top[p["pid"]]
            roots = [i_ for i_, p in enumerate(W) if p["depth"] == 0]
            rT, rTp = roots[0], roots[1 + k]
            def piece(sq_, root):
                c = [i_ for i_, p in enumerate(W) if top[i_] == root and p["C"] == Ci and p["sq"] == {sq_}]
                return c[0] if len(c) == 1 else None
            pcs = [piece(s_, rT) for s_ in tR] + [piece(s_, rTp) for s_ in tS]
            st[("(U'-b) every interior R/S tile is a unit piece of C_i of T0/T0'", all(p_ is not None for p_ in pcs))] += 1
            bad = [s_ for s_, p_ in zip(list(tR) + list(tS), pcs) if p_ is None]
            st[("(U'-b) failing tiles border pi", all(b_ in border for b_ in bad) if bad else "none")] += 1
            st[("k parity", k % 2, "all pieces", all(p_ is not None for p_ in pcs))] += 1
            bpcs = [piece(s_, rT) for s_ in border if s_ in T] + [piece(s_, rTp) for s_ in border if s_ in Tp]
            st[("(U') border squares are unit pieces of C_i", all(p_ is not None for p_ in bpcs))] += 1
            if all(p_ is not None for p_ in pcs):
                zr, zi = globs[Ci].unit; A = (1 + zr, zi, -zr)
                p0 = W[pcs[0]]
                def lstar(p_, r_):
                    v = gs(p_["t"], r_["t"]); da = gs(p_["al"], r_["al"])
                    return (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1]) == (da[0], da[1])
                st[("(U'-c) all interior R/S tiles L* to one of them", all(lstar(W[p_], p0) for p_ in pcs))] += 1
            if not all(s in tR for s in border if s in T) and len(ex) < 4:
                ex.append((q.C, k, sorted(s for s in border if s in T and s not in tR)[:6]))
    for kk in sorted(st, key=str): print("  ", kk, st[kk])
    for e in ex: print("EX", e)

if __name__ == "__main__":
    main()
