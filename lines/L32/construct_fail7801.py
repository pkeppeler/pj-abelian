"""L32: diagnostic for the 2 tangency Hessians at W=7801 that fail the pre-registered test T (ids 916, 936).
Exploratory, post hoc. Uses only owned cells whose 4 neighbours are owned (L29 fit exact there), matches against
all phases of P(A), and reports the distance (to the nearest unowned cell) of the mismatches of the best alignment.
Usage: python3 construct_fail7801.py DATA_DIR"""
import sys, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
DATA = sys.argv[1]; sys.argv = [sys.argv[0], "x", "1"]; sys.path.insert(0, "/home/user/pj-abelian/lines/L32")
import construct as C
D = DATA.rstrip("/") + "/"
recs = json.load(open(D + "w7801_patches.json"))["pieces"]; own = np.load(D + "w7801_patch_owner.npz")["owner"]
for r in recs:
    if C.kind_of(tuple(Fr(x) for x in r["A"])) != "tangency" or r["id"] not in (916, 936): continue
    A = tuple(Fr(x) for x in r["A"]); T = C.Torus(A)
    m = own == r["id"]; it = m.copy()
    it[1:, :] &= m[:-1, :]; it[:-1, :] &= m[1:, :]; it[:, 1:] &= m[:, :-1]; it[:, :-1] &= m[:, 1:]
    it[0, :] = False; it[:, 0] = False  # quarter edges: neighbours across symmetry axes not modelled
    rr, cc = np.nonzero(it); Y = rr + 1; X = cc + 1
    Ld = C.fn_lap(r, X, Y)
    res = Counter(zip(*T.key_arr(X, Y))); 
    print("id", r["id"], "A", tuple(map(str, A)), "owned", m.sum(), "interior", it.sum(), "residues covered", len(res), "/", T.det, "Lap values", dict(Counter(Ld.tolist())))
    _, Es, div = C.construct(A)
    best = []
    for ei, E in enumerate(Es):
        for (p, q), (s, t) in C.SYM:
            GX, GY = p * X + q * Y, s * X + t * Y
            for sx, sy in T.pts:
                k1, k2 = T.key_arr(GX + sx, GY + sy); mm = int((E[k1, k2] != Ld).sum()); best.append(mm)
    print("   |P|", len(Es), "min mismatches on interior owned cells:", min(best))
    # locate mismatches of the best alignment; distance to nearest unowned cell
    from scipy.ndimage import distance_transform_cdt
    dist = distance_transform_cdt(m, metric="taxicab")
    bestv, arg = 10**9, None
    for E in Es:
        for (p, q), (s, t) in C.SYM:
            GX, GY = p * X + q * Y, s * X + t * Y
            for sx, sy in T.pts:
                k1, k2 = T.key_arr(GX + sx, GY + sy); bad = E[k1, k2] != Ld
                if bad.sum() < bestv: bestv, arg = int(bad.sum()), bad
    print("   best alignment mismatch distances to unowned:", sorted(Counter(dist[rr[arg], cc[arg]].tolist()).items()), " all interior dist:", sorted(Counter(dist[rr, cc].tolist()).items())[:6])
