"""Discrete wall law test: for patches whose Hessian is a wall type (top wall: U_YY = 2, i.e. (1/k^2, 2, c); left wall:
U_XX = 2, i.e. (2, 1/k^2, c); band (2, 0, 0); P_0 = (2, 1, n), Y_n = (1, 2, n)), evaluate the patch function F on the
sink line (Y = 0 for the top wall, X = 0 for the left wall) over a window around the patch's projection, and report
min F there (exact). Continuum analogue: the wall pieces touch the wall (min = 0, L10 Theorem 3)."""
import os, sys, collections
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load

def Fval(P, X, Y):
    a, b, c = P.A; bx, by = P.beta
    lat = P.lat
    r, col = Y - 1, X - 1
    i = r % lat[0]; k = (r - i) // lat[0]; j = (col - k * lat[1]) % lat[2]
    return a * X * X / 2 + c * X * Y + b * Y * Y / 2 + bx * X + by * Y + P.gamma + P.p[(i, j)]

def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    cnt = collections.Counter(); vals = collections.Counter()
    for W in Ws:
        Z = load(W)
        for P in Z["patches"]:
            if len(P.ys) < 1000: continue
            a, b, c = P.A
            for side in ("top", "left"):
                if side == "top" and b != 2: continue
                if side == "left" and a != 2: continue
                if side == "top":
                    lo, hi = int(P.xs.min()) - 50, int(P.xs.max()) + 50
                    v = min(Fval(P, X, 0) for X in range(max(1, lo), hi))
                    dist = int(P.ys.min())
                else:
                    lo, hi = int(P.ys.min()) - 50, int(P.ys.max()) + 50
                    v = min(Fval(P, 0, Y) for Y in range(max(1, lo), hi))
                    dist = int(P.xs.min())
                key = f"{side}, patch touches the wall row/col" if dist == 0 else f"{side}, patch away from wall"
                cnt[key] += 1; vals[(key, str(v))] += 1
    print(dict(cnt))
    for k, n in sorted(vals.items(), key=lambda kv: -kv[1])[:20]: print(" ", k, n)

if __name__ == "__main__":
    main()
