"""L31's blind hook test, envelope half: how far is the envelope minimum of exact piece formulas from U*?
Envelope = pointwise min, over records of data/w600_pieces.json (the 45 versions of the least solution, all exact on
their own cells), of the record's integer function, each extended to the whole quarter. Two variants:
  env_all : min over all 45 records (everything the piece system knows at W = 600);
  env_lad : min over the ladder/side-wall pieces P_k, Y_k and the generated Farey records only (what rgen produces).
Reported on the half-strip rows (Y <= c) and on L31's two test regions: P0's strip and P1's triangle (z-r-w shrunk by
3; z = P0-P1 crossing, r = P1-Y1 rung, w = P1's wall touch, computed from the main sub-patches).
usage: python envelope_test.py
"""
import json, sys
from fractions import Fraction as Fr
import numpy as np
from common29 import load_identity

d = json.load(open("data/w600_pieces.json")); W = d["meta"]["W"]
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
c = d["meta"]["c_last_nonband_row_Y"]
rows, cols = np.mgrid[0:Hq, 0:Wq]; X = cols + 1; Y = rows + 1


def fval(r):
    A = [Fr(x) for x in r["A"]]; be = [Fr(x) for x in r["beta"]]; ga = Fr(r["gamma"])
    a, b, dd = r["lattice_hnf"]
    den = 1
    for q in [A[0] / 2, A[1] / 2, A[2], be[0], be[1], ga] + [Fr(v) for v in r["p"].values()]:
        den = den * q.denominator // np.gcd(den, q.denominator)
    I = [int(q * den) for q in (A[0] / 2, A[2], A[1] / 2, be[0], be[1], ga)]
    Pt = np.zeros((a, dd), np.int64)
    for kk, v in r["p"].items():
        i, j = map(int, kk.split(",")); Pt[i, j] = int(Fr(v) * den)
    i = rows % a; k = (rows - i) // a; j = (cols - k * r["lattice_hnf"][1]) % dd
    v = I[0] * X * X + I[1] * X * Y + I[2] * Y * Y + I[3] * X + I[4] * Y + I[5] + Pt[i, j]
    q, rem = np.divmod(v, den); assert not rem.any(); return q


F = [fval(r) for r in d["pieces"]]
lad = [i for i, r in enumerate(d["pieces"]) if r["A"][:2] in (["2", "1"], ["1", "2"]) or r["A"][0] in ("2",) or r["A"][1] in ("2",)]
env_all = np.min(F, axis=0); env_lad = np.min([F[i] for i in lad], axis=0)
strip = Y <= c


def main_sub(A):
    rs = [r for r in d["pieces"] if r["A"] == A]; return max(rs, key=lambda r: r["cells_owned"])
P0 = main_sub(["2", "1", "0"]); P1 = main_sub(["2", "1", "-1"]); Y1 = main_sub(["1", "2", "-1"])
b = lambda r: [Fr(x) for x in r["beta"]]
dP = [p - q for p, q in zip(b(P0), b(P1))]; z = (float(-dP[1]), float(-dP[0]))         # F_P0 - F_P1 = XY + dP.(X,Y)
# P1 - Y1: Hessian difference (1, -1, 0): (X^2 - Y^2)/2 + dB.(X,Y): critical point X = -dB_x, Y = dB_y
dB = [p - q for p, q in zip(b(P1), b(Y1))]; r_ = (float(-dB[0]), float(dB[1]))
w = (0.0, float(-b(P1)[1]))
Pts = [np.array(p) for p in (z, r_, w)]; cen = sum(Pts) / 3
Pts = [p + (cen - p) * 3 / np.linalg.norm(cen - p) for p in Pts]
s = [(q[0] - p[0]) * (Y - p[1]) - (q[1] - p[1]) * (X - p[0]) for p, q in zip(Pts, Pts[1:] + Pts[:1])]
tri = ((s[0] >= 0) & (s[1] >= 0) & (s[2] >= 0)) | ((s[0] <= 0) & (s[1] <= 0) & (s[2] <= 0))
p0strip = (Y >= int(z[1]) + 3) & (Y <= c - 3) & (X >= 3) & (X <= W // 2 - 3)
out = dict(W=W, c=c, z_XY=z, rung_XY=r_, wall_XY=w, records=len(F), ladder_records=len(lad))
for nm, env in (("env_all", env_all), ("env_lad", env_lad)):
    D = env - U
    for rn, m in (("halfstrip", strip), ("P1_triangle", tri & strip), ("P0_strip", p0strip)):
        dm = D[m]
        out[f"{nm}:{rn}"] = dict(cells=int(m.sum()), exact=int((dm == 0).sum()), below_Ustar=int((dm < 0).sum()),
                                 above_Ustar=int((dm > 0).sum()), min=int(dm.min()), max=int(dm.max()))
print(json.dumps(out, indent=1))

# which records undercut U* on the half strip (each formula alone), and the envelope without the band
und = []
for i, r in enumerate(d["pieces"]):
    Di = (F[i] - U)[strip]
    und.append((int((Di < 0).sum()), int(Di.min()), i, ",".join(r["A"]), ",".join(r["beta"])))
und.sort(reverse=True)
print("records undercutting U* on the half strip (cells, min F-U*, id, A, beta), top 12:")
for t in und[:12]: print("  ", t)
print("records never below U* on the half strip:", sum(1 for t in und if t[0] == 0), "of", len(und))
noband = [i for i, r in enumerate(d["pieces"]) if r["A"] != ["2", "0", "0"]]
env_nb = np.min([F[i] for i in noband], axis=0)
for rn, m in (("halfstrip", strip), ("P1_triangle", tri & strip), ("P0_strip", p0strip)):
    dm = (env_nb - U)[m]
    print("env without band", rn, dict(cells=int(m.sum()), exact=int((dm == 0).sum()), below=int((dm < 0).sum()), above=int((dm > 0).sum())))

# L31's level-0/1 generated set only: P0, P1, Y0, Y1 sub-patches and the side-wall Farey piece Q(1/2) = (2, 1/4, -1/2)
gen = [i for i, r in enumerate(d["pieces"]) if r["A"] in (["2", "1", "0"], ["2", "1", "-1"], ["1", "2", "0"], ["1", "2", "-1"], ["2", "1/4", "-1/2"])]
env_g = np.min([F[i] for i in gen], axis=0)
own = np.load("data/w600_owner.npz")["owner"]
print("generated set:", len(gen), "records")
for rn, m in (("P1_triangle", tri & strip), ("P0_strip", p0strip)):
    dm = (env_g - U)[m]
    print("env(level 0/1 + Q(1/2))", rn, dict(cells=int(m.sum()), exact=int((dm == 0).sum()), below=int((dm < 0).sum()), above=int((dm > 0).sum()), min=int(dm.min()), max=int(dm.max())))
    # which generated record is the (first) argmin on the below cells
    am = np.argmin([F[i] for i in gen], axis=0)
    bad = m & (env_g < U)
    from collections import Counter
    print("   argmin record on below-cells:", Counter(",".join(d["pieces"][gen[j]]["A"]) + " " + ",".join(d["pieces"][gen[j]]["beta"]) for j in am[bad]).most_common(4))
