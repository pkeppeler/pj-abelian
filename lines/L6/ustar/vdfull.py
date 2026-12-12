"""v_d on the full quadrant xi in (0, 1/2], eta in (0, 3/4] (both walls, the corner), model only.
Levels [-n-1, -n], n = 0..NL-1 (l10core evaluates any c <= 0 exactly via the corner self-similarity).
Per level: Ford P/Y (Farey depth <= d, plus integers) with contact-chain polygons; acute gaps = L10's exact LPS hexagons
Z = z_ab + c Lam H(r) (P side; Y side coordinate-swapped with Lam_Y); seam gaps = Jordan polygons (P_a chain, P_b chain,
seam arc) with min(P_a, P_b, Y_a, Y_b); left- and top-wall Ford families (exact-branch solver, depth WD) with
(touch, parent contacts) triangles and their contact triangles; band on eta >= h.
Usage: vdfull.py W d D WD NL"""
import numpy as np, sys, json
from fractions import Fraction as Fr
from matplotlib.path import Path
from scipy.ndimage import distance_transform_edt
from collections import Counter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
import l10core as L
import leftwall as LW, wallexact as WE
from wallfamily import Yq
W_, d, Dch, WD, NL = (int(a) for a in sys.argv[1:6])
seam = L.Seam(D=12); h = seam.at(0)[3]; TAU = L.TAU
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
def contact(p, q): return L.gap(p, q)[0]
Pc, Yc = seam.P, seam.Yp
def chain(a, start, n):
    out = [start]; c = start
    for _ in range(n): c = med(a, c); out.append(c)
    return out
def parents(c):
    p, k = c.numerator, c.denominator
    for b in range(1, k):
        if (p * b - 1) % k == 0:
            a = Fr((p * b - 1) // k, b); return a, Fr(p - a.numerator, k - b)
def XY(c): S = seam.S(c); return S[0] + S[1], S[0] - S[1]
domains = []
def tup(f): return (f["H"][0, 0], f["H"][1, 1], f["H"][0, 1], f["g"][0], f["g"][1], f["r"])
def unsw(f): return tup(LW.unswap(f))
# ---------------- wall families per level
leftwall_P_contacts, topwall_Y_contacts = {}, {}    # integer n -> list of (contact, side)
def wtree(fa, fb, swap, acc, dd=0):
    if dd >= WD: return
    c = med(fa["c"], fb["c"]); k = fa["k"] + fb["k"]
    sols, _ = WE.children(fa, fb, c, k, nx=4001)
    if not sols: return
    f = sols[0]; acc.append((f, fa, fb)); wtree(fa, f, swap, acc, dd + 1); wtree(f, fb, swap, acc, dd + 1)
for n in range(NL):
    for swap in (True, False):
        fa0 = LW.Pswapped(-n - 1) if swap else dict(Yq(-n - 1)); fb0 = LW.Pswapped(-n) if swap else dict(Yq(-n))
        acc = []; wtree(fa0, fb0, swap, acc)
        conv = unsw if swap else tup
        seq = [fa0] + [f for f, _, _ in acc] + [fb0]
        seq = sorted(seq, key=lambda f: float(f["c"]))
        for f1, f2 in zip(seq[:-1], seq[1:]):
            p1, p2 = conv(f1), conv(f2)
            z = contact(p1, p2)
            t1, t2 = WE.wall_contact(f1), WE.wall_contact(f2)
            T1 = np.array([0.0, t1]) if swap else np.array([t1, 0.0]); T2 = np.array([0.0, t2]) if swap else np.array([t2, 0.0])
            domains.append(("WG%s(%s,%s)" % ("L" if swap else "T", f1["c"], f2["c"]), np.array([T1, z, T2]), [p1, p2]))
        for f, fa, fb in acc:
            pf, pa, pb = conv(f), conv(fa), conv(fb)
            za, zb, zab = contact(pf, pa), contact(pf, pb), contact(pa, pb)
            t = WE.wall_contact(f); touch = np.array([0.0, t]) if swap else np.array([t, 0.0])
            domains.append(("W%s%s" % ("L" if swap else "T", f["c"]), np.array([touch, za, zb]), [pf]))
            domains.append(("DW%s(%s)" % ("L" if swap else "T", f["c"]), np.array([za, zb, zab]), [pf, pa, pb]))
            store = leftwall_P_contacts if swap else topwall_Y_contacts
            if fa["c"] == fa0["c"]: store.setdefault(-n - 1, []).append((float(f["c"]), za, "right"))   # adjacent to the integer piece at -n-1, on its right (c > -n-1)
            if fb["c"] == fb0["c"]: store.setdefault(-n, []).append((float(f["c"]), zb, "left"))
        if swap: wtouchP = {-n - 1: np.array([0.0, WE.wall_contact(fa0)]), -n: np.array([0.0, WE.wall_contact(fb0)])}
        else: wtouchY = {-n - 1: np.array([WE.wall_contact(fa0), 0.0]), -n: np.array([WE.wall_contact(fb0), 0.0])}
        if swap: leftwall_P_contacts.setdefault("touch", {}).update(wtouchP)
        else: topwall_Y_contacts.setdefault("touch", {}).update(wtouchY)
# ---------------- Ford pieces per level
for n in range(NL):
    a0, b0 = Fr(-n - 1), Fr(-n)
    pts = []
    def rec(a, b, dd):
        if dd > d: return
        m = med(a, b); pts.append(m); rec(a, m, dd + 1); rec(m, b, dd + 1)
    rec(a0, b0, 1)
    for a in pts:
        pl, pr = parents(a)
        for kind, F in (("P", Pc), ("Y", Yc)):
            fa = F(a)
            right = [contact(fa, F(c)) for c in chain(a, pr, Dch)][::-1]
            left = [contact(fa, F(c)) for c in chain(a, pl, Dch)]
            domains.append(("%s%s" % (kind, a), np.array([seam.S(a)] + right + left), [fa]))
for n in range(NL + 1):
    a = Fr(-n)
    for kind, F, store in (("P", Pc, leftwall_P_contacts), ("Y", Yc, topwall_Y_contacts)):
        fa = F(a); S = seam.S(a)
        right = [contact(fa, F(c)) for c in chain(a, a + 1, Dch)][::-1] if n > 0 else []
        left = [contact(fa, F(c)) for c in chain(a, a - 1, Dch)]
        wr = sorted([z for (cw, z, side) in store.get(-n, []) if side == "right"], key=lambda z: 0)
        wl = [z for (cw, z, side) in store.get(-n, []) if side == "left"]
        touch = store["touch"].get(-n)
        # order wall contacts by distance from the touch point (far -> near on the right side, near -> far on the left)
        if touch is not None:
            wr = sorted(wr, key=lambda z: -np.linalg.norm(z - touch)); wl = sorted(wl, key=lambda z: np.linalg.norm(z - touch))
        if n == 0:
            if kind == "P":
                poly = [S] + left[::-1][:-1] + [left[-1]] + sorted(wl, key=lambda z: z[1]) + [np.array([0.0, h]), np.array([0.5, h])]
                # left chain reversed goes S(0) -> z_{0,-1}; then left-wall contacts down to the corner (0, h)
                poly = [S] + left[::-1] + sorted(wl, key=lambda z: -z[0]) + [np.array([0.0, h]), np.array([0.5, h])]
            else:
                poly = [S] + left[::-1] + sorted(wl, key=lambda z: -z[1]) + ([touch] if touch is not None else []) + [np.array([0.5, 0.0])]
        else:
            mid = ([right[-1]] if right else []) + wr + ([touch] if touch is not None else []) + wl
            poly = [S] + right[:-1] + mid + left
        domains.append(("%s%s" % (kind, a), np.array(poly), [fa]))
# ---------------- acute gaps as LPS hexagons
def D2(r): return (6 * TAU ** 2 + 10 * TAU + 4) * r * r + (17 * TAU ** 2 + 17 * TAU + 10) * r + (6 * TAU ** 2 + 10 * TAU + 4)
def Hhex(r): return np.array([(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)], float)
def gaps(a, b, dd, maxd):
    if dd > maxd: return
    m = med(a, b); r = b.denominator / a.denominator
    Xa, Ya = XY(a); Xb, Ya2 = XY(b)
    dX = Xb - Xa; dY = Ya2 - Ya
    cr = TAU * (TAU + 1) / D2(r)
    for kind, F in (("P", Pc), ("Y", Yc)):
        zab = contact(F(a), F(b))
        if kind == "P":
            Lam = dX * (r * TAU + 1) + dY * (r + TAU); hexa = zab + cr * Lam * Hhex(r)
        else:
            Lam = dX * (r * TAU + 1) - dY * (r + TAU); hexa = zab + cr * Lam * Hhex(r)[:, ::-1]
        if np.ptp(hexa, 0).max() < 2e-4: continue
        domains.append(("D%s(%s,%s,%s)" % (kind, a, m, b), hexa, [F(a), F(m), F(b)]))
    gaps(a, m, dd + 1, maxd); gaps(m, b, dd + 1, maxd)
for n in range(NL): gaps(Fr(-n - 1), Fr(-n), 1, d + Dch)
# ---------------- seam gaps at depth d
def seam_arc(a, b, depth=9):
    out = []
    def r(x, y, dd):
        if dd >= depth: return
        mm = med(x, y); r(x, mm, dd + 1); out.append(mm); r(mm, y, dd + 1)
    r(a, b, 0); return [seam.S(c) for c in out]
for n in range(NL):
    leaves = []
    def lrec(a, b, dd):
        if dd >= d: leaves.append((a, b)); return
        m = med(a, b); lrec(a, m, dd + 1); lrec(m, b, dd + 1)
    lrec(Fr(-n - 1), Fr(-n), 0)
    for a, b in leaves:
        for kind, F in (("P", Pc), ("Y", Yc)):
            fa, fb = F(a), F(b)
            ca = [contact(fa, F(c)) for c in chain(a, b, Dch)][::-1]
            cb = [contact(fb, F(c)) for c in chain(b, a, Dch)][1:]
            poly = np.array([seam.S(a)] + ca + cb + [seam.S(b)] + seam_arc(a, b)[::-1])
            domains.append(("G%s(%s,%s)" % (kind, a, b), poly, [Pc(a), Pc(b), Yc(a), Yc(b)]))
print("domains:", len(domains), flush=True)
# ---------------- grid and evaluation
H_ = 3 * W_ // 2; LL = W_ + 1
path = {4800: "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", 7200: "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz"}[W_]
st = 3 if W_ == 4800 else 4
U = exact_U(load(path, W_, H_))[: int(0.75 * LL), : W_ // 2 + 1].astype(float)[::st, ::st] / LL ** 2
ny, nx = U.shape
etav = (np.arange(ny) * st + 1) / LL; xiv = (np.arange(nx) * st + 1) / LL
v = np.full(U.shape, np.inf); who = np.full(U.shape, -1, int); marg = np.zeros(U.shape, bool)
for i, (nm, poly, ps) in enumerate(domains):
    lo, hi = poly.min(0), poly.max(0)
    i0, i1 = np.searchsorted(xiv, lo[0]), np.searchsorted(xiv, hi[0], side="right")
    j0, j1 = np.searchsorted(etav, lo[1]), np.searchsorted(etav, hi[1], side="right")
    if i1 <= i0 or j1 <= j0: continue
    XI, ETA = np.meshgrid(xiv[i0:i1], etav[j0:j1])
    pp = np.c_[XI.ravel(), ETA.ravel()]
    m = (Path(poly).contains_points(pp) | Path(poly[::-1]).contains_points(pp)).reshape(XI.shape)
    if not m.any(): continue
    q = np.min([L.ev(p, XI, ETA) for p in ps], axis=0)
    inner = distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1] > 2
    sv, sw, sm = v[j0:j1, i0:i1], who[j0:j1, i0:i1], marg[j0:j1, i0:i1]
    better = m & (q < sv - 1e-13); tie = m & (np.abs(q - sv) <= 1e-13)
    sv[better] = q[better]; sw[better] = i; sm[better] = inner[better]; sm[tie] |= inner[tie]
XI, ETA = np.meshgrid(xiv, etav)
band = XI * (XI - 1); mb = ETA >= h
better = mb & (band < v - 1e-13); v[better] = band[better]; who[better] = len(domains); marg[better] = True
cov = np.isfinite(v); dv = (v - U) * LL
names = [x[0] for x in domains] + ["band"]
und = cov & (dv < -1.0)
cc = int(np.argmin(np.abs(xiv - 0.4995))); col = (v - band)[:, cc]; pos = np.where(cov[:, cc] & (col > 1e-12))[0]
rr = np.hypot(XI, ETA)
corner = []
for r0, r1 in ((0, 0.005), (0.005, 0.01), (0.01, 0.02), (0.02, 0.04), (0.04, 0.08), (0.08, 0.16), (0.16, 1.0)):
    sel = (rr >= r0) & (rr < r1)
    if sel.any(): corner.append((r0, r1, round(float(cov[sel].mean()), 4), int(sel.sum())))
walls = dict(left_strip=float(cov[:, :max(1, int(0.01 * LL / st))].mean()), top_strip=float(cov[:max(1, int(0.01 * LL / st)), :].mean()))
res = dict(W=W_, d=d, D=Dch, WD=WD, levels=NL, ndomains=len(domains), coverage=float(cov.mean()),
           min=float(dv[cov].min()), q01=float(np.quantile(dv[cov], 0.01)), median=float(np.median(dv[cov])), q99=float(np.quantile(dv[cov], 0.99)),
           undercut=int(und.sum()), undercut_by=Counter(names[w].split("(")[0] for w in who[und]).most_common(6),
           W_margin=float(marg[cov].mean()), top_supp_centre=float(etav[pos.max()]) if len(pos) else None, h=h,
           corner_coverage_by_radius=corner, wall_strip_coverage=walls)
j = np.unravel_index(np.where(cov, dv, np.inf).argmin(), dv.shape); res["min_at"] = [float(XI[j]), float(ETA[j]), names[who[j]]]
unc = ~cov; res["uncovered_centroid"] = [float(XI[unc].mean()), float(ETA[unc].mean())] if unc.any() else None
print(json.dumps(res, default=str), flush=True)
json.dump(res, open("vdfull_%d_%d_%d_%d_%d.json" % (W_, d, Dch, WD, NL), "w"), indent=1, default=str)
np.save("/tmp/claude-0/s/341368454067/scratchpad/vdfull_%d.npy" % W_, np.where(cov, dv, np.nan))
