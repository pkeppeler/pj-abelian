"""Defect lines between sub-pieces (adjacent patches with the same Hessian A).

For each adjacent pair (i, j) with A_i = A_j: dbeta = beta_j - beta_i (must lie in M_A = Z^2 + A Z^2), and the test
   U == min(F_i, F_j)  on the strip S = {cells within distance r of both patches} (r = 3, Chebyshev),
plus the predicted defect cells {x in S : F_i(x) == F_j(x)} and the direction of the defect line (perpendicular to
dbeta, since F_i - F_j = dbeta.x + const + periodic). Prints a summary; writes results/defects_W.json.
"""
import os, sys, json, collections
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_dilation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from segment import eval_F, extended
from common import load_q

def in_MA(v, A):
    """v in Z^2 + A Z^2 ?  (solve v - A t in Z^2 for t in a period box)."""
    a, b, c = A
    D = 1
    for x in (a, b, c): D = D * x.denominator // np.gcd(D, x.denominator)
    for t1 in range(D):
        for t2 in range(D):
            w = (v[0] - a * t1 - c * t2, v[1] - c * t1 - b * t2)
            if w[0].denominator == 1 and w[1].denominator == 1:
                return (t1, t2), (int(w[0]), int(w[1]))
    return None

def main():
    W = int(sys.argv[1]); r = 3
    Z = load(W); eq, Uq, H = load_q(W); U = extended(Uq, W, H, Z["M"]).astype(np.int64)
    owner = Z["owner"]; ps = Z["patches"]
    pairs = collections.Counter()
    for a_, b_ in ((owner[:, :-1], owner[:, 1:]), (owner[:-1, :], owner[1:, :])):
        m = (a_ >= 0) & (b_ >= 0) & (a_ != b_)
        for i, j in zip(a_[m], b_[m]): pairs[(min(i, j), max(i, j))] += 1
    out = []; cnt = collections.Counter()
    K = np.ones((2 * r + 1, 2 * r + 1), bool)
    for (i, j), n in pairs.items():
        Pi, Pj = ps[i], ps[j]
        if Pi.A != Pj.A: continue
        ys = np.concatenate([Pi.ys, Pj.ys]); xs = np.concatenate([Pi.xs, Pj.xs])
        r0, r1, c0, c1 = max(0, ys.min() - r), ys.max() + r + 1, max(0, xs.min() - r), xs.max() + r + 1
        r1 = min(r1, U.shape[0]); c1 = min(c1, U.shape[1])
        Fi, Di = eval_F(slice(r0, r1), slice(c0, c1), Pi.A, Pi.beta, Pi.gamma, Pi.p, *Pi.lat)
        Fj, Dj = eval_F(slice(r0, r1), slice(c0, c1), Pj.A, Pj.beta, Pj.gamma, Pj.p, *Pj.lat)
        D = int(np.lcm(Di, Dj)); Fi = Fi * (D // Di); Fj = Fj * (D // Dj); Uu = U[r0:r1, c0:c1] * D
        mi = np.zeros(Uu.shape, bool); mi[Pi.ys - r0, Pi.xs - c0] = True
        mj = np.zeros(Uu.shape, bool); mj[Pj.ys - r0, Pj.xs - c0] = True
        S = binary_dilation(mi, K) & binary_dilation(mj, K)
        own = owner[r0:r1, c0:c1]
        S &= (own == i) | (own == j) | (own < 0)
        mn = np.minimum(Fi, Fj)
        ok = (Uu[S] == mn[S])
        dev = (Uu - mn)[S] // D
        tieS = (Fi == Fj)[S]
        for dv, tv in zip(dev[~ok], tieS[~ok]): cnt[f"fail dev={dv} tie={bool(tv)}"] += 1
        cnt["tie cells"] += int(tieS.sum()); cnt["tie cells with U=min-1"] += int((tieS & (dev == -1)).sum())
        # rule: U = min - [tie]
        cnt["rule min-[tie] ok"] += int((dev == -tieS.astype(int)).sum())
        tie = S & (Fi == Fj)
        db = (Pj.beta[0] - Pi.beta[0], Pj.beta[1] - Pi.beta[1])
        ma = in_MA(db, Pi.A)
        cnt["pairs"] += 1; cnt["strip_cells"] += int(S.sum()); cnt["strip_ok"] += int(ok.sum())
        cnt["pairs_all_ok"] += bool(ok.all()); cnt["dbeta_in_MA"] += ma is not None
        integer_A = all(x.denominator == 1 for x in Pi.A)
        out.append(dict(i=int(i), j=int(j), A=[str(x) for x in Pi.A], dbeta=[str(x) for x in db], t=ma[0] if ma else None,
                        boundary=n, strip=int(S.sum()), strip_min_ok=int(ok.sum()), ties=int(tie.sum()),
                        normal=[float(db[0]), float(db[1])]))
    print(W, dict(cnt), "fraction of strip cells with U = min(F_i, F_j): %.6f" % (cnt["strip_ok"] / max(1, cnt["strip_cells"])))
    bad = [o for o in out if o["strip_min_ok"] < o["strip"]]
    for o in sorted(bad, key=lambda o: o["strip_min_ok"] - o["strip"])[:10]: print("  fail", o)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"defects_{W}.json"), "w"))

if __name__ == "__main__":
    main()
