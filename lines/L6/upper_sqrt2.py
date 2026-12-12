"""Upper bound by an explicit admissible integer V (Le Borgne-Rossin type, re-derived):
V = B + T(y) + T(H+1-y),  T(y) = (yb - y)(yb - y + 1)/2 for y <= yb, 0 otherwise,
yb minimal with yb(yb+1)/2 >= max_x x(W+1-x).  Checked exactly: Lap V <= 3 with sink 0.
Then U_id <= V, so the odometer vanishes on rows yb+1 .. H-yb, i.e. cap <= yb (+1 in cap_rows counting)."""
import numpy as np, json, sys


def build(W, H):
    gmax = max(x * (W + 1 - x) for x in range(1, W + 1))
    yb = 0
    while yb * (yb + 1) // 2 < gmax:
        yb += 1
    y = np.arange(1, H + 1)
    T = lambda yy: np.where(yy <= yb, (yb - yy) * (yb - yy + 1) // 2, 0)
    x = np.arange(1, W + 1)
    V = (x * (x - W - 1))[None, :] + T(y)[:, None] + T(H + 1 - y)[:, None]
    return V.astype(np.int64), yb


def lap0(V):
    P = np.pad(V, 1)
    return P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * V


if __name__ == "__main__":
    out = []
    for W in [150, 300, 600, 1200, 2400, 4800]:
        H = 2 * W
        V, yb = build(W, H)
        ok = bool((lap0(V) <= 3).all())
        out.append(dict(W=W, yb=yb, ok=ok, yb_over_W1=yb / (W + 1)))
        print(out[-1])
    json.dump(out, open("upper_sqrt2.json", "w"), indent=1)
