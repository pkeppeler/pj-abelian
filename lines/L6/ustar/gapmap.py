"""Data side of the seam-gap geometry (for L10): W = 7200, P-side seam gaps in [-1, 0].
Per-cell piece labels from the window-24 mean Hessian (L1 < 0.01) against: Ford P_c / Y_c (k <= 12), unit pieces,
gaskets (exact Hessians from p3_exact), degenerate seam family (1, 1, c) for any c ('q'), band, P_0.
Outputs: PNG label map with the model seam curve and model contact points; JSON with per-piece patch extents,
the boundary of P_a near xi = S_xi(a) (eta range), and the seam-meeting angles."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
from seam import seam_data
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W, H = 7200, 10800; L = W + 1
x0, x1, y0, y1 = int(0.14 * L), int(0.5 * L), int(0.08 * L), int(0.5 * L)
U = exact_U(load("/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz", W, H))[: y1 + 20, : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
A_, B_, C_ = (uniform_filter(d.astype(float), 24, mode="nearest")[y0:y1, x0:x1] for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
eta = (np.arange(y0, y1) + 1)[:, None] / L; xi = (np.arange(x0, x1) + 1)[None, :] / L
cands = []
for k in range(1, 13):
    for p in range(-2 * k, 1):
        if np.gcd(p, k) != 1: continue
        c = p / k
        cands.append(("P%s" % Fraction(p, k), 1 + 1 / k ** 2, 1.0, c)); cands.append(("Y%s" % Fraction(p, k), 1.0, 1 + 1 / k ** 2, c))
gas = json.load(open("p3_exact.json"))["gaskets"]
for g in gas:
    hs = [float(Fraction(s)) for s in g["hessian"]]
    cands.append(("G" + g["curvature"] + "(" + ",".join(g["triple"]) + ")", hs[0], hs[1], hs[2]))
cands.append(("band", 2.0, 0.0, 0.0))
names = [c[0] for c in cands]; Hs = np.array([c[1:] for c in cands])
lab = np.full(A_.shape, -1, int); best = np.full(A_.shape, np.inf)
for i, (a, b, c) in enumerate(Hs):
    d = np.abs(A_ - a) + np.abs(B_ - b) + np.abs(C_ - c)
    upd = (d < best) & (d < 0.01); lab[upd] = i; best = np.minimum(best, d)
qdeg = (lab < 0) & (np.abs(A_ - 1) < 0.01) & (np.abs(B_ - 1) < 0.01)    # degenerate seam family (1,1,c)
# model seam and contact points
Ad, res = seam_data(30, 8)
seam_pts = Ad[(Ad[:, 0] >= -1.0) & (Ad[:, 0] <= 0)][:, [0, 2, 3]]
kinds, T, _, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
def quad(kind, c):
    t = T[idx[(kind, round(float(c), 12))]]; return np.array([[t[2], t[4]], [t[4], t[3]]]), t[5:7]
def contact(kind, c1, c2):
    A1, g1 = quad(kind, c1); A2, g2 = quad(kind, c2); return np.linalg.solve(A1 - A2, -(g1 - g2))
out = dict(pieces={}, contacts={}, Pa_vs_qa={})
present = sorted(set(lab[lab >= 0].ravel()))
for i in present:
    m = lab == i
    if m.sum() < 50: continue
    out["pieces"][names[i]] = dict(cells=int(m.sum()), xi=[float(xi[0, np.where(m.any(0))[0]].min()), float(xi[0, np.where(m.any(0))[0]].max())],
                                   eta=[float(eta[np.where(m.any(1))[0], 0].min()), float(eta[np.where(m.any(1))[0], 0].max())])
out["degenerate_q_cells"] = int(qdeg.sum())
for (a, b) in ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0)), (Fraction(-2, 3), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(-1, 3))):
    out["contacts"]["P%s|P%s" % (a, b)] = contact("P", a, b).round(5).tolist()
# P_a vs q_a: rows where P_a patch reaches its maximal xi, compared with S_xi(a)
for a in (Fraction(-1), Fraction(-1, 2), Fraction(-2, 3), Fraction(-1, 3), Fraction(0)):
    nm = "P%s" % a
    if nm not in names: continue
    m = lab == names.index(nm)
    if m.sum() < 50: continue
    Sa = Ad[np.abs(Ad[:, 0] - float(a)) < 1e-12][0]
    cols = np.where(m.any(0))[0]; xmax = xi[0, cols.max()]
    # eta range of the P_a patch within 0.004 of its right-most column
    near = m[:, cols[cols >= cols.max() - int(0.004 * L)]].any(1)
    er = eta[np.where(near)[0], 0]
    out["Pa_vs_qa"][nm] = dict(S=[float(Sa[2]), float(Sa[3])], patch_xi_max=float(xmax), eta_range_at_right_edge=[float(er.min()), float(er.max())])
    print(nm, "S(a) =", (round(Sa[2], 5), round(Sa[3], 5)), " patch right edge xi =", round(float(xmax), 5), " eta-range there", (round(float(er.min()), 4), round(float(er.max()), 4)))
for k, v in out["pieces"].items(): print("%-24s %s" % (k, v))
print("degenerate (1,1,c) cells:", out["degenerate_q_cells"])
print("contacts:", out["contacts"])
# plot
fig, ax = plt.subplots(figsize=(9, 10), dpi=110)
img = np.where(lab >= 0, lab % 20, np.nan); img = np.where(qdeg, 21, img)
ax.imshow(img[::2, ::2], extent=[x0 / L, x1 / L, y1 / L, y0 / L], cmap="tab20", interpolation="nearest")
ax.plot(seam_pts[:, 1], seam_pts[:, 2], "k.", ms=1.5, label="model seam S(c), c in [-1,0]")
for key, z in out["contacts"].items(): ax.plot(z[0], z[1], "r+", ms=10)
for nm in ("P-1", "P0", "P-1/2", "P-2/3", "P-1/3", "Y-1", "Y0", "Y-1/2"):
    if nm in out["pieces"]:
        p = out["pieces"][nm]; ax.text(np.mean(p["xi"]), np.mean(p["eta"]), nm, fontsize=8)
for key in out["pieces"]:
    if key.startswith("G"):
        p = out["pieces"][key]; ax.text(np.mean(p["xi"]), np.mean(p["eta"]), key.split("(")[0], fontsize=7, color="w")
ax.set_xlabel("xi"); ax.set_ylabel("eta (down)"); ax.set_title("W=7200 piece labels (window-24 Hessian), seam gaps of [-1,0]; red + = model P/P contacts")
ax.legend(loc="lower left", fontsize=7)
plt.tight_layout(); plt.savefig("gapmap_7200.png")
json.dump(out, open("gapmap_7200.json", "w"), indent=1)
