"""Exact detection and fitting of Apollonian pieces in an integer potential U (top-left crop).
Piece with Hessian (a,b,c) rational with denominators dividing q: U = a/2 X^2 + c X Y + b/2 Y^2 + gx X + gy Y + r0 + per(X mod m, Y mod m)
on its cells (X = col+1, Y = row+1). Detection: m x m box sums of the integer second differences equal m^2 (a,b,c) exactly.
Fit: least squares with periodic class indicators; a piece is accepted only if the fit is exact (max residual < 1e-6)."""
import numpy as np
from fractions import Fraction as Fr
from scipy.ndimage import label, binary_dilation
class Field:
    def __init__(self, U, L):
        self.U = U; self.L = L
        P = np.pad(U, 1)
        self.D = [(P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2]),
                  (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1]),
                  (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1])]
        self.D = [d.astype(np.int32) for d in self.D]
        self.C = [None]*3; self._m = None
    def boxsums(self, m):
        if self._m != m:
            out = []
            for d in self.D:
                c = np.zeros((d.shape[0]+1, d.shape[1]+1), np.int64); c[1:, 1:] = d.cumsum(0).cumsum(1)
                out.append(c[m:, m:] - c[:-m, m:] - c[m:, :-m] + c[:-m, :-m])
            self.C = out; self._m = m
        return self.C
    def candidates(self, Hs, m):
        """mask of box anchors whose m x m second-difference sums equal m^2 * Hessian exactly."""
        a, b, c = Hs; S = self.boxsums(m)
        t = [a*m*m, b*m*m, c*m*m]
        if any(Fr(x).denominator != 1 for x in t): raise ValueError("box size incompatible with Hessian")
        return (S[0] == int(t[0])) & (S[1] == int(t[1])) & (S[2] == int(t[2]))
def classes(ys, xs, q, pinv):
    """residue classes of Z^2 / Lambda, Lambda = {(q k, v): k = -p v mod q} = {v : A v integer} for A = Hessian of a Ford piece p/q.
    The class of (x, y) is (x mod q, (y + (x // q) * pinv) mod q). For pinv = None: plain square classes mod q."""
    if pinv is None: return (ys % q)*q + (xs % q)
    if isinstance(pinv, tuple): return (ys % q)*q + ((xs + (ys // q)*pinv[0]) % q)   # transposed lattice (Y side)
    return (xs % q)*q + ((ys + (xs // q)*pinv) % q)
def fit_cells(U, ys, xs, Hs, m, pinv=None):
    """exact LS: rest = gx X + gy Y + per[class]; eliminate class means, 2x2 normal equations."""
    a, b, c = map(float, Hs); X = xs + 1.0; Y = ys + 1.0
    rest = U[ys, xs] - (a/2*X**2 + c*X*Y + b/2*Y**2)
    cls = classes(ys, xs, m, pinv); k = m*m
    cnt = np.bincount(cls, minlength=k); present = cnt > 0; cn = np.maximum(cnt, 1)
    def dm(v): return v - (np.bincount(cls, v, k)/cn)[cls]
    Xd, Yd, Rd = dm(X), dm(Y), dm(rest)
    M = np.array([[Xd@Xd, Xd@Yd], [Xd@Yd, Yd@Yd]]); gx, gy = np.linalg.solve(M, [Xd@Rd, Yd@Rd])
    per = np.bincount(cls, rest - gx*X - gy*Y, k)/cn
    res = rest - gx*X - gy*Y - per[cls]
    return gx, gy, per, present, res
def piece(F, Hs, m, pinv=None, seed=None, minanchors=1, grow=True, maxcells=4_000_000, keep=False):
    """Find the largest exact piece with Hessian Hs (box/period m). Returns dict or None."""
    U, L = F.U, F.L
    anc = F.candidates(Hs, m)
    lab, n = label(anc)
    if n == 0: return None
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = np.argsort(-sizes)
    comps = int((sizes >= minanchors).sum())
    i = order[0] if seed is None else order[seed]
    if sizes[i] < minanchors: return None
    core = np.zeros(U.shape, bool); ay, ax = np.nonzero(lab == i)
    for dy in range(m):
        for dx in range(m): core[ay+dy, ax+dx] = True
    ys, xs = np.nonzero(core)
    gx, gy, per, present, res = fit_cells(U, ys, xs, Hs, m, pinv)
    if np.abs(res).max() > 1e-5: return dict(ok=False, reason=f"core fit not exact ({np.abs(res).max():.2e})", ncomp=comps)
    a, b, c = map(float, Hs)
    if grow:   # extend to all connected cells where U equals the piece's formula exactly (work in a growing window)
        for it in range(400):
            y0, y1, x0, x1 = max(ys.min()-2, 0), min(ys.max()+3, U.shape[0]), max(xs.min()-2, 0), min(xs.max()+3, U.shape[1])
            sub = core[y0:y1, x0:x1]
            ring = binary_dilation(sub) & ~sub
            ry, rx = np.nonzero(ring); ry = ry + y0; rx = rx + x0
            if len(ry) == 0: break
            X = rx + 1.0; Y = ry + 1.0; cl = classes(ry, rx, m, pinv)
            pred = a/2*X**2 + c*X*Y + b/2*Y**2 + gx*X + gy*Y + per[cl]
            good = present[cl] & (np.abs(U[ry, rx] - pred) < 1e-3)
            if not good.any(): break
            core[ry[good], rx[good]] = True
            ys, xs = np.nonzero(core)
            if it % 4 == 3: gx, gy, per, present, res = fit_cells(U, ys, xs, Hs, m, pinv)
            if len(ys) > maxcells: break
        ys, xs = np.nonzero(core); gx, gy, per, present, res = fit_cells(U, ys, xs, Hs, m, pinv)
    if not present.all(): return dict(ok=False, reason="not all residue classes present", ncomp=comps)
    pm = per.mean()
    return dict(ok=True, A=np.array([[a, c], [c, b]]), g=np.array([gx, gy])/L, r=pm/L**2, cells=int(core.sum()),
                maxres=float(np.abs(res).max()), ncomp=comps, bbox=(int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())),
                peramp=float(per.max()-per.min()), cells_yx=(ys, xs) if keep else None)

def pieces_topk(F, Hs, m, pinv=None, k=6, minanchors=20):
    """fits grown from each of the k largest anchor components; duplicates (same linear part) removed"""
    out = []
    for s in range(k):
        try: p = piece(F, Hs, m, pinv, seed=s, minanchors=minanchors)
        except (IndexError, np.linalg.LinAlgError): break
        if p is None: break
        if not p.get("ok"): continue
        if any(np.allclose(p["g"], o["g"], atol=1e-12) and abs(p["r"]-o["r"]) < 1e-14 for o in out): continue
        out.append(p)
    return out
