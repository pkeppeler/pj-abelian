"""Defect-line jumps: for adjacent same-Hessian patches, dbeta = beta_j - beta_i in M_A. Is it a shortest nonzero vector
of M_A (Euclidean)? Also its length relative to the shortest. Direction of the crease = perpendicular to dbeta."""
import os, sys, collections
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from integer_data import MA_basis

def shortest(B):
    (u1, u2), (w1, w2) = [(float(a), float(b)) for a, b in B]
    best = None
    for k1 in range(-6, 7):
        for k2 in range(-6, 7):
            if k1 == 0 and k2 == 0: continue
            v = (k1 * u1 + k2 * w1, k1 * u2 + k2 * w2); n = v[0] ** 2 + v[1] ** 2
            if best is None or n < best: best = n
    return best

def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    cnt = collections.Counter(); ratio = collections.Counter()
    for W in Ws:
        Z = load(W); owner = Z["owner"]; ps = Z["patches"]
        pairs = set()
        for a_, b_ in ((owner[:, :-1], owner[:, 1:]), (owner[:-1, :], owner[1:, :])):
            m = (a_ >= 0) & (b_ >= 0) & (a_ != b_)
            pairs |= {(int(min(i, j)), int(max(i, j))) for i, j in zip(a_[m], b_[m])}
        for i, j in pairs:
            if ps[i].A != ps[j].A: continue
            A = ps[i].A
            db = (float(ps[j].beta[0] - ps[i].beta[0]), float(ps[j].beta[1] - ps[i].beta[1]))
            n = db[0] ** 2 + db[1] ** 2; s = shortest(MA_basis(A))
            r = round(n / s, 6)
            cnt["pairs"] += 1; cnt["shortest"] += abs(r - 1) < 1e-9
            ratio[r] += 1
    print(dict(cnt)); print("|dbeta|^2 / |shortest|^2 :", sorted(ratio.items(), key=lambda kv: -kv[1])[:10])

if __name__ == "__main__":
    main()
