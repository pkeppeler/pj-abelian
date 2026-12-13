"""L21 ua_twotile.py (JC.md sec. 2.10): CH.md 2.2's (U') configurations (two-tile points x of a generic tile T in a
unit direction, forms 2-2 and 1-3) tested for the (UA) shape. For each edge-adjacent pair (s in T, s' in T') of
squares at x across the seam, with T' = the neighbour tile:
  split(T', s') = the piece of T''s hierarchy owning s' and exactly one of T''s squares at x, whose parent owns >= 2;
  test: is split(T', s') a chain partner (same circle, lattice translate with Lemma 10.1 slope, common footprint
  vertex) of some piece R of T's hierarchy owning s (R below level 0), and is it a unit?
Also the symmetric test with the roles of T and T' exchanged when T owns >= 2 squares.
Uses L27's builders read-only (lines/L27/boundary_check.py). Usage: python3 ua_twotile.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    def lattice_rel(p, r):
        if p["C"] != r["C"]: return False
        v = gs(p["t"], r["t"]); da = gs(p["al"], r["al"]); C = p["C"]
        if C[0] == 1:
            zr, zi = globs[C].unit; A = (1 + zr, zi, -zr)
        else:
            Gl = globs[C]; A = Gl.A
            a_, b_ = Gl.coords(v)
            if a_.denominator != 1 or b_.denominator != 1: return False
        Av = (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1])
        return Av[0] == da[0] and Av[1] == da[1]
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        def desc(i):
            out = [i]
            for k in kids[i]: out += desc(k)
            return out
        roots = [i for i, p in enumerate(W) if p["depth"] == 0]
        V = [verts_of(p["sq"]) for p in W]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            if len(mine) not in (1, 2): continue
            others = [r for r in roots[1:] if any(s in W[r]["sq"] for s in sq4)]
            if len(others) != 1: continue
            Tp = others[0]
            ci = q.P[(roots.index(Tp) - 1) // 2][0]
            if ci != 1: continue
            form = "2-2" if len(mine) == 2 else "1-3"
            theirs = [s for s in sq4 if s in W[Tp]["sq"]]
            if form == "2-2":
                Dp = desc(Tp)
                spT = [i for i in Dp if W[i]["pid"] is not None and sum(s_ in W[i]["sq"] for s_ in theirs) == 1
                       and sum(s_ in W[W[i]["pid"]]["sq"] for s_ in theirs) >= 2]
                for Si in [i for i in kids[0] if any(s_ in W[i]["sq"] for s_ in mine)]:
                    tower = [i for i in desc(Si) if any(s_ in W[i]["sq"] for s_ in mine)]
                    ok = any(lattice_rel(W[P], W[r]) and (V[P] & V[r]) for P in spT for r in tower)
                    st[("2-2", "CH-style: for subtile S of T at x, some split child of T' pairs with a piece on S's tower owning a square at x", ok,
                        "S owns both of T's squares", all(s_ in W[Si]["sq"] for s_ in mine))] += 1
            for (side_tile, side_sq, other_tile, other_sq, lab) in ((Tp, theirs, 0, mine, "split on T' side"), (0, mine, Tp, theirs, "split on T side")):
                if len(side_sq) < 2: continue
                D = desc(side_tile); Do = desc(other_tile)
                for s1 in side_sq:
                    adj = [s for s in other_sq if abs(s[0] - s1[0]) + abs(s[1] - s1[1]) == 1]
                    if not adj: continue
                    sp = [i for i in D if W[i]["pid"] is not None and s1 in W[i]["sq"]
                          and sum(s in W[i]["sq"] for s in side_sq) == 1 and sum(s in W[W[i]["pid"]]["sq"] for s in side_sq) >= 2]
                    if len(sp) != 1:
                        st[(form, lab, "split child count", len(sp))] += 1; continue
                    P = sp[0]
                    for s in adj:
                        Rs = [i for i in Do if W[i]["depth"] >= 1 and s in W[i]["sq"]]
                        ok = any(lattice_rel(W[P], W[r]) and (V[P] & V[r]) for r in Rs)
                        st[(form, lab, "split child is a chain partner of a piece owning the edge-adjacent square", ok,
                            "split child unit", W[P]["C"][0] == 1)] += 1
                        if not ok and len(ex) < 5: ex.append((q.C, x, form, lab))
    out = []
    out_ = ["ua_twotile.py: K = %d, generic circles, CH 2.2 two-tile unit-direction points" % K]
    for k in sorted(st, key=str): out.append("  %s %s" % (k, st[k]))
    out = out_ + out
    for e in ex: out.append("  fail: %s" % (e,))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "ua_twotile_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
