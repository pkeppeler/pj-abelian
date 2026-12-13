"""Continuum LPS fill of one acute gap (Farey triple a < m < b, P or Y side), as a list of pieces.

Each piece: exact rational circle of the band packing (bend k, bend*centre w; Hessian (A, B, C) from
centre z = (A - B, 2C), radius A + B - 2), its quadratic (A, B, C, gx, ge, r0) in (xi, eta) units of L
(u = A xi^2/2 + B eta^2/2 + C xi eta + gx xi + ge eta + r0), its three parents and its three contact points.

Recursion (LPS Lemma 6.1 / Thm 5.5, checked exact to 1e-9 in lines/L10/lps_check3.log): in an interstice
(i, j, k) with contacts z_ij, z_ik, z_jk, the child G (Descartes circle) touches parent i at
z_Gi = centroid(z_ij, z_ik, c_i), c_i = meet of the tangents of i at z_ij (angle arg(C_j - C_i)/2) and at
z_ik (angle arg(C_k - C_i)/2). Then G = q_i + (x - z_Gi)^T (H_G - H_i) (x - z_Gi)/2. The gaps of G with q_j
and q_k are checked (must vanish). Child circles by Descartes reflection: G' = 2(i + j + G) - k in (bend, w).
Depth 0 = the three Ford parents; generation g >= 1 = gasket pieces.
"""
import sys, os
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L10"))
from l10core import SeamPath, gap  # noqa: E402

_seam = SeamPath()


def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)


class Circ:
    __slots__ = ("k", "w")
    def __init__(self, k, w): self.k, self.w = Fr(k), (Fr(w[0]), Fr(w[1]))
    def centre(self): return (self.w[0] / self.k, self.w[1] / self.k)
    def radius(self): return 1 / self.k
    def hess(self):
        z, r = self.centre(), self.radius(); t = r + 2
        return ((t + z[0]) / 2, (t - z[0]) / 2, z[1] / 2)
    def key(self): return (self.k, self.w)


def ford(c, side):
    c = Fr(c); k = c.denominator
    # P: centre (1/k^2, 2c), radius 1/k^2 -> bend k^2, w = (1, 2 c k^2); Y: centre (-1/k^2, 2c)
    return Circ(k * k, (1 if side == "P" else -1, 2 * c * k * k))


def tangent(c1, c2):
    (x1, y1), (x2, y2) = c1.centre(), c2.centre()
    return (x1 - x2) ** 2 + (y1 - y2) ** 2 == (c1.radius() + c2.radius()) ** 2


def descartes_inner(c1, c2, c3):
    """inner Descartes circle of three mutually tangent circles (exact; the outer solution is the common line)."""
    ks = [float(c.k) for c in (c1, c2, c3)]
    zs = [complex(*map(float, c.w)) for c in (c1, c2, c3)]
    k4 = sum(ks) + 2 * np.sqrt(ks[0] * ks[1] + ks[1] * ks[2] + ks[2] * ks[0])
    best = None
    for s in (1, -1):
        w4 = sum(zs) + s * 2 * np.sqrt(zs[0] * zs[1] + zs[1] * zs[2] + zs[2] * zs[0])
        C = Circ(Fr(k4).limit_denominator(10 ** 6), (Fr(w4.real).limit_denominator(10 ** 6), Fr(w4.imag).limit_denominator(10 ** 6)))
        if all(tangent(C, c) for c in (c1, c2, c3)):
            best = C
    assert best is not None, "inner circle not exact"
    return best


def hessm(p): return np.array([[p[0], p[2]], [p[2], p[1]]])


def ang(v): return np.arctan2(v[1], v[0])


def meet(p1, th1, p2, th2):
    d1 = np.array([np.cos(th1), np.sin(th1)]); d2 = np.array([np.cos(th2), np.sin(th2)])
    t = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1)
    return p1 + t[0] * d1


def cvec(C): return np.array([float(C.centre()[0]), float(C.centre()[1])])


class Piece:
    __slots__ = ("id", "circ", "q", "gen", "parents", "contacts", "name")


def build(a, b, side="P", min_size=1e-4, max_gen=60, check=True):
    """pieces of the fill of the acute gap (a, med(a,b), b); stop below min_size (max contact-triangle side, L units)."""
    a, b = Fr(a), Fr(b); m = med(a, b)
    F = _seam.P if side == "P" else _seam.Yp
    pieces = []
    def add(circ, q, gen, parents, contacts, name):
        p = Piece(); p.id = len(pieces); p.circ = circ; p.q = tuple(float(x) for x in q); p.gen = gen
        p.parents = parents; p.contacts = contacts; p.name = name; pieces.append(p); return p
    P = [add(ford(c, side), F(c), 0, (), {}, f"{side}{c}") for c in (a, m, b)]
    for p in P:
        H = p.circ.hess(); assert all(abs(float(h) - x) < 1e-12 for h, x in zip(H, p.q[:3])), (H, p.q)
    z = {}
    for i in range(3):
        for j in range(i + 1, 3):
            zz = gap(P[i].q, P[j].q)[0]; z[(P[i].id, P[j].id)] = z[(P[j].id, P[i].id)] = zz
    worst = [0.0]
    # interstice: (i, j, k, opposite-circle or None)
    stack = [(P[0], P[1], P[2], None)]
    while stack:
        i, j, k, opp = stack.pop()
        tri = (z[(i.id, j.id)], z[(j.id, k.id)], z[(i.id, k.id)])
        size = max(np.linalg.norm(tri[0] - tri[1]), np.linalg.norm(tri[1] - tri[2]), np.linalg.norm(tri[0] - tri[2]))
        if size < min_size: continue
        gen = max(i.gen, j.gen, k.gen) + 1
        if gen > max_gen: continue
        if opp is None:
            Gc = descartes_inner(i.circ, j.circ, k.circ)
        else:
            Gc = Circ(2 * (i.circ.k + j.circ.k + k.circ.k) - opp.k,
                      tuple(2 * (i.circ.w[t] + j.circ.w[t] + k.circ.w[t]) - opp.w[t] for t in (0, 1)))
        if check: assert all(tangent(Gc, c.circ) for c in (i, j, k))
        HG = np.array([[float(x) for x in Gc.hess()]])[0]; HGm = np.array([[HG[0], HG[2]], [HG[2], HG[1]]])
        # contact with i
        def contact_with(p, p1, p2):
            Cp, C1, C2 = cvec(p.circ), cvec(p1.circ), cvec(p2.circ)
            ci = meet(z[(p.id, p1.id)], ang(C1 - Cp) / 2, z[(p.id, p2.id)], ang(C2 - Cp) / 2)
            return (z[(p.id, p1.id)] + z[(p.id, p2.id)] + ci) / 3
        zGi = contact_with(i, j, k)
        D = HGm - hessm(i.q)
        lin = -D @ zGi; const = zGi @ D @ zGi / 2
        q = (HG[0], HG[1], HG[2], i.q[3] + lin[0], i.q[4] + lin[1], i.q[5] + const)
        G = add(Gc, q, gen, (i.id, j.id, k.id), {}, f"g{gen}")
        zGj, gj = gap(q, j.q); zGk, gk = gap(q, k.q)
        scale = size ** 2
        worst[0] = max(worst[0], abs(gj) / scale, abs(gk) / scale,
                       np.linalg.norm(zGj - contact_with(j, i, k)) / size, np.linalg.norm(zGk - contact_with(k, i, j)) / size)
        for p, zz in ((i, zGi), (j, zGj), (k, zGk)):
            z[(G.id, p.id)] = z[(p.id, G.id)] = zz
        G.contacts = {i.id: zGi, j.id: zGj, k.id: zGk}
        stack += [(G, i, j, k.circ), (G, j, k, i.circ), (G, i, k, j.circ)]
    return pieces, z, worst[0]


def arc(p1, c, p2, depth=6):
    """LPS/de Rham Apollonian arc from p1 to p2 with end-tangent intersection c (Lemma 6.1)."""
    if depth == 0: return [p1, p2]
    sp = (p1 + p2 + c) / 3; d = p2 - p1
    c1 = meet(sp, ang(d), p1, ang(c - p1)); c2 = meet(sp, ang(d), p2, ang(c - p2))
    return arc(p1, c1, sp, depth - 1)[:-1] + arc(sp, c2, p2, depth - 1)


def patch_outline(G, pieces, z, depth=5):
    """predicted patch of a gasket piece: curvilinear triangle z_Gi -> z_Gj -> z_Gk, each side the arc of G facing
    the child interstice (G, i, j), end tangents at angle arg(C_i - C_G)/2 and arg(C_j - C_G)/2."""
    ids = list(G.parents); CG = cvec(G.circ); pts = []
    for s in range(3):
        i, j = ids[s], ids[(s + 1) % 3]
        zi, zj = z[(G.id, i)], z[(G.id, j)]
        c = meet(zi, ang(cvec(pieces[i].circ) - CG) / 2, zj, ang(cvec(pieces[j].circ) - CG) / 2)
        pts += arc(zi, c, zj, depth)[:-1]
    return np.array(pts)


def region_outline(pieces, z, depth=7):
    """the fill region of the root interstice: bounded by the three parent arcs between their mutual contacts."""
    P = pieces[:3]; pts = []
    for s in range(3):
        i, j, k = P[s], P[(s + 1) % 3], P[(s + 2) % 3]
        # arc of parent j from z_ij to z_jk (end tangents of j at angle arg(C_i - C_j)/2, arg(C_k - C_j)/2)
        zi, zk = z[(i.id, j.id)], z[(j.id, k.id)]
        Cj = cvec(j.circ)
        c = meet(zi, ang(cvec(i.circ) - Cj) / 2, zk, ang(cvec(k.circ) - Cj) / 2)
        pts += arc(zi, c, zk, depth)[:-1]
    return np.array(pts)


def poly_area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


if __name__ == "__main__":
    a, b = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(-1), Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(0)
    side = sys.argv[3] if len(sys.argv) > 3 else "P"
    ms = float(sys.argv[4]) if len(sys.argv) > 4 else 3e-4
    pcs, z, worst = build(a, b, side, ms)
    R = region_outline(pcs, z)
    AR = poly_area(R)
    print(f"{side} ({a},{med(a,b)},{b}): {len(pcs)} pieces, max gen {max(p.gen for p in pcs)}, worst rel check {worst:.2e}")
    print("fill region area", AR, "bbox", R.min(0), R.max(0))
    acc = 0
    for g in range(1, 9):
        ps = [p for p in pcs if p.gen == g]
        ar = sum(poly_area(patch_outline(p, pcs, z)) for p in ps)
        acc += ar
        print(g, len(ps), "patch area frac", ar / AR, "cum", acc / AR, "curv range", min(float(p.circ.k) for p in ps), max(float(p.circ.k) for p in ps))
