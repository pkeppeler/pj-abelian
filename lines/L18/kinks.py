"""Kink-line endpoints (reopened task 2). For each resolved gasket piece G (gens 1..gmax, rho >= 3) its big sub-patches
(exact-formula components >= 50 cells on G's predicted patch). A kink between sub-patches S_a, S_b = cells where both
formulas hold (S_a & S_b; U = min(F_a, F_b) there, L15 law 4). For each kink (8-connected pieces of S_a & S_b with
>= 5 cells) its two extremities (double-sweep geodesic farthest pair inside the kink) are classified:
  cusp      within 3 + 1.5 pmax cells of one of G's three parent contacts (L x continuum),
  junction  within 2 + pmax cells of another kink of the same piece (kinks are dashed at the period scale),
  childcusp within 3 + 1.5 pmax of a contact of G with one of its children (min_size 20 cells),
  boundary  otherwise (ends on the patch boundary away from cusps).
Usage: python3 kinks.py W a b side gmax"""
import os, sys, json
from fractions import Fraction as Fr
from collections import deque
import numpy as np
from matplotlib.path import Path
from scipy.ndimage import label, binary_dilation, distance_transform_edt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline  # noqa
from lattice import period_lattice  # noqa
from detect import Data, box_of, seed_mask, patch_components  # noqa


def far(cells, start):
    S = {tuple(c) for c in cells}; q = deque([tuple(start)]); dist = {tuple(start): 0}
    while q:
        u = q.popleft()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                v = (u[0] + dr, u[1] + dc)
                if v in S and v not in dist: dist[v] = dist[u] + 1; q.append(v)
    v = max(dist, key=dist.get); return v, dist[v]


def main():
    W = int(sys.argv[1]); a, b, side, gmax = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(a, b, side, min_size=20 / D.L)
    out = []
    for G in pcs:
        if G.gen == 0 or G.gen > gmax: continue
        Hs = G.circ.hess(); v1, v2, idx = period_lattice(*Hs); pmax = max(np.hypot(*v1), np.hypot(*v2))
        o = np.array([D.to_cell(q) for q in patch_outline(G, pcs, z)])
        tri = np.array([D.to_cell(q) for q in G.contacts.values()])
        size = max(np.linalg.norm(tri[i] - tri[j]) for i in range(3) for j in range(i + 1, 3))
        if size / pmax < 3: continue
        bx = box_of(o, 3 + pmax + 0.15 * np.ptp(o, 0).max(), D.U.shape)
        if bx[1] - bx[0] < 5 or bx[3] - bx[2] < 5: continue
        cand = seed_mask(D.U[bx[0]:bx[1], bx[2]:bx[3]], Hs, v1, v2)
        comps, _ = patch_components(D, Hs, v1, v2, bx, cand)
        path = Path(o); big = []
        for c in comps:
            if c.sum() < 50: continue
            pr = np.argwhere(c) + [bx[0], bx[2]]
            fin = max(path.contains_points(pr, radius=2 + pmax).mean(), path.contains_points(pr, radius=-(2 + pmax)).mean())
            if fin >= 0.5: big.append(c)
        cusp_cells = tri - [bx[0], bx[2]]
        kids = [q for q in pcs if G.id in q.parents]
        child_cells = np.array([D.to_cell(q.contacts[G.id]) for q in kids]) - [bx[0], bx[2]] if kids else np.zeros((0, 2))
        kinks = []
        for i in range(len(big)):
            for j in range(i + 1, len(big)):
                inter = big[i] & big[j]
                if not inter.any(): continue
                # the kink is dashed (cells on the line F_a = F_b where both hold): bridge gaps up to ~pmax
                rad = int(np.ceil(pmax / 2)) + 1
                bridged = binary_dilation(inter, iterations=rad)
                lab, n = label(bridged, structure=np.ones((3, 3)))
                for k in range(1, n + 1):
                    cells = np.argwhere((lab == k) & inter)
                    if len(cells) < 3: continue
                    ext = np.ptp(cells, 0).max()
                    if ext < 2 * pmax: continue
                    d0 = ((cells - cells[0]) ** 2).sum(1); e1 = tuple(cells[d0.argmax()])
                    d1 = ((cells - e1) ** 2).sum(1); e2 = tuple(cells[d1.argmax()]); L_ = float(np.sqrt(d1.max()))
                    kinks.append(dict(pair=(i, j), cells=cells, ends=[e1, e2], length=L_))
        rec = dict(W=W, G=G.id, gen=G.gen, bend=int(G.circ.k), n_sub=len(big), n_kinks=len(kinks), kinks=[])
        allk = [np.zeros(big[0].shape, bool) for _ in kinks] if kinks else []
        for t, k in enumerate(kinks): allk[t][tuple(k["cells"].T)] = True
        for t, k in enumerate(kinks):
            others = np.zeros(big[0].shape, bool)
            for s, m in enumerate(allk):
                if s != t: others |= m
            dto = distance_transform_edt(~others) if others.any() else None
            cls = []
            for e in k["ends"]:
                dc = float(np.sqrt(((cusp_cells - e) ** 2).sum(1)).min())
                dj = float(dto[e]) if dto is not None else np.inf
                dk = float(np.sqrt(((child_cells - e) ** 2).sum(1)).min()) if len(child_cells) else np.inf
                cls.append("cusp" if dc <= 3 + 1.5 * pmax else ("junction" if dj <= 2 + pmax else
                           ("childcusp" if dk <= 3 + 1.5 * pmax else "boundary")))
                cls[-1] = (cls[-1], round(dc, 1), round(dj, 1) if dj != np.inf else None, round(dk, 1) if dk != np.inf else None)
            rec["kinks"].append(dict(pair=k["pair"], length=k["length"], ends=cls))
        out.append(rec)
        print(W, G.gen, G.circ.k, "sub", len(big), [(kk["length"], [e[0] for e in kk["ends"]]) for kk in rec["kinks"]], flush=True)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(out, open(os.path.join(work, f"kinks_{tag}.json"), "w"))


if __name__ == "__main__":
    main()
