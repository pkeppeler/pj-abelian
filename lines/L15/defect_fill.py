"""Test: defect strips are predicted exactly by the local least fill with boundary data min(F_i, F_j).

For each adjacent same-Hessian pair (i, j): R = cells within Chebyshev distance r of both patches that are not in the
interior of either (cells of i or j whose whole 3x3 neighbourhood is in the same patch are kept fixed), restricted to
cells owned by i, j or nobody. Boundary data m = min(F_i, F_j) (exact). Prediction w = least_fill(m, R).
Report cells of R where w == U (should be all), per pair, plus the defect cells (w < m).
"""
import os, sys, json, collections
import numpy as np
from scipy.ndimage import binary_dilation, binary_erosion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from segment import eval_F, extended
from common import load_q
from localsolve import least_fill


def pair_fill(U, owner, Pi, Pj, i, j, r=4):
    ys = np.concatenate([Pi.ys, Pj.ys]); xs = np.concatenate([Pi.xs, Pj.xs])
    pad = r + 2
    r0, r1 = max(0, ys.min() - pad), min(U.shape[0], ys.max() + pad + 1)
    c0, c1 = max(0, xs.min() - pad), min(U.shape[1], xs.max() + pad + 1)
    Fi, Di = eval_F(slice(r0, r1), slice(c0, c1), Pi.A, Pi.beta, Pi.gamma, Pi.p, *Pi.lat)
    Fj, Dj = eval_F(slice(r0, r1), slice(c0, c1), Pj.A, Pj.beta, Pj.gamma, Pj.p, *Pj.lat)
    D = int(np.lcm(Di, Dj)); Fi = Fi * (D // Di); Fj = Fj * (D // Dj)
    if ((Fi % D) != 0).any() or ((Fj % D) != 0).any():
        raise ValueError("non-integer F")
    Fi //= D; Fj //= D
    Uu = U[r0:r1, c0:c1]
    mi = np.zeros(Uu.shape, bool); mi[Pi.ys - r0, Pi.xs - c0] = True
    mj = np.zeros(Uu.shape, bool); mj[Pj.ys - r0, Pj.xs - c0] = True
    K = np.ones((2 * r + 1, 2 * r + 1), bool)
    own = owner[r0:r1, c0:c1]
    R = binary_dilation(mi, K) & binary_dilation(mj, K) & ((own == i) | (own == j) | (own < 0))
    R[0] = R[-1] = False; R[:, 0] = R[:, -1] = False
    m = np.minimum(Fi, Fj)
    # the principle needs exact boundary data: shrink R away from cells where U != m outside R (ends of the
    # defect line, where third pieces meet), until the outer boundary carries U == m.
    R0 = R.copy()
    for _ in range(50):
        ob = binary_dilation(R, np.ones((3, 3), bool)) & ~R
        badb = ob & (Uu != m)
        if not badb.any(): break
        R &= ~binary_dilation(badb, np.ones((2 * r + 3, 2 * r + 3), bool))
    ob = binary_dilation(R, np.ones((3, 3), bool)) & ~R
    bnd_ok = bool((Uu[ob] == m[ob]).all())
    if not R.any():
        return dict(R=0, ok=0, boundary_exact=bnd_ok, boundary_cells=0, boundary_bad=0, defect=0, vmax=0, R0=int(R0.sum()))
    w, v = least_fill(m, R)
    ok = Uu[R] == w[R]
    return dict(R0=int(R0.sum()), R=int(R.sum()), ok=int(ok.sum()), boundary_exact=bnd_ok, boundary_cells=int(ob.sum()),
                boundary_bad=int((Uu[ob] != m[ob]).sum()), defect=int((v[R] > 0).sum()), vmax=int(v.max()))


def main():
    global DIFF
    W = int(sys.argv[1]); DIFF = len(sys.argv) > 2 and sys.argv[2] == "diff"
    Z = load(W); eq, Uq, H = load_q(W); U = extended(Uq, W, H, Z["M"]).astype(np.int64)
    owner = Z["owner"]; ps = Z["patches"]
    pairs = collections.Counter()
    for a_, b_ in ((owner[:, :-1], owner[:, 1:]), (owner[:-1, :], owner[1:, :])):
        mm = (a_ >= 0) & (b_ >= 0) & (a_ != b_)
        for i, j in zip(a_[mm], b_[mm]): pairs[(int(min(i, j)), int(max(i, j)))] += 1
    cnt = collections.Counter(); out = []
    for (i, j), n in pairs.items():
        if (ps[i].A != ps[j].A) != DIFF: continue
        try:
            res = pair_fill(U, owner, ps[i], ps[j], i, j)
        except ValueError as ex:
            cnt["skipped: " + str(ex)[:30]] += 1; continue
        res.update(i=i, j=j, A=[str(x) for x in ps[i].A])
        out.append(res)
        cnt["pairs"] += 1; cnt["R0"] += res["R0"]; cnt["R"] += res["R"]; cnt["ok"] += res["ok"]
        cnt["pairs_exact"] += res["ok"] == res["R"]
        cnt["boundary_exact"] += res["boundary_exact"]
        cnt["pairs_exact_given_boundary"] += (res["ok"] == res["R"]) and res["boundary_exact"]
        cnt["defect_cells"] += res["defect"]
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"defect_fill_{W}{'_diff' if DIFF else ''}.json"), "w"))
    print(W, "different-A pairs" if DIFF else "same-A pairs", dict(cnt), "cell accuracy %.6f" % (cnt["ok"] / cnt["R"]))
    for o in sorted(out, key=lambda o: o["ok"] - o["R"])[:8]:
        if o["ok"] < o["R"]: print("  ", o)


if __name__ == "__main__":
    main()
