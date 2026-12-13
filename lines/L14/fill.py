"""LPS recursive Apollonian fill of an acute gap (L9 PROOF.md sec. 4.4, L10 NOTES sec. 8, LPS Def 5.7 / Thm 7.1-7.2).

Pieces are tuples p = (a, b, cc, gx, ge, r0): p(xi, eta) = a xi^2/2 + b eta^2/2 + cc xi eta + gx xi + ge eta + r0
(l10core convention, continuum units, xi from the left wall, eta down from the top wall).

Circle of a Hessian (a, b, cc): centre (a - b, 2 cc), radius a + b - 2 (L10 sec. 8.1; Ford P_{p/k}: centre (1/k^2, 2p/k),
radius 1/k^2).  Given an acute gap = three pairwise C^1-matched outer pieces with pairwise tangent Hessian circles:
* child Hessian: the inner Soddy circle (Descartes, larger curvature root; validated by tangency);
* child affine part: the unique (validated) solution of gap(child, outer_i) = 0, i = 1, 2, 3, whose three contacts
  lie in the gap's hexagon;
* hexagon Z = conv{contacts, apexes}, apex of piece i = intersection of its two tangent lines; tangent of piece i at its
  contact with j has angle arg(C_j - C_i)/2 (LPS Thm 5.5, as used in L10 Theorem 5).
The fill then recurses into the three sub-gaps (outer_i, outer_j, child).
"""
import numpy as np
from scipy.optimize import fsolve

def H(p): return np.array([[p[0], p[2]], [p[2], p[1]]])

def ev(p, x, y):
    a, b, cc, gx, ge, r0 = p
    return a * x * x / 2 + b * y * y / 2 + cc * x * y + gx * x + ge * y + r0

def contact(p, q):
    """critical point and critical value of p - q."""
    D = H(p) - H(q); g = np.array([p[3] - q[3], p[4] - q[4]])
    z = np.linalg.solve(D, -g)
    return z, 0.5 * z @ D @ z + g @ z + (p[5] - q[5])

def circle(p):
    return complex(p[0] - p[1], 2 * p[2]), p[0] + p[1] - 2

def soddy_inner(p1, p2, p3):
    """Hessian (a, b, cc) of the inner Soddy circle of three pairwise tangent circles (radii > 0, or one radius 0 = point
    is not allowed here).  Returns (a, b, cc)."""
    cs = [circle(p) for p in (p1, p2, p3)]
    k = [1 / r for _, r in cs]; z = [c for c, _ in cs]
    k4 = k[0] + k[1] + k[2] + 2 * np.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])
    s = k[0] * z[0] + k[1] * z[1] + k[2] * z[2]
    root = 2 * np.sqrt(complex(k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]))
    best = None
    for sg in (1, -1):
        z4 = (s + sg * root) / k4; r4 = 1 / k4
        err = max(abs(abs(z4 - zi) - (r4 + 1 / ki)) / (r4 + 1 / ki) for zi, ki in zip(z, k))
        if best is None or err < best[0]: best = (err, z4, r4)
    err, z4, r4 = best
    if err > 1e-7: raise ValueError("Soddy circle not tangent: rel err %.2e" % err)
    t = 2 + r4
    return ((t + z4.real) / 2, (t - z4.real) / 2, z4.imag / 2)

def tangent_dir(pi, pj):
    """unit direction of piece pi's patch boundary at its contact with pj (LPS tangent rule)."""
    ang = np.angle(circle(pj)[0] - circle(pi)[0]) / 2
    return np.array([np.cos(ang), np.sin(ang)])

def _isect(x1, d1, x2, d2):
    A = np.array([d1, -d2]).T
    t = np.linalg.solve(A, x2 - x1)
    return x1 + t[0] * d1

def hexagon(ps, xs):
    """ps = (p0, p1, p2); xs = {(i, j): contact of p_i, p_j} for the three pairs. Returns hexagon vertices in order
    x01, apex1, x12, apex2, x20, apex0 (apex_i = piece i's two tangent lines intersected)."""
    def X(i, j): return xs[(min(i, j), max(i, j))]
    apex = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        apex.append(_isect(X(i, j), tangent_dir(ps[i], ps[j]), X(i, k), tangent_dir(ps[i], ps[k])))
    return np.array([X(0, 1), apex[1], X(1, 2), apex[2], X(2, 0), apex[0]])

def in_convex(poly, pts, tol=0.0):
    """points (n, 2) inside a convex polygon (either orientation), with tolerance tol (distance units)."""
    n = len(poly); ok = np.ones(len(pts), bool); sgn = None
    c = poly.mean(0)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        e = b - a; nrm = np.array([e[1], -e[0]]) / (np.hypot(*e) + 1e-300)
        if (c - a) @ nrm < 0: nrm = -nrm
        ok &= (pts - a) @ nrm >= -tol
    return ok

def _solve_child_local(Hc, ps, Z):
    """affine part of the quadratic G with Hessian Hc that is C^1-matched (gap 0) to the three pieces ps, with all three
    contacts in the hexagon Z.  Unknown: the contact z0 with ps[0]; gradient matching gives g = g_i + (H_i - Hc) z_i, so
    z1, z2 are affine in z0, and the two value equations G(z_i) = ps_i(z_i), i = 1, 2 (r eliminated via i = 0) are two
    conics in z0 (generically 4 real roots; exactly one has its contacts in Z).  2-D fsolve from a grid of starts.
    Returns (piece, contacts) or raises."""
    a, b, cc = Hc
    Hm = np.array([[a, cc], [cc, b]])
    Hs = [H(q) for q in ps]; gs = [np.array([q[3], q[4]]) for q in ps]
    M = [np.linalg.inv(Hs[i] - Hm) for i in range(3)]
    diam = np.ptp(Z, 0).max(); s2 = 1.0 / diam ** 2
    def unpack(z0):
        g = gs[0] + (Hs[0] - Hm) @ z0
        zs = [z0] + [M[i] @ (g - gs[i]) for i in (1, 2)]
        r = ev(ps[0], *z0) - (0.5 * z0 @ Hm @ z0 + g @ z0)
        return (a, b, cc, g[0], g[1], r), zs
    def Fv(z0):
        p, zs = unpack(np.asarray(z0))
        return [(ev(p, *zs[i]) - ev(ps[i], *zs[i])) * s2 for i in (1, 2)]
    # both equations are quadratic polynomials in z0: fit their 6 coefficients exactly (in rotated, scaled coordinates
    # w = R^T (z0 - c)/diam), eliminate y by the resultant (quartic in x), then polish each real root by Newton.
    c0 = Z.mean(0); th = 0.6180339887; R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    def toz(w): return c0 + diam * (R @ w)
    stencil = np.array([(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)], float)
    Vm = np.array([[1, x, y, x * x, x * y, y * y] for x, y in stencil])
    vals = np.array([Fv(toz(w)) for w in stencil])
    co = np.linalg.lstsq(Vm, vals, rcond=None)[0]          # (6, 2): coefficients of 1, x, y, x2, xy, y2
    P = np.polynomial.polynomial
    def parts(k):   # conic as A y^2 + B(x) y + C(x)
        c = co[:, k]
        return c[5], np.array([c[2], c[4]]), np.array([c[0], c[1], c[3]])
    A1, B1, C1 = parts(0); A2, B2, C2 = parts(1)
    t1 = P.polysub(A1 * C2, A2 * C1); t2 = P.polysub(A1 * B2, A2 * B1); t3 = P.polysub(P.polymul(B1, C2), P.polymul(B2, C1))
    res = P.polysub(P.polymul(t1, t1), P.polymul(t2, t3))
    xs = P.polyroots(res) if np.any(np.abs(res) > 0) else np.array([])
    roots = []
    for x in xs:
        if abs(x.imag) > 1e-6 * (1 + abs(x.real)): continue
        x = x.real; den = P.polyval(x, t2)
        if abs(den) < 1e-14: continue
        y = -P.polyval(x, t1) / den
        z = toz(np.array([x, y]))
        for _ in range(6):   # Newton polish (finite-difference Jacobian at scale 1e-7 diam)
            f = np.array(Fv(z)); hh = 1e-7 * diam
            J = np.array([(np.array(Fv(z + e)) - np.array(Fv(z - e))) / (2 * hh) for e in (np.array([hh, 0]), np.array([0, hh]))]).T
            try: z = z - np.linalg.solve(J, f)
            except np.linalg.LinAlgError: break
        if np.max(np.abs(Fv(z))) > 1e-11: continue
        roots.append(z)
        p, zs = unpack(z)
        if in_convex(Z, np.array(zs), tol=1e-9 * diam).all():
            resid = [contact(p, q)[1] for q in ps]
            if max(abs(t) for t in resid) > 1e-10 * diam ** 2 + 1e-15:
                raise ValueError("child solve: residual %.2e" % max(abs(t) for t in resid))
            return p, zs
    raise ValueError("child solve: no admissible root among %d" % len(roots))

def shift(p, x0, ell=(0.0, 0.0, 0.0)):
    """q(y) = p(x0 + y) - (ell0 + ell1 y1 + ell2 y2)."""
    a, b, cc, gx, ge, r0 = p
    g = H(p) @ x0 + np.array([gx, ge])
    return (a, b, cc, g[0] - ell[1], g[1] - ell[2], ev(p, *x0) - ell[0])

def solve_child(Hc, ps, Z):
    """local frame: origin at the hexagon centroid, common affine part (ps[0]'s tangent plane there) removed, so all
    values are O(diam^2) and the root test is not swamped by cancellation."""
    x0 = Z.mean(0)
    p0 = ps[0]
    ell = (ev(p0, *x0),) + tuple(H(p0) @ x0 + np.array([p0[3], p0[4]]))
    loc = [shift(q, x0, ell) for q in ps]
    pl, zs = _solve_child_local(Hc, loc, Z - x0)
    # back: G(x) = Gl(x - x0) + ell0 + ell.(x - x0)
    a, b, cc, gx, ge, r = pl
    gl = np.array([gx + ell[1], ge + ell[2]]); r = r + ell[0]
    # G(x) = 1/2 (x-x0)^T H (x-x0) + gl.(x-x0) + r
    Hm = np.array([[a, cc], [cc, b]])
    g = gl - Hm @ x0
    rr = r - gl @ x0 + 0.5 * x0 @ Hm @ x0
    return (a, b, cc, g[0], g[1], rr), [z + x0 for z in zs]

class Gap:
    """acute gap: pieces ps (3), contacts xs (dict over pairs), hexagon Z."""
    __slots__ = ("ps", "xs", "Z", "child", "sub", "depth")
    def __init__(self, ps, xs, depth=0):
        self.ps = ps; self.xs = xs; self.Z = hexagon(ps, xs); self.child = None; self.sub = []; self.depth = depth
    def diam(self): return float(np.ptp(self.Z, 0).max())
    def refine(self):
        Hc = soddy_inner(*self.ps)
        p, zs = solve_child(Hc, self.ps, self.Z)
        self.child = p
        for (i, j) in ((0, 1), (1, 2), (2, 0)):
            ps = (self.ps[i], self.ps[j], p)
            xs = {(0, 1): self.xs[(min(i, j), max(i, j))], (1, 2): zs[j], (0, 2): zs[i]}
            self.sub.append(Gap(ps, xs, self.depth + 1))
        return self.sub

def gap_from_pieces(p0, p1, p2, depth=0):
    xs = {(0, 1): contact(p0, p1)[0], (1, 2): contact(p1, p2)[0], (0, 2): contact(p0, p2)[0]}
    return Gap((p0, p1, p2), xs, depth)

def build_fill(g, min_diam, max_depth=60, stats=None):
    """refine recursively while the hexagon diameter >= min_diam. Returns list of all gaps (tree flattened, parents
    before children)."""
    out = [g]; stack = [g]
    while stack:
        x = stack.pop()
        if x.diam() < min_diam or x.depth >= max_depth: continue
        try:
            subs = x.refine()
        except (ValueError, np.linalg.LinAlgError) as e:
            if stats is not None: stats.setdefault("fail", []).append((x.depth, x.diam(), str(e)))
            continue
        out.extend(subs); stack.extend(subs)
    return out
