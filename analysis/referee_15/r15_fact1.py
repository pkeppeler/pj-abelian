"""Referee 15, item 4: L27 CH.md 7.2 Facts 1 and 1' on R14's from-LaTeX engine (nothing from lines/).
For every Ford circle (all orientations in the z = 0 class) with c <= K, and every boundary vertex x of its canonical
tile, descend the Def. 9.3 hierarchy (subtiles of subtiles, down to unit pieces) along every square of the tile at x:
  - every piece on the way is an axis-parallel square of side sqrt(c);
  - each of the piece's squares at x has exactly ONE owner among its children;
  - side point (2 squares): one child owns both and x is again a non-corner side point of it, or the two squares are in
    two children and x is a corner of both (split);
  - corner (1 square): the owning child has x as a corner (anchored).
  Counts per tower: number of splits (expected exactly 1 for a side point of the top tile, 0 for a corner).
Mutant: treat the T_1^+/T_1^- (and T_2) overlap squares as having two owners -> the "exactly one owner" claim is only
true on the boundary rows; checked by counting overlap squares that touch dQ (expected 0).
Usage: python3 -I r15_fact1.py K"""
import sys, io, os, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "600"
R14 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_14", "r14_96.py")
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open(R14).read(), "r14_96.py", "exec"), G)
AQ, TILE, place, subs, verts, kind = G["AQ"], G["TILE"], G["place"], G["subs"], G["verts"], G["kind"]
st = Counter(); bad = []
def box(h):
    xs = [s[0] for s in h["sq"]]; ys = [s[1] for s in h["sq"]]
    a, b = (min(xs) - 1) // 2, (min(ys) - 1) // 2; w = (max(xs) - min(xs)) // 2 + 1
    return a, b, w, len(h["sq"]) == w * w and (max(ys) - min(ys)) // 2 + 1 == w
def corners(h):
    a, b, w, _ = box(h); return {(2 * a, 2 * b), (2 * (a + w), 2 * b), (2 * a, 2 * (b + w)), (2 * (a + w), 2 * (b + w))}
def descend(h, x, C0):
    """returns number of splits below h at x (x doubled vertex coords); records violations."""
    a, b, w, sq_ok = box(h)
    if not sq_ok or w * w != h["C"][0]: bad.append(("piece not a square of side sqrt(c)", C0, h["C"])); return 0
    if h["C"][0] == 1: return 0
    if kind(AQ[h["C"]]) != "ford": bad.append(("non-Ford piece below a Ford piece", C0, h["C"])); return 0
    S = [s for s in ((x[0] + dx, x[1] + dy) for dx in (-1, 1) for dy in (-1, 1)) if s in h["sq"]]
    kids = [k for (k, _) in subs(h)]
    ch = {s: [i for i, k in enumerate(kids) if s in k["sq"]] for s in S}
    if any(len(v) != 1 for v in ch.values()): bad.append(("square with != 1 owner", C0, x, h["C"])); return 0
    if len(S) == 2:
        i, j = ch[S[0]][0], ch[S[1]][0]
        if i == j:
            ok = x not in corners(kids[i]); st[("side -> side", ok)] += 1
            if not ok: bad.append(("side->side but corner", C0, x))
            return descend(kids[i], x, C0)
        ok = x in corners(kids[i]) and x in corners(kids[j]); st[("side -> split", ok)] += 1
        if not ok: bad.append(("split but not corner of both", C0, x))
        return 1 + descend(kids[i], x, C0) + descend(kids[j], x, C0)
    if len(S) == 1:
        i = ch[S[0]][0]; ok = x in corners(kids[i]); st[("corner -> anchored", ok)] += 1
        if not ok: bad.append(("corner not anchored", C0, x))
        return descend(kids[i], x, C0)
    bad.append(("|S| = %d" % len(S), C0, x)); return 0
for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
    if kind(q) != "ford" or C0 not in TILE: continue
    st["Ford tiles"] += 1
    h0 = place(C0, TILE[C0][1], (0, 0))
    # overlap squares of the children touching the boundary (should be none)
    kids = [k for (k, _) in subs(h0)]
    cnt = Counter(s for k in kids for s in k["sq"])
    a, b, w, _ = box(h0)
    for s, n in cnt.items():
        if n > 1 and ((s[0] - 1) // 2 in (a, a + w - 1) or (s[1] - 1) // 2 in (b, b + w - 1)): bad.append(("overlap on boundary", C0, s))
    for x in verts(h0["sq"]):
        nS = sum(1 for dx in (-1, 1) for dy in (-1, 1) if (x[0] + dx, x[1] + dy) in h0["sq"])
        if nS == 4: continue
        n = descend(h0, x, C0)
        st[("boundary vertex with %d squares" % nS, "splits on its towers", n)] += 1
        if (nS == 2 and n != 1) or (nS == 1 and n != 0): bad.append(("split count", C0, x, nS, n))
print("K =", K)
for k_ in sorted(st, key=str): print("  ", k_, st[k_])
print("violations:", len(bad))
for b_ in bad[:10]: print("   ", b_)
print("RESULT", "PASS" if not bad else "FAIL")
