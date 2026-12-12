"""Seam P/Y-side contacts are linear in (dX, dY) for fixed Stern-Brocot address: every subtree contact is
dX * u + dY * v (positions relative to S(a)). Test the reduction of (G2) to the two pure modes (dY = 0: 'X mode',
dX = 0: 'Y mode'), each a one-parameter self-similar family in r:
for the triple (a, m, b), is there one direction n with n.(T - z_am) >= 0 >= n.(H - z_am) for the left-child hulls H of
BOTH modes (and the same at z_mb for the right child)? If so, n separates T from the true child hull for all (dX, dY)."""
import numpy as np
from l10core import TAU, sX, sY, thX, thY
from shapely.geometry import MultiPoint, Polygon

def contact(r, Xa, Ya, dX, dY, side):
    mX, mY = Xa + thX(r) * dX, Ya + thY(r) * dY
    m = np.array([(mX + mY) / 2, (mX - mY) / 2]); Sa = np.array([(Xa + Ya) / 2, (Xa - Ya) / 2])
    Sb = np.array([(Xa + dX + Ya + dY) / 2, (Xa + dX - Ya - dY) / 2])
    if side == "P": return np.array([m[0], m[1] + r * (m[0] - Sa[0]) + (Sb[0] - m[0]) / r])
    return np.array([m[0] + r * (m[1] - Sa[1]) + (Sb[1] - m[1]) / r, m[1]])
def S(X, Y): return np.array([(X + Y) / 2, (X - Y) / 2])
def subtree(r, Xa, Ya, dX, dY, D, side, acc):
    acc.append(contact(r, Xa, Ya, dX, dY, side)); acc.append(S(Xa, Ya)); acc.append(S(Xa + dX, Ya + dY))
    if D == 0: return acc
    sx, sy = sX(r), sY(r)
    subtree(1 + r, Xa, Ya, sx * dX, sy * dY, D - 1, side, acc)
    subtree(r / (1 + r), Xa + sx * dX, Ya + sy * dY, (1 - sx) * dX, (1 - sy) * dY, D - 1, side, acc)
    return acc
def normals_cone(T, H, v):
    """directions n (angles) with n.(T - v) >= -eps and n.(H - v) <= eps for all points: returns boolean mask over grid."""
    ang = np.linspace(0, 2 * np.pi, 7201)[:-1]; N = np.stack([np.cos(ang), np.sin(ang)], 1)
    t = (np.array(T) - v) @ N.T; h = (np.array(H) - v) @ N.T
    sc = max(np.abs(np.array(T) - v).max(), 1e-300)
    return (t.min(0) >= -1e-12 * sc) & (h.max(0) <= 1e-12 * sc)
for side in "PY":
    worst = []
    for r in [0.02, 0.1, 0.3, 0.7, 1.0, 1.5, 3, 8, 40]:
        ok = []
        for child in ("L", "R"):
            masks = []
            for (dX, dY) in [(1.0, 0.0), (0.0, 1.0)]:
                sx, sy = sX(r), sY(r)
                zam = contact(1 + r, 0, 0, sx * dX, sy * dY, side); zmb = contact(r / (1 + r), sx * dX, sy * dY, (1 - sx) * dX, (1 - sy) * dY, side)
                zab = contact(r, 0, 0, dX, dY, side); T = [zam, zmb, zab]
                if child == "L": H = subtree(1 + r, 0, 0, sx * dX, sy * dY, 11, side, []); v = zam
                else: H = subtree(r / (1 + r), sx * dX, sy * dY, (1 - sx) * dX, (1 - sy) * dY, 11, side, []); v = zmb
                masks.append(normals_cone(T, H, v))
            ok.append((masks[0].any(), masks[1].any(), (masks[0] & masks[1]).any()))
        worst.append((r, ok))
    for r, ok in worst:
        print(side, f"r={r}: (X-mode separable, Y-mode separable, common normal) left child {ok[0]}, right child {ok[1]}")

print("--- left-child hull vs right-child hull (they share S(m)) ---")
def sep_sets(A, B, v):
    ang = np.linspace(0, 2 * np.pi, 7201)[:-1]; N = np.stack([np.cos(ang), np.sin(ang)], 1)
    a = (np.array(A) - v) @ N.T; b = (np.array(B) - v) @ N.T
    sc = np.abs(np.array(A) - v).max()
    return (a.max(0) <= 1e-12 * sc) & (b.min(0) >= -1e-12 * sc)
for side in "PY":
    for r in [0.02, 0.1, 0.3, 1.0, 3, 40]:
        ms = []
        for (dX, dY) in [(1.0, 0.0), (0.0, 1.0)]:
            sx, sy = sX(r), sY(r)
            HL = subtree(1 + r, 0, 0, sx * dX, sy * dY, 11, side, [])
            HR = subtree(r / (1 + r), sx * dX, sy * dY, (1 - sx) * dX, (1 - sy) * dY, 11, side, [])
            ms.append(sep_sets(HL, HR, S(sx * dX, sy * dY)))
        print(side, f"r={r}: X-mode {ms[0].any()}, Y-mode {ms[1].any()}, common {(ms[0] & ms[1]).any()}")
