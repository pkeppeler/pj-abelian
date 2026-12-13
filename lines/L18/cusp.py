"""Do a child's exact formulas share cells with its parents' near the contacts? (task 4)
For a gasket piece G and each parent i: F_i = exact formula of the parent sub-patch nearest to the contact z_Gi,
F_G = exact formula of G's sub-patch nearest to z_Gi (both learnt from U* at deep seeds). Overlap O = cells within R of
z_Gi where U* = F_i = F_G. If O meets every coset of Lam_G (and two lattice translates of each), then F_G restricted to
Lam_G-cosets is pinned by the parent's values on O: given A_G, the child's integer data are a function of the parent's
formula and of the overlap set. Reports |O|, coset coverage, and the same for a decoy (the third parent's formula).
Usage: python3 cusp.py W a b side gmax"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import label, distance_transform_cdt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build  # noqa
from lattice import period_lattice  # noqa
from detect import Data, seed_mask  # noqa
from locality import Formula  # noqa


def formulas_near(D, p, zc, rad, k=4):
    """up to k exact formulas of piece p from its deep components nearest to the contact zc (nearest first)."""
    Hs = p.circ.hess(); v1, v2, _ = period_lattice(*Hs)
    r, c = map(int, np.round(D.to_cell(zc)))
    r0, r1, c0, c1 = max(r - rad, 0), min(r + rad + 1, D.U.shape[0]), max(c - rad, 0), min(c + rad + 1, D.U.shape[1])
    cand = seed_mask(D.U[r0:r1, c0:c1], Hs, v1, v2)
    dist = distance_transform_cdt(cand, metric="chessboard")
    comp, n = label(dist >= 2)
    out = []
    if n == 0: return out
    pts = np.argwhere(comp > 0); d2 = ((pts - [r - r0, c - c0]) ** 2).sum(1)
    order = []
    for idx in np.argsort(d2):
        cid = comp[tuple(pts[idx])]
        if cid not in order: order.append(cid)
        if len(order) >= k: break
    for cid in order:
        sel = np.argwhere((comp == cid) & (dist == dist[comp == cid].max()))[0]
        F = Formula(D, Hs, v1, v2, sel[0] + r0, sel[1] + c0)
        if F.complete: out.append(F)
    return out


def formula_near(D, p, zc, rad):
    Hs = p.circ.hess(); v1, v2, _ = period_lattice(*Hs)
    r, c = map(int, np.round(D.to_cell(zc)))
    r0, r1, c0, c1 = max(r - rad, 0), min(r + rad + 1, D.U.shape[0]), max(c - rad, 0), min(c + rad + 1, D.U.shape[1])
    cand = seed_mask(D.U[r0:r1, c0:c1], Hs, v1, v2)
    dist = distance_transform_cdt(cand, metric="chessboard")
    comp, n = label(dist >= 2)
    if n == 0: return None
    # component whose deep cells are nearest to the contact
    pts = np.argwhere(comp > 0); d2 = ((pts - [r - r0, c - c0]) ** 2).sum(1)
    cid = comp[tuple(pts[d2.argmin()])]
    sel = np.argwhere((comp == cid) & (dist == dist[comp == cid].max()))[0]
    F = Formula(D, Hs, v1, v2, sel[0] + r0, sel[1] + c0)
    return F if F.complete else None


def main():
    W = int(sys.argv[1]); a, b, side, gmax = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(a, b, side, min_size=20 / D.L)
    out = []
    for G in pcs:
        if G.gen == 0 or G.gen > gmax: continue
        vG1, vG2, idxG = period_lattice(*G.circ.hess()); pG = max(np.hypot(*vG1), np.hypot(*vG2))
        for i, zc in G.contacts.items():
            R = int(3 * pG + 20)
            FG = formula_near(D, G, zc, R + int(4 * pG)); Fi = formula_near(D, pcs[i], zc, R + 60)
            k = [q for q in G.parents if q != i][0]
            Fk = formula_near(D, pcs[k], zc, R + 60)
            if FG is None or Fi is None: out.append(dict(G=G.id, gen=G.gen, bend=int(G.circ.k), parent=i, ok=False)); continue
            r, c = map(int, np.round(D.to_cell(zc)))
            rr, cc = np.mgrid[max(r - R, 1):min(r + R + 1, D.U.shape[0] - 1), max(c - R, 1):min(c + R + 1, D.U.shape[1] - 1)]
            U = D.U[rr, cc]
            vG, okG = FG.predict(rr, cc); vi, oki = Fi.predict(rr, cc)
            O = okG & oki & (vG == U) & (vi == U)
            rec = dict(G=G.id, gen=G.gen, bend=int(G.circ.k), parent=i, parent_bend=int(pcs[i].circ.k), ok=True,
                       overlap=int(O.sum()), G_cells=int((okG & (vG == U)).sum()), parent_cells=int((oki & (vi == U)).sum()))
            # coset coverage of Lam_G on O (and number of distinct lattice translates per coset)
            f1, f2, cid = FG._coords(rr, cc)
            cs = cid[O]; tr = (f1[O] * 100003 + f2[O])
            per = {}
            for cc_, t_ in zip(cs.tolist(), tr.tolist()): per.setdefault(cc_, set()).add(t_)
            rec["cosets_hit"] = len(per); rec["index"] = idxG
            rec["cosets_hit_twice"] = sum(1 for v in per.values() if len(v) >= 2)
            if Fk is not None:
                vk, okk = Fk.predict(rr, cc)
                rec["decoy_overlap"] = int((okG & okk & (vG == U) & (vk == U)).sum())
            out.append(rec); print(rec, flush=True)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(out, open(os.path.join(work, f"cusp_{tag}.json"), "w"))


if __name__ == "__main__":
    main()
