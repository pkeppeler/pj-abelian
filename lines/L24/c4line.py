# L24 (B-F, c4 > 0) probe = the Ford instance of (R1-base) (L21 JC.md 2.44). Same selection as L21 c4p_series.py
# (d2a8fe7, read-only logic copy): X generic, c4(X) > 0, x a vertex of T_X with 4 squares owned by 3 distinct level-1
# pieces, A the two-square owner, A Ford in slot 2/3. For each junction: the depth-2 tile (inside the X-level piece
# that owns them) owning each of the two outside squares at x; is it a tile of A's circle, and is its translation
# relative to A one of A's world translations, the line ones (full-side, axis-parallel length q) or the others?
# Also: owner roles (Y = older non-A parent of X, pred = newer) and the chain index k along the Apollonian chain on
# {A, Y}. Usage: python3 c4line.py K   (L21_DIR: read-only worktree; uses lines/L27 builders)
import sys, os, math
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from collections import Counter

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if C not in quads: return "?"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if len(set(ids)) != 3: continue
            for Ai in set(ids):
                if ids.count(Ai) != 2: continue
                A = W[Ai]
                if ctype(A["C"]) != "F" or A["lab"][0] == 1: continue
                Ac = A["C"]; qq = math.isqrt(Ac[0])
                st[("junctions",)] += 1
                others = [p for p in q.P if p != Ac]
                Y, pred = sorted(others, key=lambda c: c[0])
                role = lambda C: "Y" if C == Y else ("pred" if C == pred else "?")
                # A's world translations (relative to A)
                WA = full_world(quads[Ac], A["t"], A["al"], A["b"])
                rootsA = [p for p in WA if p["depth"] == 0]
                trA = {gs(p["t"], A["t"]) for p in rootsA} - {(0, 0)}
                line = {v for v in trA if (abs(v[0]), abs(v[1])) in ((qq, 0), (0, qq))}
                res = []
                for s in sq4:
                    P = W[owners[s][0]]
                    if owners[s][0] == Ai: continue
                    if ctype(P["C"]) == "U":
                        res.append((role(P["C"]), "unit piece")); continue
                    WP = full_world(quads[P["C"]], P["t"], P["al"], P["b"])
                    d2 = [p for p in WP if p["depth"] == 1 and p["pid"] == 0 and s in p["sq"]]
                    if len(d2) != 1: res.append((role(P["C"]), "depth-2 owners %d" % len(d2))); continue
                    Q = d2[0]; dv = gs(Q["t"], A["t"])
                    kind = ("translate of A by LINE vector" if dv in line else ("translate of A by other world vector" if dv in trA else "A-circle, not a world translate; dv - nearest line vector = %s, |e|_1 / q = %s" % (min(((dv[0]-l[0], dv[1]-l[1]) for l in line), key=lambda e: abs(e[0])+abs(e[1])), "%d/%d" % (min(abs(dv[0]-l[0])+abs(dv[1]-l[1]) for l in line), qq)))) if Q["C"] == Ac else "circle " + ctype(Q["C"]) + (" (= Y)" if Q["C"] == Y else "")
                    _unused = ("translate of A by LINE vector" if dv in line else ("translate of A by other world vector" if dv in trA else "A-circle, not a world translate")) if Q["C"] == Ac else "circle " + ctype(Q["C"]) + (" (= Y)" if Q["C"] == Y else "")
                    res.append((role(P["C"]), kind))
                st[("outside squares: (owner role, depth-2 tile)",) + tuple(sorted(res))] += 1
                gen = any("circle g" in r[1] for r in res)
                st[("SUMMARY: a depth-2 tile across x is generic (recursive, not explicit)", gen, "Y type", ctype(Y))] += 1
                same = len({r for r in res}) == 1
                st[("both outside squares in one depth-2 tile kind", same)] += 1
                if len(ex) < 6 and not all("LINE" in r[1] for r in res): ex.append((q.C, x, Ac, res))
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    for e in ex: print("  example", e)

main()
