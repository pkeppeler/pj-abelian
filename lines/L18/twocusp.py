"""Two-cusp determination test (reopened task 1): data collection.

For every resolved gasket piece G (gens 1..gmax, rho >= 3) of a gap fill at width W:
* its sub-patches S (exact-formula components, >= 50 cells, placed on G's predicted patch);
* for each of G's three cusps (contacts z_Gi with parent i) that S touches (cell distance <= 3 + pmax), the exact formula
  of the parent sub-patch nearest to the cusp;
* exact rational integer data (beta, gamma) of S and of each parent formula (L15 convention:
  U* = x^T A x/2 + beta.x + gamma + p(x), p Lam_A-periodic with mean 0; x = (X, Y) global 1-based cell coordinates);
* the exact contact point z = -(A_S - A_i)^{-1} (beta_S - beta_i) and gap (critical value of q_S - q_i).
Writes tc_<tag>.json in L18_WORK.  Usage: python3 twocusp.py W a b side gmax"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
from matplotlib.path import Path
from scipy.ndimage import distance_transform_edt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline  # noqa
from lattice import period_lattice  # noqa
from detect import Data, box_of, seed_mask, patch_components  # noqa
from locality import Formula  # noqa
from cusp import formula_near, formulas_near  # noqa


def exact_data(F, Hs):
    """(beta, gamma) exact for a learnt Formula F with Hessian Hs."""
    A, B, C = (Fr(x) for x in Hs)
    v1, v2 = F.v1, F.v2; d2 = 2 * F.d
    # beta . v_k = g_k / (2d)
    g1, g2 = Fr(F.g1, d2), Fr(F.g2, d2)
    det = v1[0] * v2[1] - v1[1] * v2[0]
    bx = (g1 * v2[1] - g2 * v1[1]) / det; by = (-g1 * v2[0] + g2 * v1[0]) / det
    dd = F.dd
    tot = Fr(0)
    for cid, T in F.T.items():
        N1, N2 = divmod(cid, dd)
        rx = Fr(N1, dd) * v1[0] + Fr(N2, dd) * v2[0]; ry = Fr(N1, dd) * v1[1] + Fr(N2, dd) * v2[1]
        tot += Fr(T, d2) - (bx * rx + by * ry)
    phis = -tot / len(F.T)                       # phi(s) so that mean phi = 0
    SX, SY = F.SX, F.SY
    Rs = F.Us - (A * SX * SX + B * SY * SY + 2 * C * SX * SY) / 2
    gamma = Rs - (bx * SX + by * SY) - phis
    return (bx, by), gamma


def contact(HS, bS, gS, Hi, bi, gi):
    a, b, c = (Fr(x) - Fr(y) for x, y in zip(HS, Hi))
    lx, ly = bS[0] - bi[0], bS[1] - bi[1]; k = gS - gi
    det = a * b - c * c
    zx = -(b * lx - c * ly) / det; zy = -(-c * lx + a * ly) / det
    gap = k + (lx * zx + ly * zy) / 2
    return (zx, zy), gap


def fs(x): return str(x)


def main():
    W = int(sys.argv[1]); a, b, side, gmax = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(a, b, side, min_size=20 / D.L)
    out = []
    pcache = {}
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
        path = Path(o)
        for ci, c in enumerate(comps):
            if c.sum() < 50: continue
            pr = np.argwhere(c) + [bx[0], bx[2]]
            fin = max(path.contains_points(pr, radius=2 + pmax).mean(), path.contains_points(pr, radius=-(2 + pmax)).mean())
            if fin < 0.5: continue
            # formula of S at its deepest cell
            from scipy.ndimage import distance_transform_cdt
            dist = distance_transform_cdt(c & cand, metric="chessboard")
            sr, sc = np.unravel_index(np.argmax(dist), dist.shape)
            FS = Formula(D, Hs, v1, v2, sr + bx[0], sc + bx[2])
            if not FS.complete: continue
            bS, gS = exact_data(FS, Hs)
            dt = distance_transform_edt(~c)
            rec = dict(W=W, gap=[str(a), str(b)], side=side, G=G.id, gen=G.gen, bend=int(G.circ.k), hess=[fs(x) for x in Hs],
                       cells=int(c.sum()), beta=[fs(bS[0]), fs(bS[1])], gamma=fs(gS), cusps=[])
            for i, zc in G.contacts.items():
                r, cc = D.to_cell(zc); rr_, cc_ = int(round(r)) - bx[0], int(round(cc)) - bx[2]
                if not (0 <= rr_ < c.shape[0] and 0 <= cc_ < c.shape[1]): continue
                dcusp = float(dt[rr_, cc_])
                if dcusp > 3 + pmax: continue
                key = (i, round(r), round(cc))
                if key not in pcache:
                    Hi = pcs[i].circ.hess()
                    pcache[key] = [(Hi,) + exact_data(Fi, Hi) for Fi in formulas_near(D, pcs[i], zc, int(3 * pmax + 80))]
                if not pcache[key]: continue
                Xc, Yc = cc + D.x0 + 1, r + D.y0 + 1   # continuum cusp in global (X, Y)
                cands = []
                for (Hi, bi, gi) in pcache[key]:
                    (zx, zy), gp = contact(Hs, bS, gS, Hi, bi, gi)
                    cands.append(dict(parent_beta=[fs(bi[0]), fs(bi[1])], parent_gamma=fs(gi), z=[fs(zx), fs(zy)], gap=fs(gp),
                                      z_minus_cont=[float(zx) - Xc, float(zy) - Yc]))
                c0_ = cands[0]
                rec["cusps"].append(dict(parent=i, parent_bend=int(pcs[i].circ.k), parent_gen=pcs[i].gen,
                                         parent_hess=[fs(x) for x in pcache[key][0][0]], cusp_cont=[float(Xc), float(Yc)],
                                         dist_S_to_cusp=dcusp, cands=cands, **{k_: c0_[k_] for k_ in c0_}))
            out.append(rec)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(out, open(os.path.join(work, f"tc2_{tag}.json"), "w"))
    n2 = sum(1 for r in out if len(r["cusps"]) >= 2)
    print(tag, "sub-patches", len(out), "touching >= 2 cusps", n2, flush=True)


if __name__ == "__main__":
    main()
