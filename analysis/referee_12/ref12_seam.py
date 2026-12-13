"""Referee 12: the seam-end case of L24's proof of Theorem W (LAP.md sec. 2, "diagonal pair").
For every circle 1 < c <= K and every x in dT_C: the tiles of T_C + Lambda containing x (found from the squares at x
mod Lambda); checks
  T1  x lies in 2 or 3 tiles (no vertex in 4 tiles);
  T2  each tile's squares at x form one cyclic arc;
  T3  with 3 tiles, the split is 2,1,1, and for the tile A owning two squares and EITHER one-square tile B,
      Nbar(x) is inside foot(A) u foot(B);  with 2 tiles, Nbar(x) is inside their union;
  T4  the two chosen tiles differ by +-v_j0 for some j (left-lattice neighbours).
Tiles: ref8_tiles.build only.  Usage: python3 -I ref12_seam.py K"""
import sys, os
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_8"))
import ref8_tiles as R8
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref12_check import lattice, sq_at, sqfoot, interior, add, sub, N4

K = int(sys.argv[1]); quads, tiles, get = R8.build(K)
st = Counter(); bad = []
for C, T in tiles.items():
    v10, v20, v30 = lattice(quads[C]); D = v10[0] * v20[1] - v10[1] * v20[0]
    key = lambda x: ((x[0] * v20[1] - x[1] * v20[0]) % D, (v10[0] * x[1] - v10[1] * x[0]) % D)
    rep = {key(s): s for s in T.S}
    assert len(rep) == C[0]
    vs = {v10, v20, v30, sub((0, 0), v10), sub((0, 0), v20), sub((0, 0), v30)}
    F = sqfoot(T.S); B = F - interior(T.S)
    for x in B:
        sq = sq_at(x)                     # cyclic order NE, NW, SW, SE
        lam = [sub(s, rep[key(s)]) for s in sq]
        tl = sorted(set(lam)); m = len(tl)
        st[f"tiles at x = {m}"] += 1
        if m not in (2, 3): bad.append(("T1", C, x, m)); continue
        # arcs
        for l in tl:
            idx = [i for i in range(4) if lam[i] == l]
            runs = sum(1 for i in range(4) if lam[i] == l and lam[(i - 1) % 4] != l)
            if runs != 1: bad.append(("T2", C, x, lam))
        cnt = Counter(lam)
        if m == 3:
            if sorted(cnt.values()) != [1, 1, 2]: bad.append(("T3 split", C, x, lam)); continue
            A = [l for l in tl if cnt[l] == 2][0]
            pairs = [(A, Bl) for Bl in tl if cnt[Bl] == 1]
        else:
            pairs = [tuple(tl)]
        for (a, b) in pairs:
            U = {add(v, a) for v in F} | {add(v, b) for v in F}
            if all(add(x, e) in U for e in N4) and x in U: st[f"T3 Nbar in union (m={m})"] += 1
            else: bad.append(("T3", C, x, a, b))
            if sub(b, a) in vs: st["T4 pair differs by +-v_j0"] += 1
            else: bad.append(("T4", C, x, a, b))
print(f"ref12_seam.py K = {K}: {len(tiles)} tiles")
for k in sorted(st): print(f"  {k}: {st[k]}")
print("failures:", len(bad), bad[:10]); print("RESULT:", "PASS" if not bad else "FAIL")
