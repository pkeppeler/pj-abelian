"""Fit the quadratic pieces around the central pillar of a verified identity.

Coordinates: xi = (x+1)/(W+1), eta = (y+1)/(W+1) (cell x in 0..W-1, walls at xi=0,1), u = U/(W+1)^2.
A piece with Hessian (a,b,c) in cell units is u = a xi^2/2 + b eta^2/2 + c xi eta + l1 xi + l2 eta + k.
Discrete quadratics with integer second differences: U(x) = a x(x-1)/2... the fit below uses the exact discrete
form U = a*x*(x+1)/2? -> we fit U = a x^2/2 + b y^2/2 + c x y + p x + q y + r (exact on a pure piece up to
integer rounding: residual reported).
"""
import os, sys
import numpy as np
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from sandpile.core import load, exact_U, second_diffs

IDS = os.environ.get("IDS", "/tmp/claude-0/s/280529222200/scratchpad/ids")


def get(W, H, path=None):
    a = load(path or f"{IDS}/w{W}_h{H}.raw", W, H)
    U = exact_U(a)
    return a, U, second_diffs(U)


def component(D, hess, seed, erode=2):
    dxx, dyy, dxy = D
    m = (dxx == hess[0]) & (dyy == hess[1]) & (dxy == hess[2])
    if erode:
        m = ndimage.binary_erosion(m, iterations=erode)
    lab, _ = ndimage.label(m)
    l = lab[seed]
    if l == 0:
        return None
    return lab == l


def fit(U, mask, hess):
    """Fit U on mask with fixed Hessian. Returns (p, q, r, maxres) for U = a x^2/2 + b y^2/2 + c xy + p x + q y + r
    (x, y = cell indices + 1, i.e. distance from the left / top sink line)."""
    y, x = np.nonzero(mask)
    X, Y = x + 1.0, y + 1.0
    a, b, c = hess
    rhs = U[y, x] - (a * X * X / 2 + b * Y * Y / 2 + c * X * Y)
    A = np.stack([X, Y, np.ones_like(X)], 1)
    sol, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    res = np.abs(A @ sol - rhs).max()
    return sol, res


def to_cont(sol, W, hess):
    """Convert (p,q,r) to the continuum: u(xi,eta) = hess-quadratic + l1 xi + l2 eta + k."""
    s = W + 1.0
    p, q, r = sol
    return np.array([p / s, q / s, r / s ** 2])


def pillar_box(a):
    H, W = a.shape; cy, cx = H // 2 - (H % 2), W // 2 - (W % 2)   # odd sizes: avoid the centre defect cross
    r, c = a[cy], a[:, cx]
    lo = hi = cx
    while r[lo - 1] == 2: lo -= 1
    while r[hi + 1] == 2: hi += 1
    t = b = cy
    while c[t - 1] == 2: t -= 1
    while c[b + 1] == 2: b += 1
    return lo, hi, t, b


def centre_pieces(W, H, path=None):
    """Fit Q0 (pillar), P0 left/right, Y0 top/bottom. Returns dict of continuum coefficients
    (l1, l2, k) for u = hess-quadratic(xi, eta) + l1 xi + l2 eta + k, plus pillar box."""
    a, U, D = get(W, H, path)
    lo, hi, t, b = pillar_box(a)
    cy, cx = H // 2 - (H % 2), W // 2 - (W % 2)
    out = dict(W=W, H=H, box=(lo, hi, t, b))
    for name, h, seed in [("Q0", (1, 1, 0), (cy, cx)), ("P0L", (2, 1, 0), (cy, lo - 4)), ("P0R", (2, 1, 0), (cy, hi + 4)),
                          ("Y0T", (1, 2, 0), (t - 4, cx)), ("Y0B", (1, 2, 0), (b + 4, cx))]:
        m = None
        for dd in range(0, 12):
            for sd in [(seed[0] + dd * (seed[0] > cy) - dd * (seed[0] < t), seed[1] + dd * (seed[1] > cx) - dd * (seed[1] < lo))]:
                m = component(D, h, sd, erode=1)
                if m is None: m = component(D, h, sd, erode=0)
                if m is not None: break
            if m is not None: break
        if m is None:
            if name in ("P0R", "Y0B"): continue   # odd sizes: the centre defect cross hides them
            raise ValueError(f"{name} not found")
        sol, res = fit(U, m, h)
        out[name] = dict(coef=to_cont(sol, W, h), res=res, n=int(m.sum()))
    return out
