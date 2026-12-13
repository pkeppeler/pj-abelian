r"""L24: (DS) machine-proved for every Diamond circle C_k, k >= 2 (c = 2k(k+1) >= 12), in Annals' sec. 4 frame:
every boundary vertex x of T_k at which T_k owns exactly two squares, lying in two different pieces with no common
owner (a seam end of T_k's decomposition on dT_k), is a TRIPLE point of T_k's world T_k + L_k: the two outside squares
lie in two different translates. (L21 JC.md 2.20 needs this, with (W2), to exclude Diamond splits on A's tower.)
Model (as diamondsg.py / diamondz3.py): T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k}; pieces D_lo = T_{k-1},
D_hi = T_{k-1} + (0,2), unit squares at (k-1,k), (k-1,k-1), (-k,k), (-k,k-1) (diamondz3 P1: they cover T_k, overlap only
in the twin tile); L_k = <(0,-2k), (k+1,k)> (Annals sec. 4, Lemma 4.5), with the six neighbour vectors +-(0,-2k),
+-(k+1,k), +-(-k-1,k).
Proved by z3 (linear integer arithmetic, all k >= 2):
 D1  every outside square at such an x lies in one of the six neighbour translates T_k + lam;
 D2  the two outside squares never lie in a common neighbour translate;
 D3  no outside square lies in two neighbour translates (redundant given the tiling T_k + L_k, Lemma 4.5 [cited], which
     with D1, D2 gives exactly 3 world tiles; kept as a check).
 D0  no pinch points: T_k never owns exactly two diagonal squares at a vertex (makes the four orientations exhaustive).
Non-vacuity: (a) such seam ends exist for every k >= 2 (z3 sat at symbolic k, plus an explicit witness check);
(b) dropping the 'different pieces' hypothesis makes D2 satisfiable (one-owner two-square vertices are two-tile
points); (c) shrinking the neighbour set to five vectors breaks D1.
Usage: python3 dsz3.py"""
import z3
import diamondz3 as Z

def main():
    ok = True
    k = z3.Int("k"); x1, x2 = z3.Ints("x1 x2"); x = (x1, x2)
    sq = Z.around(x)                       # NE, NW, SW, SE
    inT = [Z.sqT(k, s) for s in sq]
    nT = z3.Sum(*[z3.If(c, 1, 0) for c in inT])
    NB = [(0, -2 * k), (k + 1, k), (-k - 1, k), (0, 2 * k), (-k - 1, -k), (k + 1, -k)]
    def inTr(s, lam): return Z.sqT(k, (s[0] - lam[0], s[1] - lam[1]))
    def owners(s): return [Z.piece_has(k, n, s) for n in Z.PIECES]
    base = [k >= 2, nT == 2]
    # the two inside squares are a, b (indices); split = no common owner
    res = []
    # D0 (R15 DS-1): no pinch points -- T_k never owns exactly two DIAGONAL squares at a vertex, so the two inside
    # squares at a two-square vertex are edge-adjacent and the four orientations below are exhaustive
    for (da, db) in ((0, 2), (1, 3)):
        s0 = z3.Solver(); s0.add(k >= 2, nT == 2, inT[da], inT[db])
        r0 = s0.check(); res.append(("D0 no pinch point (diagonal pair %d,%d)" % (da, db), r0)); ok &= r0 == z3.unsat
    for (ia, ib) in ((0, 1), (1, 2), (2, 3), (3, 0)):          # two T-squares at a boundary vertex are edge-adjacent
        others = [j for j in range(4) if j not in (ia, ib)]
        oa, ob = owners(sq[ia]), owners(sq[ib])
        split = z3.Not(z3.Or(*[z3.And(u, w) for u, w in zip(oa, ob)]))
        cfg = base + [inT[ia], inT[ib], split]
        for j in others:
            s = z3.Solver(); s.add(*cfg, z3.Not(z3.Or(*[inTr(sq[j], lam) for lam in NB])))
            r = s.check(); res.append(("D1", ia, ib, j, r)); ok &= r == z3.unsat
            for i1 in range(6):
                for i2 in range(i1 + 1, 6):
                    s = z3.Solver(); s.add(*cfg, inTr(sq[j], NB[i1]), inTr(sq[j], NB[i2]))
                    r = s.check(); ok &= r == z3.unsat
                    if r != z3.unsat: res.append(("D3", ia, ib, j, i1, i2, r))
        j1, j2 = others
        for i in range(6):
            s = z3.Solver(); s.add(*cfg, inTr(sq[j1], NB[i]), inTr(sq[j2], NB[i]))
            r = s.check(); ok &= r == z3.unsat
            if r != z3.unsat: res.append(("D2", ia, ib, i, r))
        # non-vacuity (b): without the split hypothesis D2 is satisfiable for some orientation
        nos = base + [inT[ia], inT[ib]]
        s = z3.Solver(); s.add(*nos, z3.Or(*[z3.And(inTr(sq[j1], NB[i]), inTr(sq[j2], NB[i])) for i in range(6)]))
        res.append(("mutant (b) no split hypothesis: D2 sat?", ia, ib, s.check()))
        # non-vacuity (a): split seam ends exist
        s = z3.Solver(); s.add(*cfg); res.append(("non-vacuity (a) seam end exists", ia, ib, s.check()))
    for r in res: print(" ", r)
    print("D1/D2/D3 all unsat:", ok)
    # (b) and (a) aggregated
    nb = sum(1 for r in res if r[0].startswith("mutant (b)") and r[-1] == z3.sat)
    na = sum(1 for r in res if r[0].startswith("non-vacuity (a)") and r[-1] == z3.sat)
    print("non-vacuity: seam-end orientations realised: %d / 4; orientations where dropping 'split' allows a two-tile point: %d / 4" % (na, nb))
    # (a') for every k >= 2 there is a split seam end: witnesses at the tips (k, k) and (-k, k), checked symbolically
    kk = z3.Int("kk"); ok_tip = True
    for tip in ((kk, kk), (-kk, kk)):
        sqt = Z.around(tip); s = z3.Solver()
        cnt = z3.Sum(*[z3.If(Z.sqT(kk, q_), 1, 0) for q_ in sqt])
        s.add(kk >= 2, z3.Not(cnt == 2)); ok_tip &= s.check() == z3.unsat
    print("non-vacuity: the tips (+-k, k) are two-square boundary vertices for every k >= 2:", ok_tip)
    # (c) five neighbour vectors only: D1 breaks
    five_broken = False
    for drop in range(6):
        nb5 = [v for i, v in enumerate(NB) if i != drop]
        for (ia, ib) in ((0, 1), (1, 2), (2, 3), (3, 0)):
            others = [j for j in range(4) if j not in (ia, ib)]
            oa, ob = owners(sq[ia]), owners(sq[ib])
            split = z3.Not(z3.Or(*[z3.And(u, w) for u, w in zip(oa, ob)]))
            for j in others:
                s = z3.Solver(); s.add(*base, inT[ia], inT[ib], split, z3.Not(z3.Or(*[inTr(sq[j], lam) for lam in nb5])))
                if s.check() == z3.sat: five_broken = True
    print("non-vacuity (c): dropping a neighbour vector breaks D1 for some choice:", five_broken)
    # numeric cross-check of the encoding (explicit sets, k = 2..40): world-tile count at every split two-square vertex
    import diamondsg as D
    from collections import Counter
    cnt = Counter()
    for kv in range(2, 41):
        Tsq = D.sqset(kv); P = D.pieces(kv)
        L = [(a * 0 + b * (kv + 1), a * (-2 * kv) + b * kv) for a in range(-3, 4) for b in range(-3, 4)]
        verts = {v for s_ in Tsq for v in D.V4(s_)}
        for xv in verts:
            sqv = [(xv[0], xv[1]), (xv[0] - 1, xv[1]), (xv[0] - 1, xv[1] - 1), (xv[0], xv[1] - 1)]
            mine = [s_ for s_ in sqv if s_ in Tsq]
            if len(mine) != 2: continue
            own = [{n for (n, sq_, _, _) in P if s_ in sq_} for s_ in mine]
            split = not (own[0] & own[1])
            tiles = {lam for s_ in sqv if s_ not in Tsq for lam in L if (s_[0] - lam[0], s_[1] - lam[1]) in Tsq}
            cnt[("split" if split else "one owner", 1 + len(tiles))] += 1
    print("numeric cross-check k = 2..40 (split/one-owner, world tiles at x):", dict(cnt))
    numeric_ok = all(n == 3 for (kind, n) in cnt if kind == "split") and cnt[("split", 3)] == 2 * 39
    print("numeric: every split two-square vertex is a triple point, 2 per k:", numeric_ok)
    ok &= na > 0 and nb > 0 and ok_tip and five_broken and numeric_ok
    print("RESULT", "PASS" if ok else "FAIL")

if __name__ == "__main__":
    main()
