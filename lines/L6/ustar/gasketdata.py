"""Value check of model gasket pieces against W = 4800 data: for each Farey triple (a, mediant, b) of P (and Y) pieces
with c in [-2, 0], build the gasket piece (Descartes circle + 3 tangencies, as in gasket.py), then find data points
whose window-60 Hessian matches it (L1 < 0.01) and report |piece - U/L^2| * L."""
import numpy as np, sys
from fractions import Fraction
from scipy.optimize import fsolve
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
import gasket as G
W, H = 4800, 7200; L = W + 1
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[: int(0.7 * L), : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
A_, B_, C_ = (uniform_filter(d, 60, mode="nearest") for d in (dxx, dyy, dxy))
st = 6
ys = np.arange(30, U.shape[0] - 30, st); xs = np.arange(30, W // 2 - 30, st)
Y, X = np.meshgrid(ys, xs, indexing="ij")
aa, bb, cc = A_[Y, X], B_[Y, X], C_[Y, X]
eta, xi = (Y + 1) / L, (X + 1) / L; uval = U[Y, X] / L ** 2
def build(kind, a, b):
    m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
    fa, fm, fb = G.Q(kind, a), G.Q(kind, m), G.Q(kind, b)
    cands = [(z, r) for z, r in G.descartes(G.circle(fa), G.circle(fm), G.circle(fb)) if abs(abs(z.real) - r) > 1e-9 and r > 0]
    out = []
    for z4, r4 in cands:
        t2 = 2 + r4; H4 = np.array([[(t2 + z4.real) / 2, z4.imag / 2], [z4.imag / 2, (t2 - z4.real) / 2]])
        def eqs(v):
            f = dict(H=H4, g=np.array(v[:2]), r=v[2]); return [G.gapz(f, x)[0] for x in (fa, fm, fb)]
        g0 = (fa["g"] + fm["g"] + fb["g"]) / 3; r0 = (fa["r"] + fm["r"] + fb["r"]) / 3
        sols = []
        for tr in range(60):
            rng = np.random.default_rng(tr)
            v, info, ier, msg = fsolve(eqs, np.r_[g0 + rng.normal(0, 0.05, 2), r0 + rng.normal(0, 0.01)], full_output=True, xtol=1e-14)
            if ier == 1 and max(abs(np.array(eqs(v)))) < 1e-12 and not any(np.allclose(v, s, atol=1e-9) for s in sols): sols.append(v)
        out.append((m, H4, sols))
    return out
for kind in ("P", "Y"):
    for (a, b) in ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0)), (Fraction(-2), Fraction(-1))):
        for (m, H4, sols) in build(kind, a, b):
            match = (np.abs(aa - H4[0, 0]) + np.abs(bb - H4[1, 1]) + np.abs(np.abs(cc) - abs(H4[0, 1])) < 0.01) & (np.sign(cc) == np.sign(H4[0, 1]) )
            n = int(match.sum())
            line = "%s triple (%s,%s,%s): gasket Hessian (%.4f, %.4f, %.4f), %d linear-part solutions; data cells matching Hessian: %d" % (kind, a, m, b, H4[0, 0], H4[1, 1], H4[0, 1], len(sols), n)
            if n and sols:
                errs = []
                for v in sols:
                    val = H4[0, 0] * xi[match] ** 2 / 2 + H4[1, 1] * eta[match] ** 2 / 2 + H4[0, 1] * xi[match] * eta[match] + v[0] * xi[match] + v[1] * eta[match] + v[2]
                    errs.append(np.abs(val - uval[match]).max() * L)
                line += "; max |piece - data| x L per solution: " + ", ".join("%.3f" % e for e in errs)
            print(line, flush=True)
