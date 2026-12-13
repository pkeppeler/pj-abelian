"""L27 exploration for (A2): at each top-level junction x of a generic tile T0 (three subtiles A, B, C at x, A owning
two squares, y = x + e across the B|C seam), compare the C0 world with A's own world (the global tiling of A's circle,
transported by A's placement). Since g_{C_A} agrees with every piece of its own tiling on that piece's footprint,
    dev(A) = G_A(y) - g(y) = G_{V'}(y) - G_V(y)
for ANY piece V' of A's world and ANY piece V of the C0 world that both contain the square s_B (B's square on the
edge xy). We record the circles of the deepest such pieces (units) and the mismatch.
Usage: python3 boundary_check.py K"""
import sys, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *

def world(q, T, AL, B, out, maxdepth=99):
    def add(rec): out.append(rec); return len(out) - 1
    root = add(dict(pid=None, C=q.C, t=T, al=AL, b=B, sq={ga(s, T) for s in q.sq}, depth=0, lab=None))
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen" or depth > maxdepth: return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = add(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]}, depth=depth, lab=u["lab"]))
            rec(u["P"], t, al, b, depth + 1, me)
    rec(q, T, AL, B, 1, root)

def full_world(q, T, AL, B):
    out = []
    world(q, T, AL, B, out)
    for (u, al, beta) in q.nb:
        # neighbour placement relative to the canonical tile, then transported by (T, AL, B)
        world(q, ga(T, u), ga(al, AL), B + beta - dot(al, T), out)
    return out

def Gp(globs, p, z):
    return globs[p["C"]](gs(z, p["t"])) + dot(p["al"], z) + p["b"]

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); rows = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        W0 = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W0) if p["depth"] == 1 and p["pid"] == 0]
        V = {i: verts_of(W0[i]["sq"]) for i in subs}
        for x in q.h:
            sq4 = sqs_at(x)
            own = [[i for i in subs if s in W0[i]["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own):
                if all(len(o) >= 1 for o in own) and len({i for o in own for i in o}) >= 3: st["skip: overlap at x"] += 1
                continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]
                if Bi == Ci: continue
                rest = [k for k in range(4) if k not in (a_, b_)]
                if labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                Ai = labs[rest[0]]
                y = ga(x, d)
                A = W0[Ai]
                devA = Gp(globs, A, y) - g(y)
                st["junctions"] += 1; st["dev(A) = %d" % devA] += 1
                # A's world
                qa = quads[A["C"]] if A["C"] in quads else None
                for side, si in (("B", a_), ("C", b_)):
                    s = sq4[si]
                    def deepest(Wl):
                        best = None
                        for p in Wl:
                            if s in p["sq"] and (best is None or p["depth"] > best["depth"] or
                                                 (p["depth"] == best["depth"] and p["C"][0] < best["C"][0])):
                                best = p
                        return best
                    Vc = deepest(W0)
                    if qa is None:
                        st["A is a unit"] += 1; continue
                    WA = full_world(qa, A["t"], A["al"], A["b"])
                    Va = deepest(WA)
                    if Va is None:
                        st["A-world does not reach s_%s" % side] += 1; continue
                    # level-0 tiles of A's world at x (A's tile and its neighbours): how many own the 4 squares?
                    if side == "B":
                        roots = [i for i, p in enumerate(WA) if p["depth"] == 0]
                        tiles_at = [tuple(i for i in roots if s4 in WA[i]["sq"]) for s4 in sq4]
                        nt = len({i for t_ in tiles_at for i in t_})
                        Aroot = roots[0]
                        st[("A-world level-0 tiles at x", nt, "squares of A in A's own tile",
                            sum(1 for s4 in sq4 if s4 in WA[Aroot]["sq"]))] += 1
                        # in A's own tile: subtiles owning A's two squares
                        subsA = [i for i, p in enumerate(WA) if p["pid"] == Aroot]
                        ownA = [tuple(sorted(WA[i]["lab"] for i in subsA if sq4[k] in WA[i]["sq"])) for k in rest]
                        st[("A's squares at x owned in A's world by", tuple(ownA) if ownA[0] != ownA[1] else ("one subtile",))] += 1
                    # depth-1 comparison: the A-world piece of depth 1 (a subtile of a tile of A's tiling) owning s
                    B1 = [p for p in WA if p["depth"] == 1 and s in p["sq"]]
                    Breal = W0[Bi] if side == "B" else W0[Ci]
                    for p1 in B1:
                        samec = p1["C"] == Breal["C"]
                        dv = (p1["t"][0] - Breal["t"][0], p1["t"][1] - Breal["t"][1])
                        # affine test of G_{p1} - G_{Breal} on a 7x7 box around x
                        box = [(x[0] + i, x[1] + j) for i in range(-3, 4) for j in range(-3, 4)]
                        dd = {z: Gp(globs, p1, z) - Gp(globs, Breal, z) for z in box}
                        z0 = x; zx = ga(x, (1, 0)); zy = ga(x, (0, 1))
                        aff = all(dd[z] == dd[z0] + (z[0] - x[0]) * (dd[zx] - dd[z0]) + (z[1] - x[1]) * (dd[zy] - dd[z0]) for z in box)
                        st[("depth1", side, "same circle" if samec else "diff circle", "affine" if aff else "not affine",
                            "lab %s vs %s" % (p1["lab"], Breal["lab"]), "L(x)=%s L(y)=%s" % (dd[x], dd[y]))] += 1
                    sv = verts_of({s})
                    diff = {z: Gp(globs, Va, z) - Gp(globs, Vc, z) for z in sv}
                    assert diff[y] == devA, ("identity", q.C, x)
                    same = Va["C"] == Vc["C"]
                    key = (side, "same unit circle" if same else "different unit circles",
                           tuple(sorted(diff.values())))
                    st[key] += 1
                    rows.append((q.C, x, side, A["lab"], W0[Bi]["lab"], W0[Ci]["lab"], devA, Vc["C"], Va["C"], diff))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for r in rows[:12]: print(r)

if __name__ == "__main__":
    main()
