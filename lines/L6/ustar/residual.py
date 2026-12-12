"""Monotone-scheme residual of the assembled candidate u* on the quadrant cap, N = 80, 160, 320.
u* := closed-form piece wherever the W = 7200 window-60 Hessian identifies one (P_c, Y_c with c in [-12, 0], k <= 12;
top-wall family W_c on [-1,0] and [-2,-1] to depth 4; P_0 + band), else the data value U/L^2 (wall layer etc.).
Residual r = |T(u) - u| of the scheme of section 4 (inner variant: circles r >= 1/16, floor 0, R = 3), evaluated
at grid points whose stencil is inside the region; reported for (i) u_data, (ii) u*, separately on points labelled by
a closed-form piece and on the rest."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.ndimage import uniform_filter, map_coordinates
sys.path.append("/home/user/pj-abelian"); sys.path.append("..")
from sandpile.core import load, exact_U
from pieces import piece_table
from wallfamily import Yq
import wallexact as we
from monotone import Scheme, option_list
from apollo import circles
from mono_nb import pack
import numba as nb

W = 7200; L = W + 1; H = 3 * W // 2
U = exact_U(load("/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz", W, H))[: int(0.72 * L) + 2, : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
A_, B_, C_ = (uniform_filter(d, 60, mode="nearest") for d in (dxx, dyy, dxy))
del dxx, dyy, dxy, P
# closed-form pieces: (a, b, c, gx, ge, r0)
kinds, T, Ad, h = piece_table(N=30, depth=8)
sel = ((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -12) & (T[:, 1] <= 12)
lib = [tuple(t[2:8]) for t in T[sel]]
lib.append((2.0, 1.0, 0.0, -1.0, -h, h * h / 2))      # P_0 = xi(xi-1) + (eta-h)^2/2 (same as P at c=0, kept explicitly)
def collect(fa, fb, d, D, acc):
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    sols, _ = we.children(fa, fb, c, k, nx=4001)
    for f in sols:
        acc.append(f)
        if collect(fa, f, d + 1, D, acc) and collect(f, fb, d + 1, D, acc): return True
        acc.pop()
    return False
wall = []
for n in (-1, -2):
    acc = []; collect(dict(Yq(n)), dict(Yq(n + 1)), 0, 4, acc); wall += acc
for f in wall:
    lib.append((f["H"][0, 0], f["H"][1, 1], f["H"][0, 1], f["g"][0], f["g"][1], f["r"]))
lib = np.array(lib)
print("library pieces:", len(lib), " wall pieces:", len(wall), flush=True)

def ustar_and_label(xi, eta):
    """data value, closed-form value (or nan), label index (or -1) at points (lattice coordinates from xi, eta)."""
    X = xi * L - 1; Y = eta * L - 1
    ud = map_coordinates(U, [Y, X], order=1) / L ** 2
    a = map_coordinates(A_, [Y, X], order=1); b = map_coordinates(B_, [Y, X], order=1); c = map_coordinates(C_, [Y, X], order=1)
    D = np.abs(a[:, None] - lib[:, 0]) + np.abs(b[:, None] - lib[:, 1]) + np.abs(c[:, None] - lib[:, 2])
    j = D.argmin(1); ok = D[np.arange(len(j)), j] < 0.01
    t = lib[j]
    val = t[:, 0] * xi ** 2 / 2 + t[:, 1] * eta ** 2 / 2 + t[:, 2] * xi * eta + t[:, 3] * xi + t[:, 4] * eta + t[:, 5]
    band = xi * (xi - 1)
    isband = (np.abs(a - 2) < 0.01) & (np.abs(b) < 0.01) & (np.abs(c) < 0.01)
    val = np.where(isband, band, val); ok = ok | isband
    return ud, np.where(ok, val, np.nan), np.where(ok, j, -1)

@nb.njit(cache=True)
def resid_at(u, s, ins, tj, ti, fx, l2, lam, floor, h2, mask):
    Mm, Nn = u.shape; nd = s.shape[0]
    out = np.full((Mm, Nn), np.nan)
    base = np.empty(nd); coef = np.empty(nd)
    for j in range(Mm):
        for i in range(Nn):
            if not mask[j, i]: continue
            up = u[j - 1, i] if j > 0 else 0.0; dn = u[j + 1, i]; lf = u[j, i - 1] if i > 0 else 0.0; rt = u[j, i + 1]
            best = (up + dn + lf + rt - (2 + floor) * h2) / 4
            for d in range(nd):
                A = 0.0; Bc = 0.0; ss = 0.0
                for k in range(2):
                    sv = s[d, k, j, i]
                    val = u[tj[d, k, j, i], ti[d, k, j, i]] if ins[d, k, j, i] else fx[d, k, j, i]
                    A += val / sv; Bc += 1.0 / sv; ss += sv
                base[d] = A / Bc; coef[d] = ss / 2 * l2[d] / Bc
            for o in range(lam.shape[0]):
                tc = -1e300
                for d in range(nd):
                    t = base[d] - lam[o, d] * coef[d]
                    if t > tc: tc = t
                if tc < best: best = tc
            out[j, i] = best - u[j, i]
    return out

C = circles(0.01); opts = option_list(C, 1 / 16)
res = {}
for N in (80, 160, 320):
    Lr = 0.70
    S = Scheme(2 * (N // 2), Lr, opts, floor=0.0, R=3, obstacle=False)
    Mm, Nn = S.I.shape
    # fill a full-width array by mirror symmetry (xi > 1/2 mirrors xi < 1/2)
    J, I = S.J, S.I
    xi = np.minimum(I, S.N - I) / S.N; eta = J / S.N
    ud, us, lab = ustar_and_label(xi.ravel(), eta.ravel())
    ud = ud.reshape(Mm, Nn); us = us.reshape(Mm, Nn); lab = lab.reshape(Mm, Nn)
    ustar = np.where(np.isfinite(us), us, ud)
    pk = pack(S)
    lam = np.ascontiguousarray(S.lam)
    # evaluate at points with eta < h - margin and stencil away from the truncation row
    mask = (eta < h - 4 / N) & (J < Mm - 4) & (I < Nn - 3)
    rd = resid_at(ud, *pk, lam, 0.0, S.h ** 2, mask)
    rs = resid_at(ustar, *pk, lam, 0.0, S.h ** 2, mask)
    labelled = mask & (lab >= 0)
    # points whose whole 7x7 neighbourhood carries the same label (patch interiors)
    from scipy.ndimage import minimum_filter, maximum_filter
    same = (minimum_filter(lab, 7) == maximum_filter(lab, 7)) & labelled
    edge = labelled & ~same
    alllab = minimum_filter((lab >= 0).astype(np.uint8), 7).astype(bool)
    clean_edge = edge & alllab
    q = lambda r, m: (float(np.nanmedian(np.abs(r[m]))), float(np.nanquantile(np.abs(r[m]), 0.99)), float(np.nanmax(np.abs(r[m])))) if m.any() else None
    row = dict(N=N, n_mask=int(mask.sum()), frac_labelled=float(labelled.sum() / mask.sum()),
               data_all=q(rd, mask), ustar_patch_interior=q(rs, same), ustar_patch_edges=q(rs, edge),
               data_patch_edges=q(rd, edge), ustar_clean_edges=q(rs, clean_edge), n_clean_edges=int(clean_edge.sum()), ustar_unlabelled=q(rs, mask & (lab < 0)))
    # residual in units of h^2 (the scheme's natural scale): print
    print("N=%d  (residual |T u - u| / h^2: median, 99%%, max)" % N)
    print("   clean edges (all 7x7 stencil points closed-form):", row["n_clean_edges"])
    for kk in ("data_all", "ustar_patch_interior", "ustar_patch_edges", "ustar_clean_edges", "data_patch_edges", "ustar_unlabelled"):
        v = row[kk]
        print("   %-22s %s" % (kk, None if v is None else tuple(round(x / S.h ** 2, 4) for x in v)))
    print("   labelled fraction %.3f" % row["frac_labelled"], flush=True)
    res[N] = row
json.dump(res, open("residual.json", "w"), indent=1)
