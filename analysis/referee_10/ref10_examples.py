"""Referee 10: dump the local data at the smallest examples, for checking by hand.
For each (circle, x): g on the 3x3 block around x, Lap g(x), owners of the four squares at x (pieces of levels 1-2
of T_0), and for each covering pair: cent (doubled), slope, the vectors, and which adjacency holds.
Usage: python3 ref10_examples.py"""
import sys
from ref10_web import *

EX = [((12, (7, 12)), None), ((12, (17, 12)), None), ((28, (7, 20)), (-1, -1)), ((28, (7, 20)), (-1, 0)),
      ((52, (7, 28)), (-2, 0)), ((33, (17, 30)), (1, 0))]

def main():
    quads, tiles, get = R8.build(60)
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        R8.check_tile(tiles[C]); tiles[C].lap = R8.lap_pattern(tiles[C], get)
    VEC = {}
    for C in tiles:
        VEC[C] = vectors(C, tiles)
        for P in tiles[C].quad[1:4]:
            if P[0] == 1: VEC[P] = vectors(P, tiles)
    for C, x0 in EX:
        T = tiles[C]; fI = R8.inner(T.S); fT = R8.foot(T.S)
        g = odometer(T, {x: (T.lap[x] if x in fI else 1) for x in fT})
        print("=" * 100); print("circle", C, "parents", T.quad[1:4], "kind", kind(T), "doubled cent(T_0)", T.cen2)
        print("  v_i0, a_i0 (i = 1, 2, 3):", [(v, a) for v, a, P in VEC[C]])
        print("  squares of T_0:", sorted(T.S))
        pcs = [make_piece(C, (0, 0), ((0, 0),), get, g)]
        for P, sh, path in subpieces(pcs[0], get, tiles):
            p1 = make_piece(P, sh, path, get, g); pcs.append(p1)
            for P2, sh2, path2 in subpieces(p1, get, tiles): pcs.append(make_piece(P2, sh2, path2, get, g))
        for p in pcs[1:]:
            if p.lvl == 1: print(f"  level-1 {p.path[1]} circle {p.C} squares {sorted(p.S)} cent2 {p.cen2} slope {tuple(str(z) for z in p.slope)}")
        xs = [x0] if x0 else sorted(fT)
        for x in xs:
            L = lap(g, x)
            # restrict to x where some S pair fails (when x0 is None)
            js = [p for p in pcs[1:] if x in p.V]
            rows = []
            for a in range(len(js)):
                for b in range(a + 1, len(js)):
                    p, q = js[a], js[b]; U = p.V | q.V
                    if not all(z in U for z in nbar(x)): continue
                    t = classify(p, q, VEC); pr, full = preds(x, p, q)
                    rows.append((p, q, t, pr, full))
            if x0 is None and not any('S' in t and pr['Q'] != L for p, q, t, pr, full in rows): continue
            print(f"  --- x = {x}, x in dT_0: {x not in fI}, Lap g(x) = {L}")
            print("      g on 3x3 (rows top to bottom):")
            for dy in (1, 0, -1):
                print("        ", [g((x[0] + dx, x[1] + dy)) for dx in (-1, 0, 1)])
            own = {nm: [p.path[1:] for p in pcs[1:] if y in p.S] for nm, y in zip(("NE", "NW", "SW", "SE"), sqs(x))}
            print("      owners:", own)
            for p, q, t, pr, full in rows:
                if not t: continue
                print(f"      pair {p.path[1:]} {p.C} cent2 {p.cen2} slope {tuple(str(z) for z in p.slope)} | "
                      f"{q.path[1:]} {q.C} cent2 {q.cen2} slope {tuple(str(z) for z in q.slope)} : {sorted(t)}, "
                      f"pred(V,Q,W) = {pr['V']},{pr['Q']},{pr['W']}, covers all 4 squares: {full}")
                for (h, h0) in ((p, q), (q, p)):
                    if h0.C[0] > 1 and h.C in tiles[h0.C].quad[1:4] if h0.C in tiles else False:
                        for v, a, P in VEC[h0.C]:
                            if P == h.C:
                                print(f"         parent {h.C} of {h0.C}: v_i0 = {v}, a_i0 = {a}; "
                                      f"(v_i0+v_0i) = {ga(v, gm(I, v))}, (a_i0+a_0i) = {ga(a, gm((0, -1), a))}")

if __name__ == '__main__':
    main()
