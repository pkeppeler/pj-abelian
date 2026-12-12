"""Exact fits of the integer corner pieces P_n = (2,1,-n), Y_n = (1,2,-n) and their seam contact S(-n).
Coordinates: X = column + 1, Y = row + 1 (sink at 0), xi = X/L, eta = Y/L, L = W+1.
Piece: U = a/2 X^2 + c X Y + b/2 Y^2 + p X + q Y + r0, exact on the patch (checked)."""
import sys, os, json, numpy as np
from scipy.ndimage import label
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from sandpile.core import second_diffs
SCR = "/tmp/claude-0/s/277333576667/scratchpad"

def pieces(W, nmax=12):
    U = np.load(f"{SCR}/Uq_{W}.npy"); L = W + 1
    # second differences must be taken away from the cut edges of the quadrant: crop
    dxx, dyy, dxy = second_diffs(U)
    dxx, dyy, dxy = dxx[:-2, :-2], dyy[:-2, :-2], dxy[:-2, :-2]
    out = {}
    for n in range(nmax + 1):
        for side, (a, b) in (("P", (2, 1)), ("Y", (1, 2))):
            m = (dxx == a) & (dyy == b) & (dxy == -n)
            lab, k = label(m)
            if k == 0: continue
            sz = np.bincount(lab.ravel()); sz[0] = 0
            i = int(np.argmax(sz))
            ys, xs = np.nonzero(lab == i)
            # use cells whose full 3x3 stencil neighbourhood is in the patch (so U there is the quadratic)
            X = xs + 1.0; Yc = ys + 1.0
            rest = U[ys, xs] - (a / 2 * X**2 - n * X * Yc + b / 2 * Yc**2)
            A = np.c_[X, Yc, np.ones_like(X)]
            sol, *_ = np.linalg.lstsq(A, rest, rcond=None)
            res = rest - A @ sol
            # exactness on the bulk: count cells with |res| < 1e-6
            exact = np.abs(res) < 1e-6
            if exact.mean() < 0.999:
                sol, *_ = np.linalg.lstsq(A[exact], rest[exact], rcond=None)
            out[(side, n)] = dict(a=a, b=b, c=-n, p=sol[0], q=sol[1], r0=sol[2], cells=int(sz[i]),
                                  exact_frac=float((np.abs(rest - A @ sol) < 1e-6).mean()),
                                  bbox=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())])
    return out, L

def contact(P, Yp, L):
    """critical point of P - Y (Hessian diag(1,-1)) in continuum units, gap there, gradient, value"""
    dp, dq, dr = P["p"] - Yp["p"], P["q"] - Yp["q"], P["r0"] - Yp["r0"]
    Xs, Ys = -dp / 1.0, dq / 1.0        # d/dX: X + dp = 0 ; d/dY: -Y + dq = 0
    gap = 0.5 * Xs**2 - 0.5 * Ys**2 + dp * Xs + dq * Ys + dr
    n = -P["c"]
    gx = 2 * Xs - n * Ys + P["p"]; gy = -n * Xs + Ys + P["q"]
    val = Xs**2 - n * Xs * Ys + 0.5 * Ys**2 + P["p"] * Xs + P["q"] * Ys + P["r0"]
    return dict(S=[Xs / L, Ys / L], gap=gap / L**2, v=[gx / L, gy / L], u=val / L**2)

if __name__ == "__main__":
    res = {}
    for W in (4800, 7200):
        pc, L = pieces(W)
        rows = []
        for n in range(13):
            if ("P", n) not in pc or ("Y", n) not in pc: break
            P, Yp = pc[("P", n)], pc[("Y", n)]
            ct = contact(P, Yp, L)
            row = dict(n=n, **ct, P=dict(g=[P["p"] / L, P["q"] / L], r=P["r0"] / L**2, cells=P["cells"], exact=P["exact_frac"], bbox=P["bbox"]),
                       Y=dict(g=[Yp["p"] / L, Yp["q"] / L], r=Yp["r0"] / L**2, cells=Yp["cells"], exact=Yp["exact_frac"], bbox=Yp["bbox"]),
                       pq_raw=dict(P=[P["p"], P["q"], P["r0"]], Y=[Yp["p"], Yp["q"], Yp["r0"]]))
            rows.append(row)
            print(f"W={W} n={n}: S=({ct['S'][0]:.6f},{ct['S'][1]:.6f}) gap {ct['gap']:+.1e} cells P {P['cells']} Y {Yp['cells']} exact {P['exact_frac']:.4f}/{Yp['exact_frac']:.4f} raw P {P['p']:.3f},{P['q']:.3f},{P['r0']:.2f} Y {Yp['p']:.3f},{Yp['q']:.3f},{Yp['r0']:.2f}")
        res[W] = rows
    json.dump(res, open("levels.json", "w"), indent=1)
