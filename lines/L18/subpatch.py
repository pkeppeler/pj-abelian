"""Sub-patch structure of resolved gasket patches (task 2 / 4): for each piece G of generation <= gmax, its exact-formula
components (detect.patch_components); for the largest components, which of G's three parent contacts they touch
(distance from the contact point to the component, in cells), and the lattice offset between their linear parts.
Usage: python3 subpatch.py W a b side gmax"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import distance_transform_edt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline  # noqa
from lattice import period_lattice  # noqa
from detect import Data, box_of, seed_mask, patch_components  # noqa
from matplotlib.path import Path


def main():
    W = int(sys.argv[1]); a, b, side, gmax = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(a, b, side, min_size=20 / D.L)
    out = []
    for p in pcs:
        if p.gen == 0 or p.gen > gmax: continue
        Hs = p.circ.hess(); v1, v2, idx = period_lattice(*Hs); pmax = max(np.hypot(*v1), np.hypot(*v2))
        o = np.array([D.to_cell(q) for q in patch_outline(p, pcs, z)])
        bx = box_of(o, 3 + pmax + 0.15 * np.ptp(o, 0).max(), D.U.shape)
        cand = seed_mask(D.U[bx[0]:bx[1], bx[2]:bx[3]], Hs, v1, v2)
        comps, _ = patch_components(D, Hs, v1, v2, bx, cand)
        path = Path(o)
        big = []
        for c in comps:
            pr = np.argwhere(c) + [bx[0], bx[2]]
            fin = max(path.contains_points(pr, radius=2 + pmax).mean(), path.contains_points(pr, radius=-(2 + pmax)).mean())
            if fin >= 0.5 and c.sum() >= 0.03 * len(pr) and c.sum() >= 50: big.append(c)
        big.sort(key=lambda c: -c.sum())
        tot = sum(int(c.sum()) for c in big)
        rec = dict(id=p.id, gen=p.gen, bend=int(p.circ.k), n_sub=len(big), sizes=[int(c.sum()) for c in big[:6]])
        # which contacts each big component touches (within 2 + pmax cells)
        touch = []
        for c in big[:6]:
            dt = distance_transform_edt(~c)
            t = []
            for q, zc in p.contacts.items():
                r, cc = D.to_cell(zc); r, cc = int(round(r)) - bx[0], int(round(cc)) - bx[2]
                if 0 <= r < c.shape[0] and 0 <= cc < c.shape[1]: t.append(float(dt[r, cc]))
                else: t.append(np.inf)
            touch.append(t)
        rec["contact_dist"] = touch
        rec["share_top3"] = float(sum(rec["sizes"][:3]) / max(tot, 1))
        out.append(rec)
        print(rec, flush=True)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(out, open(os.path.join(work, f"sub_{tag}.json"), "w"))


if __name__ == "__main__":
    main()
