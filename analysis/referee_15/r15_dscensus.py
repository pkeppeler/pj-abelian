"""Referee 15, item 3: (DS) census on R14's from-LaTeX engine (Def. 7.1 tiles, Def. 9.3 subtiles), nothing from lines/.
For every Diamond circle C0 (two unit parents) with c0 <= K, every orientation in the z = 0 translation class:
every boundary vertex x of T0 where T0 owns exactly two squares, lying in two different non-degenerate subtiles with
no common owner, is a triple point of the world T0 + Lambda_{C0} (the two outside squares lie in two different
translates, each a translate of T0 by a lattice vector). Also records one-owner two-square vertices (expected:
two-tile points), the vertex positions relative to the tile, and k = number of such split vertices per circle.
Usage: python3 -I r15_dscensus.py K"""
import sys, io, os, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "1500"
R14 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_14", "r14_96.py")
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open(R14).read(), "r14_96.py", "exec"), G)
AQ, TILE, place, subs, verts, PV = G["AQ"], G["TILE"], G["place"], G["subs"], G["verts"], G["PV"]
add, sub, sc, kind = G["add"], G["sub"], G["sc"], G["kind"]
st = Counter(); bad = []; per = Counter()
for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
    if kind(q) != "diamond" or C0 not in TILE: continue
    st["diamond circles"] += 1
    h0 = place(C0, TILE[C0][1], (0, 0)); T0 = h0["sq"]
    own = {}
    for (k_, lab) in subs(h0):
        for s_ in k_["sq"]: own.setdefault(s_, set()).add(lab)
    assert set(own) == set(T0), "subtiles do not cover T0"
    e1, e2 = PV[C0][0], PV[C0][1]
    lat = [add(sc(2 * a, e1), sc(2 * b, e2)) for a in range(-3, 4) for b in range(-3, 4) if (a, b) != (0, 0)]
    for x in verts(T0):
        around = [(x[0] + dx, x[1] + dy) for dx in (-1, 1) for dy in (-1, 1)]
        ins = [s_ for s_ in around if s_ in T0]
        if len(ins) != 2: continue
        split = not (own[ins[0]] & own[ins[1]])
        tiles = []
        for o in around:
            if o in T0: continue
            tl = [l for l in lat if sub(o, l) in T0]
            if len(tl) != 1: bad.append(("outside square in %d translates" % len(tl), C0, x)); continue
            tiles.append(tl[0])
        n = 1 + len(set(tiles))
        st[("split" if split else "one owner", "world tiles at x", n)] += 1
        if split:
            per[C0] += 1
            if n != 3: bad.append(("split vertex not a triple point", C0, x, n))
print("K =", K)
for k_ in sorted(st, key=str): print("  ", k_, st[k_])
print("   split vertices per Diamond circle:", Counter(per.values()))
print("violations:", len(bad))
for b in bad[:10]: print("   ", b)
print("RESULT", "PASS" if not bad else "FAIL")
