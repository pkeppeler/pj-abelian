"""Is the child's integer data singled out by its parent near the cusp? (task 4)
For G and parent i at contact z: the true child formula F_G (learnt from U*) and the family of integer variants with the
same Hessian and the same periodic pattern up to translation: F_t,m(x) = F_G(x + t) + m.x + c, t over coset
representatives of Z^2/Lam_G, m in {-M..M}^2 (translations by Lam_G are integer linear terms, so this is the whole
family up to constants). Score of a candidate = number of cells within R of z where F_i(x) - F_t,m(x) equals its most
common value (best constant c). Reports the rank of the true candidate (t = 0, m = 0) and the best competitor's score.
Usage: python3 cuspcand.py W a b side gmax"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build  # noqa
from lattice import period_lattice  # noqa
from detect import Data  # noqa
from cusp import formula_near  # noqa


def main():
    W = int(sys.argv[1]); a, b, side, gmax = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    M = 2
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(a, b, side, min_size=20 / D.L)
    out = []
    for G in pcs:
        if G.gen == 0 or G.gen > gmax: continue
        v1, v2, idx = period_lattice(*G.circ.hess()); pG = max(np.hypot(*v1), np.hypot(*v2))
        # coset representatives of Z^2 / Lam_G inside the fundamental parallelogram
        reps = []
        det = v1[0] * v2[1] - v1[1] * v2[0]
        T = int(abs(v1[0]) + abs(v2[0]) + abs(v1[1]) + abs(v2[1])) + 1
        seen = {(0, 0)}; reps.append((0, 0))
        for tx in range(-T, T + 1):
            for ty in range(-T, T + 1):
                N1 = v2[1] * tx - v2[0] * ty; N2 = -v1[1] * tx + v1[0] * ty
                key = (N1 % abs(det), N2 % abs(det))
                if key in seen: continue
                seen.add(key); reps.append((tx, ty))
        assert len(reps) == idx, (len(reps), idx)
        for i, zc in G.contacts.items():
            R = int(3 * pG + 20)
            FG = formula_near(D, G, zc, R + int(4 * pG)); Fi = formula_near(D, pcs[i], zc, R + 60)
            if FG is None or Fi is None: continue
            r, c = map(int, np.round(D.to_cell(zc)))
            P = R + T + 2
            rr, cc = np.mgrid[r - P:r + P + 1, c - P:c + P + 1]
            vG, okG = FG.predict(rr, cc)
            ri, ci = np.mgrid[r - R:r + R + 1, c - R:c + R + 1]
            vi, oki = Fi.predict(ri, ci)
            disk = ((ri - r) ** 2 + (ci - c) ** 2 <= R * R) & oki
            X = ci + D.x0 + 1; Y = ri + D.y0 + 1
            scores = []
            for (tx, ty) in reps:
                sub = vG[P - R + ty:P + R + 1 + ty, P - R + tx:P + R + 1 + tx]
                okc = okG[P - R + ty:P + R + 1 + ty, P - R + tx:P + R + 1 + tx] & disk
                for mx in range(-M, M + 1):
                    for my in range(-M, M + 1):
                        d = (vi - sub - mx * X - my * Y)[okc]
                        if len(d) == 0: scores.append((0, tx, ty, mx, my)); continue
                        vals, cnt = np.unique(d, return_counts=True)
                        scores.append((int(cnt.max()), tx, ty, mx, my))
            true = [s for s in scores if s[1:] == (0, 0, 0, 0)][0][0]
            sc = sorted(scores, reverse=True)
            rank = 1 + sum(1 for s in scores if s[0] > true)
            best_other = max(s[0] for s in scores if s[1:] != (0, 0, 0, 0))
            rec = dict(G=G.id, gen=G.gen, bend=int(G.circ.k), parent=i, parent_bend=int(pcs[i].circ.k), n_cand=len(scores),
                       true_score=true, rank=rank, best_other=best_other, top3=[list(s) for s in sc[:3]])
            out.append(rec); print(rec, flush=True)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(out, open(os.path.join(work, f"cuspcand_{tag}.json"), "w"))


if __name__ == "__main__":
    main()
