"""First numerical v_d (Lemma M' min construction) in the corner-free window xi in [0.2, 0.5], eta in [0.15, 0.7].
Pieces (model only, except the gasket root choice, see below): Ford P_c, Y_c for Farey points of [-1, 0] up to depth d
(+ the integer P_-1, P_0, Y_-1, Y_0), gaskets = Descartes circles of the Farey triples (a, m, b) (P side) with linear
part from the 3 tangencies; the root is chosen as the one whose 3 contacts are farthest from the parents' contact triangle
centroid on the outer side (LPS Lemma 7.4: contacts lie beyond the contact triangle). Band b with domain eta >= h.
Domains: disc D_i around the centroid of the piece's vertices (contacts with its parents and S(c)), radius = rho x max
vertex distance.  v = min over pieces whose disc contains x.  Compared with U/L^2 at W = 4800."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.optimize import fsolve
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
from seam import seam_data
import gasket as G
d_depth = int(sys.argv[1]); rho = float(sys.argv[2])
kinds, T, Ad, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
Sd = {round(r[0], 12): np.array([r[2], r[3]]) for r in Ad}
def Q(kind, c):
    t = T[idx[(kind, round(float(c), 12))]]
    return dict(H=np.array([[t[2], t[4]], [t[4], t[3]]]), g=np.array(t[5:7]), r=t[7])
def contact(f1, f2): return G.gapz(f1, f2)[1]
# Farey points of [-1, 0] to depth d with parents
pts = {Fraction(-1): None, Fraction(0): None}
triples = []
def rec(a, b, d):
    if d > d_depth: return
    m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
    pts[m] = (a, b); triples.append((a, m, b)); rec(a, m, d + 1); rec(m, b, d + 1)
rec(Fraction(-1), Fraction(0), 1)
pieces = []   # (name, f, centre, radius)
for c, par in pts.items():
    for kind in ("P", "Y"):
        f = Q(kind, c); S = Sd[round(float(c), 12)]
        if par is None:   # integer pieces: vertices = contacts with neighbours (-2,-1,0 / -1,0,1 by symmetry) and S
            nb = [Fraction(c) - 1, Fraction(c) + 1] if c == -1 else [Fraction(-1)]
            verts = [S] + [contact(f, Q(kind, x)) for x in nb if (kind, round(float(x), 12)) in idx]
            if c == 0 and kind == "P":
                verts += [np.array([1 - v[0], v[1]]) for v in verts]      # mirror (P_0 is M-symmetric)
                verts.append(np.array([0.5, h]))
            if c == 0 and kind == "Y":
                verts += [np.array([1 - v[0], v[1]]) for v in verts]; verts.append(np.array([0.5, 0.0]))
        else:
            verts = [S, contact(f, Q(kind, par[0])), contact(f, Q(kind, par[1]))]
        verts = np.array(verts); cen = verts.mean(0); rad = np.max(np.linalg.norm(verts - cen, axis=1))
        pieces.append(("%s%s" % (kind, c), f, cen, rho * rad, verts))
for (a, m, b) in triples:
    fa, fm, fb = Q("P", a), Q("P", m), Q("P", b)
    tri = np.array([contact(fa, fm), contact(fm, fb), contact(fa, fb)]); tc = tri.mean(0)
    for z4, r4 in [(z, r) for z, r in G.descartes(G.circle(fa), G.circle(fm), G.circle(fb)) if abs(abs(z.real) - r) > 1e-9 and r > 0]:
        t2 = 2 + r4; H4 = np.array([[(t2 + z4.real) / 2, z4.imag / 2], [z4.imag / 2, (t2 - z4.real) / 2]])
        sols = []
        for tr in range(30):
            rng = np.random.default_rng(tr); g0 = (fa["g"] + fm["g"] + fb["g"]) / 3; r0 = (fa["r"] + fm["r"] + fb["r"]) / 3
            eqs = lambda v: [G.gapz(dict(H=H4, g=np.array(v[:2]), r=v[2]), x)[0] for x in (fa, fm, fb)]
            v, info, ier, msg = fsolve(eqs, np.r_[g0 + rng.normal(0, 0.05, 2), r0 + rng.normal(0, 0.01)], full_output=True, xtol=1e-14)
            if ier == 1 and max(abs(np.array(eqs(v)))) < 1e-12 and not any(np.allclose(v, s, atol=1e-9) for s in sols): sols.append(v)
        best = None
        for v in sols:
            f = dict(H=H4, g=np.array(v[:2]), r=v[2]); cs = np.array([contact(f, x) for x in (fa, fm, fb)])
            # LPS: the child's contacts lie inside the region spanned near the contact triangle; prefer the root whose
            # contact-triangle is smallest and closest to the parents' contact triangle
            score = np.linalg.norm(cs.mean(0) - tc) + np.ptp(cs, 0).sum()
            if best is None or score < best[0]: best = (score, f, cs)
        if best:
            cs = best[2]; cen = cs.mean(0); rad = np.max(np.linalg.norm(cs - cen, axis=1))
            pieces.append(("G(%s,%s,%s)" % (a, m, b), best[1], cen, rho * rad, cs))
W, H = 4800, 7200; L = W + 1
x0, x1, y0, y1 = int(0.2 * L), int(0.5 * L), int(0.15 * L), int(0.7 * L)
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[y0:y1, x0:x1].astype(float) / L ** 2
st = 3
ETA = (np.arange(y0, y1, st) + 1)[:, None] / L; XI = (np.arange(x0, x1, st) + 1)[None, :] / L
ETA = ETA + 0 * XI; XI = XI + 0 * ETA; ud = U[::st, ::st]
v = np.full(XI.shape, np.inf); who = np.full(XI.shape, -1)
from matplotlib.path import Path
from scipy.spatial import ConvexHull
pts2 = np.c_[XI.ravel(), ETA.ravel()]
for i, (nm, f, cen, rad, verts) in enumerate(pieces):
    vv = np.array(verts); c0_ = vv.mean(0); vv = c0_ + rho * (vv - c0_)
    hull = vv[ConvexHull(vv).vertices] if len(vv) >= 3 else vv
    inD = Path(hull).contains_points(pts2, radius=1e-12).reshape(XI.shape)
    q = 0.5 * (f["H"][0, 0] * XI ** 2 + 2 * f["H"][0, 1] * XI * ETA + f["H"][1, 1] * ETA ** 2) + f["g"][0] * XI + f["g"][1] * ETA + f["r"]
    upd = inD & (q < v); v[upd] = q[upd]; who[upd] = i
band = XI * (XI - 1)
inband = ETA >= h
upd = inband & (band < v); v[upd] = band[upd]; who[upd] = len(pieces)
cov = np.isfinite(v)
d = (v - ud) * L
print("depth %d, rho %.2f: pieces %d; coverage of window %.4f" % (d_depth, rho, len(pieces), cov.mean()))
print("  (v - u)*L on covered cells: min %+.2f  1%% %+.2f  median %+.3f  99%% %+.2f" % (d[cov].min(), np.quantile(d[cov], 0.01), np.median(d[cov]), np.quantile(d[cov], 0.99)))
j = np.unravel_index(np.where(cov, d, np.inf).argmin(), d.shape)
print("  worst at (xi, eta) = (%.4f, %.4f), piece %s" % (XI[j], ETA[j], pieces[who[j]][0] if who[j] < len(pieces) else "band"))
bad = cov & (d < -1.0)
names = [p[0] for p in pieces] + ["band"]
from collections import Counter
print("  cells with v - u < -1/L by active piece:", Counter(names[w] for w in who[bad]).most_common(8))
# top of supp(v - b) on the centre column
cc = np.argmin(np.abs(XI[0] - 0.5))
col = (v - band)[:, cc]; okc = cov[:, cc]
pos = np.where(okc & (col > 1e-12))[0]
print("  top of supp(v - b) on the centre column: eta = %.4f (h = %.6f)" % (ETA[pos.max(), 0] if len(pos) else np.nan, h))
json.dump(dict(depth=d_depth, rho=rho, coverage=float(cov.mean()), min=float(d[cov].min()), median=float(np.median(d[cov]))), open("vdhull_%d_%.2f.json" % (d_depth, rho), "w"))
