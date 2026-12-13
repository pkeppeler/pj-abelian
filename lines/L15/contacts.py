"""Discrete tangency between adjacent patches with different Hessians.

Q_i = A_i x.x/2 + beta_i.x + gamma_i (gamma with mean-zero periodic part). For an adjacent pair (i, j) with
A_i - A_j nonsingular: contact z = critical point of Q_i - Q_j, gap = (Q_i - Q_j)(z), both exact rationals
(X = col + 1, Y = row + 1). Reports the distribution of gap and of the fractional parts of z; also the distance from
z to the two patches (is the contact actually where they meet?).
"""
import os, sys, json, collections
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load


def gap(Pi, Pj):
    a = Pi.A[0] - Pj.A[0]; b = Pi.A[1] - Pj.A[1]; c = Pi.A[2] - Pj.A[2]
    gx = Pi.beta[0] - Pj.beta[0]; gy = Pi.beta[1] - Pj.beta[1]; r = Pi.gamma - Pj.gamma
    det = a * b - c * c
    if det == 0: return None
    zx = -(b * gx - c * gy) / det; zy = -(-c * gx + a * gy) / det
    val = a * zx * zx / 2 + c * zx * zy + b * zy * zy / 2 + gx * zx + gy * zy + r
    return (zx, zy), val, det


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    cnt = collections.Counter(); gaps = collections.Counter(); fr = collections.Counter(); out = []
    for W in Ws:
        Z = load(W); owner = Z["owner"]; ps = Z["patches"]
        pairs = collections.Counter()
        for a_, b_ in ((owner[:, :-1], owner[:, 1:]), (owner[:-1, :], owner[1:, :])):
            m = (a_ >= 0) & (b_ >= 0) & (a_ != b_)
            for i, j in zip(a_[m], b_[m]): pairs[(int(min(i, j)), int(max(i, j)))] += 1
        for (i, j), n in pairs.items():
            Pi, Pj = ps[i], ps[j]
            if Pi.A == Pj.A: continue
            g = gap(Pi, Pj)
            if g is None: cnt["singular dA"] += 1; continue
            (zx, zy), val, det = g
            # distance from contact (0-based cell coords) to each patch
            cx, cy = float(zx) - 1, float(zy) - 1
            di = np.min(np.hypot(Pi.xs - cx, Pi.ys - cy)); dj = np.min(np.hypot(Pj.xs - cx, Pj.ys - cy))
            near = max(di, dj) < 3
            cnt["pairs"] += 1; cnt["contact near both (<3 cells)"] += near
            if near:
                gaps[str(val)] += 1
                fr[(str(zx - (zx.numerator // zx.denominator)), str(zy - (zy.numerator // zy.denominator)))] += 1
                cnt["gap == 0"] += val == 0
                cnt["indefinite dA"] += det < 0
            out.append(dict(W=W, i=i, j=j, Ai=[str(x) for x in Pi.A], Aj=[str(x) for x in Pj.A], z=[str(zx), str(zy)],
                            gap=str(val), boundary=n, dist=[float(di), float(dj)], det=str(det)))
    print(dict(cnt))
    print("most common gaps among near contacts:", gaps.most_common(12))
    print("most common contact fractional parts:", fr.most_common(8))
    # gap law: is the gap a function of the (ordered) Hessian pair?
    gl = collections.defaultdict(collections.Counter)
    for o in out:
        if max(o["dist"]) < 3: gl[(tuple(o["Ai"]), tuple(o["Aj"]))][Fr(o["gap"])] += 1
    rep = {k: v for k, v in gl.items() if sum(v.values()) > 1}
    print("gap law: Hessian pairs seen > 1 time: %d; single gap value: %d; single gap mod 1: %d; contacts equal to the modal gap"
          " of their pair: %d/%d" % (len(rep), sum(1 for v in rep.values() if len(v) == 1),
                                      sum(1 for v in rep.values() if len({g % 1 for g in v}) == 1),
                                      sum(v.most_common(1)[0][1] for v in rep.values()), sum(sum(v.values()) for v in rep.values())))
    import gzip, csv
    with gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "contacts.csv.gz"), "wt", newline="") as f:
        w = csv.writer(f); w.writerow(["W", "i", "j", "A_i", "A_j", "z_x", "z_y", "gap", "boundary", "dist_i", "dist_j"])
        for o in out:
            w.writerow([o["W"], o["i"], o["j"], " ".join(o["Ai"]), " ".join(o["Aj"]), o["z"][0], o["z"][1], o["gap"], o["boundary"],
                        "%.2f" % o["dist"][0], "%.2f" % o["dist"][1]])


if __name__ == "__main__":
    main()
