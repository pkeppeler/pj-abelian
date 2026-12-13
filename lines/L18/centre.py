"""Centre-column defect lines (reopened task 4, L16 sec. 3.2).
On the centre column xc (quarter column Wq-1; for even W its mirror is identical) n_j = dyy U(xc, j). L16: a top block
of 2s (Y0) with at most one row n = 1 (Y defect), then 1s (P0) with at most one row n = 0 (P defect).
For each defect row: exact formulas of the sub-pieces just above and below it on the centre column (Hessians Y0 =
(1,2,0) or P0 = (2,1,0), lattice Z^2, so U = Q + beta.x + gamma exactly). Their difference is affine, so the defect
line is the straight line F_a = F_b. We follow it in both directions while U = min(F_a, F_b) holds within 1 cell of
the line, and report its equation and endpoints in (xi, eta), plus the nearest continuum feature: seam points S(c) and
contacts between Ford pieces P_c, Y_c (Farey depth <= 6 on [-2, 0]).
Usage: python3 centre.py W [W ...]"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "lines", "L1"))
sys.path.insert(0, os.path.join(REPO, "lines", "L10"))
from sandpile.core import load  # noqa
from qpipe import quarter_poisson, lap_quarter, qdims  # noqa
from getU import find  # noqa
from l10core import SeamPath, gap  # noqa


def features():
    s = SeamPath(); feats = []
    cs = set()
    def rec(a, b, d):
        if d == 0: return
        m = Fr(a.numerator + b.numerator, a.denominator + b.denominator); cs.add(m); rec(a, m, d - 1); rec(m, b, d - 1)
    for n in (0, 1):
        cs.add(Fr(-n)); cs.add(Fr(-n - 1)); rec(Fr(-n - 1), Fr(-n), 6)
    cs = sorted(cs)
    for c in cs: feats.append((f"S({c})", s.S(c)))
    for c1, c2 in zip(cs, cs[1:]):
        for name, F in (("P", s.P), ("Y", s.Yp)):
            feats.append((f"{name}{c1}|{name}{c2}", gap(F(c1), F(c2))[0]))
    feats.append(("P0|band corner (0.5, h)", np.array([0.5, 0.6813970699])))
    return feats


def formula_at(U, H, r, c):
    """exact (beta, gamma) of an integer-Hessian patch at cell (r, c): U(X,Y) = (A X^2 + B Y^2)/2 + bx X + by Y + g."""
    A, B = H
    def R(rr, cc): X, Y = cc + 1, rr + 1; return U[rr, cc] - (A * X * X + B * Y * Y) / 2
    bx = R(r, c + 1) - R(r, c); by = R(r + 1, c) - R(r, c)
    g = R(r, c) - bx * (c + 1) - by * (r + 1)
    return Fr(bx), Fr(by), Fr(g)


def main():
    feats = features(); out = []
    for W in map(int, sys.argv[1:]):
        path, H = find(W); Wq, Hq = qdims(W, H); L = W + 1
        eq = load(path, Wq, Hq); U = np.rint(quarter_poisson(eq, W, H)).astype(np.int64)
        assert np.array_equal(lap_quarter(U, W, H), eq.astype(np.int64))
        xc = Wq - 1
        col = U[:, xc]; n = np.r_[np.nan, col[2:] - 2 * col[1:-1] + col[:-2]]   # n[j] = dyy at row j (0-based)
        top = int(0.9 * L) if int(0.9 * L) < Hq - 1 else Hq - 2
        rows = np.arange(1, top)
        # Y block: from row 1 while n in {1,2} and a 2 is followed; P block: 1s
        twos = [j for j in rows if n[j] == 2]
        b = max(twos) if twos else 0
        ydef = [int(j) for j in range(1, b) if n[j] == 1]
        cap = [j for j in rows if j > b and n[j] in (0, 1)]
        pend = max(j for j in range(b + 1, top) if n[j] == 1 and all(n[k] in (0, 1) for k in range(b + 1, j + 1)))
        pdef = [int(j) for j in range(b + 1, pend) if n[j] == 0]
        rec = dict(W=W, b=int(b), y_defects=ydef, p_defects=pdef, lines=[])
        for kind, H2, defs in (("Y", (1, 2), ydef), ("P", (2, 1), pdef)):
            for j in defs:
                # formulas just above and below (avoid the defect row itself and its neighbours)
                Fa = formula_at(U, H2, j - 3, xc - 3); Fb = formula_at(U, H2, j + 3, xc - 3)
                dbx, dby, dg = Fa[0] - Fb[0], Fa[1] - Fb[1], Fa[2] - Fb[2]
                # line dbx X + dby Y + dg = 0 ; follow it leftwards (X decreasing) over cells
                A, B = H2
                def Fval(F, rr, cc):
                    X, Y = cc + 1, rr + 1; return (A * X * X + B * Y * Y) / 2 + F[0] * X + F[1] * Y + F[2]
                pts = []
                if dby != 0:
                    for cc in range(xc, -1, -1):
                        X = cc + 1; Y = -(dbx * X + dg) / dby; rr = int(round(float(Y))) - 1
                        if not (2 <= rr < Hq - 2): break
                        ok = False
                        for r2 in (rr - 1, rr, rr + 1):
                            m = min(Fval(Fa, r2, cc), Fval(Fb, r2, cc))
                            if U[r2, cc] == m: ok = True
                        if not ok:
                            # allow a short gap of up to 2 columns
                            pts.append(None)
                            if len(pts) >= 3 and pts[-3:] == [None, None, None]: break
                            continue
                        pts.append((float(X) / L, float(Y) / L))
                pts = [p for p in pts if p is not None]
                end = pts[-1] if pts else None
                near = None
                if end is not None:
                    d = [(float(np.hypot(end[0] - f[1][0], end[1] - f[1][1])) * L, f[0]) for f in feats]
                    near = sorted(d)[:3]
                rec["lines"].append(dict(kind=kind, row=j, eta_on_axis=(j + 1) / L, dbeta=[str(dbx), str(dby)], dgamma=str(dg),
                                         slope_deta_dxi=(float(-dbx / dby) if dby else None), n_cells=len(pts),
                                         end_xi_eta=end, nearest_features_cells=near))
        out.append(rec); print(json.dumps(rec), flush=True)
    json.dump(out, open(os.path.join(HERE, "data", "centre_defects.json"), "w"), indent=0)


if __name__ == "__main__":
    main()
