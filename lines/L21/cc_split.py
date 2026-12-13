"""L21 cc_split.py (JC.md sec. 2.8): at L27's (CC) triple-point corners, is the across-piece P the split child on the
neighbour's side? Uses L27's builders read-only (lines/L27/boundary_check.py: full_world, Gp; L24 l24common via it)
and the lattice test of lines/L27/corner_check.py, re-implemented here.
Setting (CORNER.md): T canonical tile of a generic circle C, x a convex corner (T owns one square s0), x a triple
point: the three outside squares lie in two neighbour tiles, N_a owning two (sa1, sa2) and N_b owning one (sb).
Exits: y1 = the vertex on the edge between sa1 and sa2 (the JC-type exit), y2 = the vertex on the edge between N_a's
and N_b's squares. For each exit, all chain pairs (R on S's tower owning s0, R = S allowed; also R = T recorded
separately) and P in T's world with y in T(P), common footprint vertex, same circle, P = R + v with v in the circle's
lattice and the Lemma 10.1 slope A v.
Split child of N_a at x: a piece of N_a's hierarchy owning exactly one of sa1, sa2 whose parent owns both.
Usage: python3 cc_split.py K [--log]"""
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
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            if len(mine) != 1: continue
            s0 = mine[0]; outside = [s for s in sq4 if s != s0]
            own = {r: [s for s in outside if s in W[r]["sq"]] for r in roots[1:]}
            own = {r: v for r, v in own.items() if v}
            if len(own) != 2: continue                       # triple points only
            Na = [r for r in own if len(own[r]) == 2][0]; Nb = [r for r in own if len(own[r]) == 1][0]
            sa1, sa2 = own[Na]; sb = own[Nb][0]
            vs1 = set(verts_of({sa1})) & set(verts_of({sa2})); vab = set(verts_of({sb})) & (set(verts_of({sa1})) | set(verts_of({sa2})))
            ys = [z for z in (ga(x, d) for d in N4) if z not in verts_of(q.sq)]
            y1 = [y for y in ys if y in vs1][0]; y2 = [y for y in ys if y != y1][0]
            DNa = desc(Na)
            split = set(i for i in DNa if W[i]["pid"] is not None and sum(s in W[i]["sq"] for s in (sa1, sa2)) == 1
                        and sum(s in W[W[i]["pid"]]["sq"] for s in (sa1, sa2)) == 2)
            for Si in [i for i in kids[0] if s0 in W[i]["sq"]]:
                tower = [i for i in desc(Si) if s0 in W[i]["sq"]]
                for tag, y in (("y1 (JC-type, between N_a's two squares)", y1), ("y2 (between N_a and N_b)", y2)):
                    pairs = []
                    for ri in tower:
                        R = W[ri]
                        for pi, P in enumerate(W):
                            if y not in V[pi] or not (V[pi] & V[ri]): continue
                            if lattice_rel(P, R): pairs.append((ri, pi))
                    if not pairs:
                        st[(tag, "NO chain")] += 1
                        if len(ex) < 5: ex.append((q.C, x, tag))
                        continue
                    Ps = set(pi for ri, pi in pairs)
                    root_of = lambda i: i if W[i]["pid"] is None else root_of(W[i]["pid"])
                    sides = sorted(set("N_a" if root_of(pi) == Na else ("N_b" if root_of(pi) == Nb else "other") for pi in Ps))
                    st[(tag, "across-piece tiles", tuple(sides))] += 1
                    if tag.startswith("y1"):
                        st[(tag, "some P is a split child of N_a", bool(Ps & split),
                            "every P on N_a's side is a split child", all(pi in split for pi in Ps if root_of(pi) == Na))] += 1
                        def kind(pi):
                            n = sum(s_ in W[pi]["sq"] for s_ in (sa1, sa2))
                            if root_of(pi) != Na: return "not in N_a"
                            if n == 2: return "owns both (at/above split level)"
                            return "split child" if pi in split else "below split"
                        st[(tag, "kinds of P present", tuple(sorted(set(kind(pi) for pi in Ps))))] += 1
                        sp_pairs = [(ri, pi) for ri, pi in pairs if pi in split]
                        st[(tag, "split-child pairs: depth of R below S", tuple(sorted(set(W[ri]["depth"] - W[Si]["depth"] for ri, pi in sp_pairs))))] += 1
                        kinds_ = tuple(sorted(set(kind(pi) for pi in Ps)))
                        cNa = q.P[(roots.index(Na) - 1) // 2][0]
                        cNb = q.P[(roots.index(Nb) - 1) // 2][0]
                        splitonly = kinds_ == ("split child",)
                        st[(tag, "SET CHECK: split child is the only partner", splitonly, "direction (T, N_a) has c = 1", cNa == 1, "(T, N_b) c = 1", cNb == 1)] += 1
                        st[(tag, "kinds", kinds_, "split partner circle unit", all(W[pi]["C"][0] == 1 for ri, pi in sp_pairs),
                            "owns-both partners unit", tuple(sorted(set(W[pi]["C"][0] == 1 for pi in Ps if kind(pi).startswith("owns")))))] += 1
                        adj = [s_ for s_ in (sa1, sa2) if abs(s_[0] - s0[0]) + abs(s_[1] - s0[1]) == 1]
                        st[(tag, "split partner owns the square edge-adjacent to s0", all(any(a_ in W[pi]["sq"] for a_ in adj) for ri, pi in sp_pairs), len(adj))] += 1
                        st[(tag, "both split children are partners", len(set(pi for ri, pi in sp_pairs)) == 2)] += 1
                        # minimal-depth R, as in CC
                        dmin = min(W[ri]["depth"] for ri, pi in pairs)
                        st[(tag, "P of a shallowest-R pair is a split child",
                            any(pi in split for ri, pi in pairs if W[ri]["depth"] == dmin))] += 1
                    else:
                        DNb = desc(Nb)
                        st[(tag, "P depth below its tile (N_a/N_b)", tuple(sorted(set(W[pi]["depth"] for pi in Ps)))[:3])] += 1
                    # the top tile itself as R (R = T): is it L-adjacent to the neighbour tile?
                    st[(tag, "R = T works (T and the tile across lattice-related)", any(lattice_rel(W[r], W[0]) and y in V[r] for r in own))] += 1
    out = ["cc_split.py: K = %d, generic circles, CC triple-point corners" % K]
    for k in sorted(st, key=str): out.append("  %s %s" % (k, st[k]))
    for e in ex: out.append("  no chain: %s" % (e,))
    out.append("RESULT: " + ("PASS" if not ex else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "cc_split_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
