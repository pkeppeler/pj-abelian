"""P1b (L9 Theorem I checklist): on each model piece's matched patch cells (W = 4800, window-24 Hessian match, L1 < 0.01),
check  max(2 xi(xi-1), 2 eta(eta - 3/2)) <= q <= 0  for the closed-form piece q (not the data), with margins.
Pieces: seam P_c, Y_c (c in [-2, 0], k <= 8), P_0, gaskets (exact Hessians of p3_exact, data-matching root),
top- and left-wall families on [-2, 0] to depth 3."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
import wallexact as we, leftwall as lw
from wallfamily import Yq
import gasket as G
from scipy.optimize import fsolve
W, H = 4800, 7200; L = W + 1
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[: int(0.70 * L), : W // 2 + 1].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
A_, B_, C_ = (uniform_filter(d.astype(float), 24, mode="nearest") for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
Y, X = np.mgrid[0:U.shape[0], 0:U.shape[1]]; eta, xi = (Y + 1) / L, (X + 1) / L
lowb = np.maximum(2 * xi * (xi - 1), 2 * eta * (eta - 1.5))
kinds, T, Ad, h = piece_table(N=30, depth=8)
pieces = []
for i in np.where(((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -2) & (T[:, 1] <= 8))[0]:
    c, k, a, b, cc, gx, ge, r0 = T[i]
    pieces.append(("%s_%s" % (kinds[i], Fraction(c).limit_denominator(100)), (a, b, cc, gx, ge, r0)))
def tree(fa, fb, D, swap):
    out = []
    def rec(fa, fb, d):
        if d >= D: return
        c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
        sols, _ = we.children(fa, fb, c, k, nx=4001)
        if not sols: return
        f = sols[0]; out.append(f); rec(fa, f, d + 1); rec(f, fb, d + 1)
    rec(fa, fb, 0); return [lw.unswap(f) if swap else f for f in out]
for n in (-1, -2):
    for nm, fs in (("Wtop", tree(dict(Yq(n)), dict(Yq(n + 1)), 3, False)), ("Wleft", tree(lw.Pswapped(n), lw.Pswapped(n + 1), 3, True))):
        for f in fs: pieces.append(("%s_%s" % (nm, f["c"]), (f["H"][0, 0], f["H"][1, 1], f["H"][0, 1], f["g"][0], f["g"][1], f["r"])))
for (a, b) in ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0))):
    m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
    fa, fm, fb = G.Q("P", a), G.Q("P", m), G.Q("P", b)
    for z4, r4 in [(z, r) for z, r in G.descartes(G.circle(fa), G.circle(fm), G.circle(fb)) if abs(abs(z.real) - r) > 1e-9 and r > 0]:
        t2 = 2 + r4; H4 = np.array([[(t2 + z4.real) / 2, z4.imag / 2], [z4.imag / 2, (t2 - z4.real) / 2]])
        sols = []
        for tr in range(40):
            rng = np.random.default_rng(tr); g0 = (fa["g"] + fm["g"] + fb["g"]) / 3; r0 = (fa["r"] + fm["r"] + fb["r"]) / 3
            eqs = lambda v: [G.gapz(dict(H=H4, g=np.array(v[:2]), r=v[2]), x)[0] for x in (fa, fm, fb)]
            v, info, ier, msg = fsolve(eqs, np.r_[g0 + rng.normal(0, 0.05, 2), r0 + rng.normal(0, 0.01)], full_output=True, xtol=1e-14)
            if ier == 1 and max(abs(np.array(eqs(v)))) < 1e-12 and not any(np.allclose(v, s, atol=1e-9) for s in sols): sols.append(v)
        for si, v in enumerate(sols): pieces.append(("G(%s,%s,%s)#%d" % (a, m, b, si), (H4[0, 0], H4[1, 1], H4[0, 1], v[0], v[1], v[2])))
res = []; worst_up, worst_lo = -np.inf, np.inf
for name, (a, b, cc, gx, ge, r0) in pieces:
    m = (np.abs(A_ - a) + np.abs(B_ - b) + np.abs(C_ - cc)) < 0.01
    if m.sum() < 3: continue
    q = 0.5 * (a * xi[m] ** 2 + 2 * cc * xi[m] * eta[m] + b * eta[m] ** 2) + gx * xi[m] + ge * eta[m] + r0
    ud = U[m] / L ** 2
    if np.median(np.abs(q - ud)) * L > 1.0: continue          # wrong root of a multi-root gasket: not this patch's piece
    up = float(q.max()); lo = float((q - lowb[m]).min())
    res.append(dict(name=name, cells=int(m.sum()), max_q=up, min_q_minus_lowbarrier=lo))
    worst_up = max(worst_up, up); worst_lo = min(worst_lo, lo)
    print("%-22s cells %6d  max q = %+.4e   min (q - lower barrier) = %+.4e" % (name, m.sum(), up, lo), flush=True)
print("WORST over %d pieces: max q = %+.4e (must be <= 0),  min(q - barrier) = %+.4e (must be >= 0)" % (len(res), worst_up, worst_lo))
json.dump(res, open("p1b.json", "w"), indent=1)
