"""Local-min test (orchestrator): is u locally the min of its model pieces?
For each model piece q (seam P_c/Y_c with c in [-2,0], k <= 8; top- and left-wall families on [-2,0] depth <= 3;
gaskets of the first Farey triples; P_0; band), locate its patch in W = 4800 data (cells whose window-60 Hessian matches,
L1 < 0.01), take the neighbourhood = cells within 2 x (patch diameter) of the patch centroid (inside the quadrant cap),
and report min over that neighbourhood of (q - u_data) in units of 1/L, plus where it is attained."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
import wallexact as we, leftwall as lw
from wallfamily import Yq
import gasket as G

W, H = 4800, 7200; L = W + 1
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[: H // 2, : W // 2 + 1].astype(float)
ud = U / L ** 2
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
del P
A_, B_, C_ = (uniform_filter(d, 60, mode="nearest")[::3, ::3] for d in (dxx, dyy, dxy))
del dxx, dyy, dxy
rows3, cols3 = np.mgrid[0:A_.shape[0], 0:A_.shape[1]] * 3
kinds, T, Ad, h = piece_table(N=30, depth=8)
pieces = []   # (name, H(2x2), g, r)
for i in np.where(((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -2) & (T[:, 1] <= 8))[0]:
    c, k, a, b, cc, gx, ge, r0 = T[i]
    pieces.append(("%s_%s" % (kinds[i], Fraction(c).limit_denominator(100)), np.array([[a, cc], [cc, b]]), np.array([gx, ge]), r0))
def tree(fa, fb, D, swap):
    out = []
    def rec(fa, fb, d):
        if d >= D: return
        c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
        sols, _ = we.children(fa, fb, c, k, nx=4001)
        if not sols: return
        f = sols[0]; out.append(f); rec(fa, f, d + 1); rec(f, fb, d + 1)
    rec(fa, fb, 0)
    return [lw.unswap(f) if swap else f for f in out]
for n in (-1, -2):
    for f in tree(dict(Yq(n)), dict(Yq(n + 1)), 3, False):
        pieces.append(("Wtop_%s" % f["c"], f["H"], f["g"], f["r"]))
    for f in tree(lw.Pswapped(n), lw.Pswapped(n + 1), 3, True):
        pieces.append(("Wleft_%s" % f["c"], f["H"], f["g"], f["r"]))
# gaskets: root matching data best (choose the root with smallest |q - u| at its matched cells)
for (a, b) in ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0))):
    for kind in ("P", "Y"):
        m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
        fa, fm, fb = G.Q(kind, a), G.Q(kind, m), G.Q(kind, b)
        for z4, r4 in [(z, r) for z, r in G.descartes(G.circle(fa), G.circle(fm), G.circle(fb)) if abs(abs(z.real) - r) > 1e-9 and r > 0]:
            t2 = 2 + r4; H4 = np.array([[(t2 + z4.real) / 2, z4.imag / 2], [z4.imag / 2, (t2 - z4.real) / 2]])
            from scipy.optimize import fsolve
            sols = []
            for tr in range(40):
                rng = np.random.default_rng(tr)
                g0 = (fa["g"] + fm["g"] + fb["g"]) / 3; r0 = (fa["r"] + fm["r"] + fb["r"]) / 3
                eqs = lambda v: [G.gapz(dict(H=H4, g=np.array(v[:2]), r=v[2]), x)[0] for x in (fa, fm, fb)]
                v, info, ier, msg = fsolve(eqs, np.r_[g0 + rng.normal(0, 0.05, 2), r0 + rng.normal(0, 0.01)], full_output=True, xtol=1e-14)
                if ier == 1 and max(abs(np.array(eqs(v)))) < 1e-12 and not any(np.allclose(v, s, atol=1e-9) for s in sols): sols.append(v)
            for si, v in enumerate(sols):
                pieces.append(("G%s(%s,%s,%s)#%d" % (kind, a, m, b, si), H4, v[:2], v[2]))
pieces.append(("P0", np.array([[2.0, 0], [0, 1.0]]), np.array([-1.0, -h]), h * h / 2))
res = []
ys = (rows3 + 1) / L; xs = (cols3 + 1) / L
for name, Hm, g, r in pieces:
    m = (np.abs(A_ - Hm[0, 0]) + np.abs(B_ - Hm[1, 1]) + np.abs(C_ - Hm[0, 1])) < 0.01
    if m.sum() < 3:
        res.append(dict(name=name, cells=int(m.sum()))); continue
    pr, pc = rows3[m], cols3[m]
    cy, cx = pr.mean(), pc.mean(); diam = max(np.ptp(pr), np.ptp(pc), 30)
    rad = 2 * diam
    y0, y1 = int(max(cy - rad, 0)), int(min(cy + rad, int(h * L) - 2)); x0, x1 = int(max(cx - rad, 0)), int(min(cx + rad, W // 2))
    if y1 <= y0 or x1 <= x0:
        res.append(dict(name=name, cells=int(m.sum()))); continue
    Y, X = np.mgrid[y0:y1, x0:x1]
    eta, xi = (Y + 1) / L, (X + 1) / L
    q = 0.5 * (Hm[0, 0] * xi ** 2 + 2 * Hm[0, 1] * xi * eta + Hm[1, 1] * eta ** 2) + g[0] * xi + g[1] * eta + r
    d = (q - ud[y0:y1, x0:x1]) * L
    j = np.unravel_index(d.argmin(), d.shape)
    onpatch = (q - ud[y0:y1, x0:x1])[(np.abs(Y - cy) < diam / 4) & (np.abs(X - cx) < diam / 4)] * L
    res.append(dict(name=name, cells=int(m.sum()), patch_centre=(round(cx / L, 4), round(cy / L, 4)), diam=round(diam / L, 4),
                    min_q_minus_u=float(d.min()), at=(round((x0 + j[1] + 1) / L, 4), round((y0 + j[0] + 1) / L, 4)),
                    onpatch_med=float(np.median(onpatch)) if onpatch.size else None))
    r_ = res[-1]
    print("%-24s cells %5d centre %s diam %.4f  min(q-u)*L = %+9.2f at %s  (on-patch median %+.2f)" % (name, r_["cells"], r_["patch_centre"], r_["diam"], r_["min_q_minus_u"], r_["at"], r_["onpatch_med"] if r_["onpatch_med"] is not None else np.nan), flush=True)
json.dump(res, open("localmin.json", "w"), indent=1, default=float)
