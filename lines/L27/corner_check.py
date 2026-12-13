"""L27: SG corner clause (A1)(a) via chains. Setting: T = canonical tile of a generic circle C (g = g_C), x a convex
corner of T (T owns exactly one of the four squares at x), S a subtile of T owning that square s0, y1, y2 the two
neighbours of x outside T. Claim (SG corner): u_S(y_i) = G_S(y_i) - g(y_i) = 0.

Chain route tested here. Find a piece R in S's hierarchy (R = S allowed) owning s0, and for each i a piece P_i of T's
world (T, its six Lemma 10.1 neighbours, all their iterated subtiles) with y_i in T(P_i), such that R and P_i are
pieces of the SAME circle C' related by a lattice translation: t_{P_i} - t_R = v in Lambda_{C'} and
alpha_{P_i} - alpha_R = A_{C'} v (the Lemma 10.1 slope), and with a common footprint vertex. Then G_R = G_{P_i}
(Lemma 0 generalised to any v in Lambda_{C'}), so u_R(y_i) = 0; and u_S(y_i) = u_R(y_i) + (G_S - G_R)(y_i) = 0 by
SG for the smaller circles along S -> R (corner clause at every level, since s0 is the only owned square).
Also recorded: how many level-0 tiles of T's world own the three outside squares (1: x on an arc; 2: triple point).
Usage: python3 corner_check.py K"""
import sys, os
from fractions import Fraction as Fr
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    def lattice_rel(p, r):
        """p, r same circle; is p = r translated by v in Lambda_{C'} with the Lemma 10.1 slope?"""
        if p["C"] != r["C"]: return False
        v = gs(p["t"], r["t"]); da = gs(p["al"], r["al"])
        C = p["C"]
        if C[0] == 1:
            Gl = globs[C]; zr, zi = Gl.unit
            A = (1 + zr, zi, -zr)   # Hessian of the unit quadratic
        else:
            Gl = globs[C]; A = Gl.A
            a_, b_ = Gl.coords(v)
            if a_.denominator != 1 or b_.denominator != 1: return False
        Av = (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1])
        return Av[0] == da[0] and Av[1] == da[1]
    def nbvec(C):
        vs = AO.vi0(quads[C])[0]
        return {vs[0], vs[1], vs[2], gk(-1, vs[0]), gk(-1, vs[1]), gk(-1, vs[2])}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        W = full_world(q, (0, 0), (0, 0), 0)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        def desc(i):
            out = [i]
            for k in kids[i]: out += desc(k)
            return out
        roots = [i for i, p in enumerate(W) if p["depth"] == 0]
        V = [verts_of(p["sq"]) for p in W]
        subs = kids[0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            if len(mine) != 1: continue
            s0 = mine[0]
            outside = [s for s in sq4 if s != s0]
            ys = [z for z in (ga(x, d) for d in N4) if z not in verts_of(q.sq)]
            assert len(ys) == 2
            ntile = len({i for i in roots[1:] for s in outside if s in W[i]["sq"]})
            for Si in [i for i in subs if s0 in W[i]["sq"]]:
                S = W[Si]
                us = [Gp(globs, S, y) - g(y) for y in ys]
                st[("corner", "tiles outside", ntile, "u_S", tuple(int(u) for u in us))] += 1
                tower = [i for i in desc(Si) if s0 in W[i]["sq"]]
                ok_all = True; best = []
                for y in ys:
                    found = None
                    for ri in sorted(tower, key=lambda i: W[i]["depth"]):
                        R = W[ri]
                        for pi, P in enumerate(W):
                            if y not in V[pi] or not (V[pi] & V[ri]): continue
                            if lattice_rel(P, R):
                                box = [(x[0] + a, x[1] + b) for a in range(-3, 4) for b in range(-3, 4)]
                                assert all(Gp(globs, P, z) == Gp(globs, R, z) for z in box), ("Lemma 0 check", q.C, x)
                                kind = "unit" if R["C"][0] == 1 else (
                                    "left-lattice nb" if gs(P["t"], R["t"]) in nbvec(R["C"]) else "other lattice vector")
                                st[("chain relation", kind)] += 1
                                st[("chain circle is a parent of C", R["C"] in q.P, "tiles outside", ntile)] += 1
                                found = (R["depth"] - S["depth"], R["C"][0]); break
                        if found: break
                    if not found: ok_all = False
                    best.append(found)
                st[("chain found for both exits", ok_all, "tiles outside", ntile)] += 1
                if ok_all:
                    st[("levels below S needed (max over exits)", max(b[0] for b in best))] += 1
                    st[("chain circle is a unit", all(b[1] == 1 for b in best))] += 1
                elif len(ex) < 5:
                    ex.append((q.C, x, S["lab"], ntile, best))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("no chain:", e)

if __name__ == "__main__":
    main()
