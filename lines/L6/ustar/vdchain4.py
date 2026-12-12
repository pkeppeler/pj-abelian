"""v_d with L10's exact contact-chain domains (orchestrator spec, 18:11Z), corner-free window
xi in [0.2, 0.5], eta in [0.15, 0.7]; compared with U/L^2 at W = 4800.
Domains:
 * Ford P_a / Y_a (Farey points of [-1,0] of depth <= d, plus the integer pieces): polygon S(a) -> contacts z_{a,c} for the
   Farey neighbours c of a (both chains, down to depth D past the parents), closed through the parent contacts;
   integer pieces additionally through their wall / band vertices.
 * every acute contact triangle Delta(a, m, b) (P side and Y side) down to depth D with diameter > grid: piece = min of
   its three parents.
 * seam gaps G(a, b) at the leaves (depth D): disc of radius 2.17 (dX + dY) about S(a), piece = min(P_a, P_b, Y_a, Y_b).
 * band: eta >= h.
v = min over all domains containing x."""
import numpy as np, sys, json
from fractions import Fraction as Fr
from matplotlib.path import Path
from scipy.ndimage import distance_transform_edt
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
import l10core as L
d, Dch = int(sys.argv[1]), int(sys.argv[2])
seam = L.Seam(D=max(14, Dch + 4))
h = (seam.at(0)[3])
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
def contact(p, q): return L.gap(p, q)[0]
def Pc(c): return seam.P(c)
def Yc(c): return seam.Yp(c)
def chain(a, start, n):
    out = [start]; c = start
    for _ in range(n): c = med(a, c); out.append(c)
    return out
def parents(c):
    if c.denominator == 1: return None
    p, k = c.numerator, c.denominator
    for b in range(1, k):
        if (p * b - 1) % k == 0:
            a = Fr((p * b - 1) // k, b); return a, Fr(p - a.numerator, k - b)
    return None
domains = []   # (name, polygon (N,2) or ('disc', centre, radius), list of pieces for min)

# left-wall family on [-1, 0] (exact-branch solver, swapped coordinates), with domains and mixed gaps
import leftwall as LW, wallexact as WE
def unsw(f): g = LW.unswap(f); return (g["H"][0, 0], g["H"][1, 1], g["H"][0, 1], g["g"][0], g["g"][1], g["r"])
wall_nodes = []
def wrec(fa, fb, dd):
    if dd >= WD: return
    c = Fr(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    sols, _ = WE.children(fa, fb, c, k, nx=4001)
    if not sols: return
    f = sols[0]; wall_nodes.append((f, fa, fb)); wrec(fa, f, dd + 1); wrec(f, fb, dd + 1)
WD = int(sys.argv[3]) if len(sys.argv) > 3 else 4
wrec(LW.Pswapped(-1), LW.Pswapped(0), 0)
Pm1_contacts = []
for f, fa, fb in wall_nodes:
    pf, pa, pb = unsw(f), unsw(fa), unsw(fb)
    za, zb, zab = contact(pf, pa), contact(pf, pb), contact(pa, pb)
    touch = np.array([0.0, WE.wall_contact(f)])
    domains.append(("WL%s" % f["c"], np.array([touch, za, zab, zb]) if False else np.array([touch, za, zb]), [pf]))
    domains.append(("DW(%s)" % f["c"], np.array([za, zb, zab]), [pf, pa, pb]))
    if fa["c"] == -1: Pm1_contacts.append((float(f["c"]), za))
Pm1_contacts.sort(key=lambda t: -t[0])     # from c = -1/2 toward -1: contacts approach the wall touch
Ad = [Fr(-1), Fr(0)]
def rec(a, b, dd):
    if dd > d: return
    m = med(a, b); Ad.append(m); rec(a, m, dd + 1); rec(m, b, dd + 1)
rec(Fr(-1), Fr(0), 1)
for a in Ad:
    for kind, F in (("P", Pc), ("Y", Yc)):
        S = seam.S(a); fa = F(a)
        if a.denominator > 1:
            pl, pr = parents(a)
            right = [contact(fa, F(c)) for c in chain(a, pr, Dch)][::-1]
            left = [contact(fa, F(c)) for c in chain(a, pl, Dch)]
            poly = [S] + right + left
        elif a == 0:
            left = [contact(fa, F(c)) for c in chain(a, Fr(-1), Dch)][::-1]     # z_{0,-1/D} ... z_{0,-1}
            if kind == "P":
                extra = [np.array(p) for p in ((0.17911, 0.62169), (0.07960, 0.66150), (0.03317, 0.67476), (0.01327, 0.67919), (0.0, h), (0.5, h))]
            else:
                zl = left[-1]; extra = [np.array([zl[0], 0.0]), np.array([0.5, 0.0])]
            poly = [S] + left + extra
        else:   # a = -1
            right = [contact(fa, F(c)) for c in chain(a, Fr(0), Dch)][::-1]
            left = [contact(fa, F(c)) for c in chain(a, Fr(-2), Dch)]
            if kind == "P":
                mid = [right[-1]] + [z for _, z in Pm1_contacts] + [np.array([0.0, 0.3232]), left[0]]
            else:
                mid = [right[-1], np.array([0.2911, 0.0]), left[0]]
            poly = [S] + right[:-1] + mid + left[1:]
        domains.append(("%s%s" % (kind, a), np.array(poly), [fa]))


from wallfamily import Yq
def topw(fa, fb, dd, acc):
    if dd >= WD: return
    c = Fr(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    sols, _ = WE.children(fa, fb, c, k, nx=4001)
    if not sols: return
    f = sols[0]; acc.append((f, fa, fb)); topw(fa, f, dd + 1, acc); topw(f, fb, dd + 1, acc)
tnodes = []; topw(dict(Yq(-1)), dict(Yq(0)), 0, tnodes)
def tup(f): return (f["H"][0, 0], f["H"][1, 1], f["H"][0, 1], f["g"][0], f["g"][1], f["r"])
for f, fa, fb in tnodes:
    pf, pa, pb = tup(f), tup(fa), tup(fb)
    za, zb, zab = contact(pf, pa), contact(pf, pb), contact(pa, pb)
    touch = np.array([WE.wall_contact(f), 0.0])
    domains.append(("WT%s" % f["c"], np.array([touch, za, zb]), [pf]))
    domains.append(("DWT(%s)" % f["c"], np.array([za, zb, zab]), [pf, pa, pb]))
# acute gaps
def gaps(a, b, dd, kind, F):
    if dd > d + Dch: return
    m = med(a, b)
    tri = np.array([contact(F(a), F(m)), contact(F(m), F(b)), contact(F(a), F(b))])
    if np.ptp(tri, 0).max() < 3e-4: return
    domains.append(("D%s(%s,%s,%s)" % (kind, a, m, b), tri, [F(a), F(m), F(b)]))
    gaps(a, m, dd + 1, kind, F); gaps(m, b, dd + 1, kind, F)
for kind, F in (("P", Pc), ("Y", Yc)):
    gaps(Fr(-1), Fr(0), 1, kind, F)
    gaps(Fr(-2), Fr(-1), 1, kind, F)
# seam gaps at depth d + Dch leaves
leaves = []
def lrec(a, b, dd):
    if dd >= d: leaves.append((a, b)); return
    m = med(a, b); lrec(a, m, dd + 1); lrec(m, b, dd + 1)
lrec(Fr(-1), Fr(0), 0)
def seam_arc(a, b, depth=9):
    out = []
    def r(x, y, dd):
        if dd >= depth: return
        m = med(x, y); r(x, m, dd + 1); out.append(m); r(m, y, dd + 1)
    r(a, b, 0)
    return [seam.S(c) for c in out]
for a, b in leaves:
    for kind, F in (("P", Pc), ("Y", Yc)):
        fa, fb = F(a), F(b)
        ca = [contact(fa, F(c)) for c in chain(a, b, Dch)][::-1]        # S(a) side ... z_ab
        cb = [contact(fb, F(c)) for c in chain(b, a, Dch)][1:]          # after z_ab ... toward S(b)
        arc = seam_arc(a, b)[::-1]                                       # S(b) side ... S(a) side
        poly = np.array([seam.S(a)] + ca + cb + [seam.S(b)] + arc)
        domains.append(("G%s(%s,%s)" % (kind, a, b), poly, [Pc(a), Pc(b), Yc(a), Yc(b)]))
# grid
W, H = 4800, 7200; LL = W + 1
x0, x1, y0, y1 = int(0.2 * LL), int(0.5 * LL), int(0.15 * LL), int(0.7 * LL)
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[y0:y1, x0:x1].astype(float) / LL ** 2
st = 3
ud = U[::st, ::st]
ETA = (np.arange(y0, y1, st)[:ud.shape[0]] + 1)[:, None] / LL + np.zeros(ud.shape)
XI = (np.arange(x0, x1, st)[:ud.shape[1]] + 1)[None, :] / LL + np.zeros(ud.shape)
P2 = np.c_[XI.ravel(), ETA.ravel()]
v = np.full(XI.shape, np.inf); who = np.full(XI.shape, -1); wmargin = np.zeros(XI.shape, bool)
masks = []
for i, (nm, dom, ps) in enumerate(domains):
    if isinstance(dom, tuple):
        _, cen, rad = dom; m = (XI - cen[0]) ** 2 + (ETA - cen[1]) ** 2 <= rad ** 2
    else:
        lo, hi = dom.min(0), dom.max(0)
        if hi[0] < XI.min() or lo[0] > XI.max() or hi[1] < ETA.min() or lo[1] > ETA.max(): continue
        m = Path(dom).contains_points(P2, radius=1e-12).reshape(XI.shape) | Path(dom[::-1]).contains_points(P2, radius=1e-12).reshape(XI.shape)
    if not m.any(): continue
    q = np.min([L.ev(p, XI, ETA) for p in ps], axis=0)
    inner = distance_transform_edt(m) > 2           # interior by more than 2 grid cells
    better = m & (q < v - 1e-13); tie = m & (np.abs(q - v) <= 1e-13)
    v[better] = q[better]; who[better] = i; wmargin[better] = inner[better]
    wmargin[tie] |= inner[tie]
band = XI * (XI - 1)
mb = ETA >= h
better = mb & (band < v - 1e-13); v[better] = band[better]; who[better] = len(domains); wmargin[better] = True
cov = np.isfinite(v)
dv = (v - ud) * LL
names = [x[0] for x in domains] + ["band"]
from collections import Counter
und = cov & (dv < -1.0)
cc = np.argmin(np.abs(XI[0] - 0.5)); col = (v - band)[:, cc]
pos = np.where(cov[:, cc] & (col > 1e-12))[0]
res = dict(d=d, D=Dch, ndomains=len(domains), coverage=float(cov.mean()), min=float(dv[cov].min()), q01=float(np.quantile(dv[cov], 0.01)),
           median=float(np.median(dv[cov])), q99=float(np.quantile(dv[cov], 0.99)), undercut=int(und.sum()),
           undercut_by=Counter(names[w].split("(")[0] if names[w].startswith(("D", "G")) else names[w] for w in who[und]).most_common(6),
           W_margin_frac=float(wmargin[cov].mean()), top_supp_centre=float(ETA[pos.max(), 0]) if len(pos) else None, h=h)
uncovered = ~cov
res["uncovered_where"] = [float(np.mean(XI[uncovered])) if uncovered.any() else None, float(np.mean(ETA[uncovered])) if uncovered.any() else None]
print(json.dumps(res, default=str))
json.dump(res, open("vdchain4_%d_%d.json" % (d, Dch), "w"), indent=1, default=str)
np.save("/tmp/claude-0/s/341368454067/scratchpad/vdchain4_cov_%d_%d.npy" % (d, Dch), np.where(cov, dv, np.nan))
