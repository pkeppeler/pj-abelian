"""Piece catalogue: canonical integer functions per Hessian, version enumeration, grouping of patches into pieces."""
from fractions import Fraction as Fr
from math import lcm, floor, ceil
import numpy as np
from scipy.ndimage import binary_dilation, label as nd_label


def residue(Y0, X0, a, b, d):
    # rows r = Y-1, cols c = X-1 (as segment.residue)
    r = Y0 - 1; c = X0 - 1
    i = r % a; k = (r - i) // a
    return i, (c - k * b) % d


class Canon:
    """Integer function F0(X, Y) = Q_A + beta.X + gamma + p, X = col + 1, Y = row + 1 (exact; integer-valued)."""
    def __init__(self, P):
        self.A = P.A; self.beta = P.beta; self.gamma = P.gamma; self.p = P.p; self.lat = P.lat
        aa, bb, cc = P.A
        dens = [x.denominator for x in (aa / 2, bb / 2, cc, P.beta[0], P.beta[1], P.gamma)] + [v.denominator for v in P.p.values()]
        Dn = 1
        for q in dens: Dn = lcm(Dn, q)
        self.Dn = Dn
        a, b, d = P.lat
        self.Pt = np.zeros((a, d), np.int64)
        for (ii, jj), v in P.p.items(): self.Pt[ii, jj] = int(v * Dn)
        self.I = [int(x * Dn) for x in (aa / 2, cc, bb / 2, P.beta[0], P.beta[1], P.gamma)]

    def __call__(self, X, Y):
        X = np.asarray(X, np.int64); Y = np.asarray(Y, np.int64)
        a, b, d = self.lat
        r = Y - 1; c = X - 1
        i = r % a; k = (r - i) // a; j = (c - k * b) % d
        I = self.I
        v = I[0] * X * X + I[1] * X * Y + I[2] * Y * Y + I[3] * X + I[4] * Y + I[5] + self.Pt[i, j]
        q, rem = np.divmod(v, self.Dn)
        assert not rem.any(), "canonical function not integer-valued"
        return q

    def versions(self, beta_refs, K):
        """all (t, m): t in the HNF box of Lambda (t = (tx, ty)), m in Z^2, with the linear part
        beta - A t + m within sup-distance K of some reference. Returns list of (tx, ty, mx, my, beta_x, beta_y)."""
        a, b, d = self.lat
        aa, bb, cc = self.A
        out = set()
        for ty in range(a):
            for tx in range(d):
                bx = self.beta[0] - (aa * tx + cc * ty); by = self.beta[1] - (cc * tx + bb * ty)
                for (rx, ry) in beta_refs:
                    for mx in range(ceil(rx - K - bx), floor(rx + K - bx) + 1):
                        for my in range(ceil(ry - K - by), floor(ry + K - by) + 1):
                            out.add((tx, ty, mx, my, bx + mx, by + my))
        # remove duplicates in function (t differing by a lattice vector give the same set of functions)
        return sorted(out)

    def eval_version(self, X, Y, tx, ty, mx, my):
        return self(np.asarray(X) - tx, np.asarray(Y) - ty) + mx * np.asarray(X, np.int64) + my * np.asarray(Y, np.int64)


def group_pieces(patches, shape, dil=2):
    """pieces = connected components of same-Hessian patches after dilation by `dil` (sub-patches of one piece)."""
    byA = {}
    for P in patches: byA.setdefault(tuple(P.A), []).append(P)
    pieces = []
    for A, Ps in byA.items():
        m = np.zeros(shape, np.int32)
        for i, P in enumerate(Ps): m[P.ys, P.xs] = i + 1
        lab, n = nd_label(binary_dilation(m > 0, iterations=dil))
        comp = {}
        for P in Ps:
            comp.setdefault(lab[P.ys[0], P.xs[0]], []).append(P)
        for c, L in comp.items():
            pieces.append(dict(A=A, patches=sorted(L, key=lambda P: -len(P.ys))))
    pieces.sort(key=lambda pc: -sum(len(P.ys) for P in pc["patches"]))
    return pieces
