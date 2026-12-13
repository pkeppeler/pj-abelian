"""L27 (N0) reduction test: for every Ford tile Q (canonical, c <= K), at every two-subtile seam end x on dQ
(Q owns exactly two squares at x, in different subtiles E, E'), look at all pairs (R, R') with R a piece of E's
hierarchy (E included) owning E's square at x and R' a piece of E''s hierarchy owning E''s square at x, and ask
whether some pair is L* (same circle, lattice translation with the Lemma 10.1 slope).
Claim N0-Ford: never at same-sign seam ends.  Usage: python3 n0_ford.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    def Lstar(p, r):
        if p["C"] != r["C"]: return False
        v = gs(p["t"], r["t"]); da = gs(p["al"], r["al"])
        Gl = globs[p["C"]]
        if p["C"][0] == 1:
            zr, zi = Gl.unit; A = (1 + zr, zi, -zr)
        else:
            A = Gl.A; a_, b_ = Gl.coords(v)
            if a_.denominator != 1 or b_.denominator != 1: return False
        return (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1]) == (da[0], da[1])
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not any(p[0] == 0 for p in q.P): continue       # Ford only
        W = []
        world(q, (0, 0), (0, 0), 0, W)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        def desc(i):
            out = [i]
            for k in kids[i]: out += desc(k)
            return out
        subs = kids[0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            if len(mine) != 2: continue
            own = [[i for i in subs if s in W[i]["sq"]] for s in mine]
            if any(len(o) != 1 for o in own) or own[0][0] == own[1][0]: continue
            E, E2 = own[0][0], own[1][0]
            same = W[E]["lab"][1] == W[E2]["lab"][1]
            Rs = [i for i in desc(E) if mine[0] in W[i]["sq"]]
            R2s = [i for i in desc(E2) if mine[1] in W[i]["sq"]]
            pairs = [(a, b) for a in Rs for b in R2s if Lstar(W[a], W[b])]
            key = ("same-sign" if same else "opposite-sign", "L* pair exists" if pairs else "no L* pair")
            st[key] += 1
            if pairs:
                a, b = min(pairs, key=lambda ab: W[ab[0]]["depth"] + W[ab[1]]["depth"])
                st[key + ("circle c=%d" % W[a]["C"][0],)] += 1
            if same and pairs and len(ex) < 5: ex.append((q.C, x))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("COUNTEREXAMPLE", e)
    print("RESULT", "PASS" if not ex else "FAIL")

if __name__ == "__main__":
    main()
