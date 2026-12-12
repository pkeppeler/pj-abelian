"""Normalised wall subtree (w_a = 0, Dw = 1, ratio r): convex hull of all subtree contacts (depth D) and of the two
child subtrees; do the child hulls meet the interior of T(r)?"""
import numpy as np
from shapely.geometry import Polygon, MultiPoint
def sW(r): return (2 + r) / (3 * (1 + r))
def contacts(r, D, x0=0.0, s=1.0, acc=None):
    """contacts of subtree of normalised interval (offset x0, scale s, ratio r), depth D (including its own z)."""
    if acc is None: acc = []
    acc.append((x0 + s / (1 + r), s))
    if D == 0: return acc
    sg = sW(r)
    contacts(1 + r, D - 1, x0, s * sg, acc)
    contacts(r / (1 + r), D - 1, x0 + s * sg, s * (1 - sg), acc)
    return acc
def T(r):
    sg = sW(r)
    return Polygon([(1 / (3 * (1 + r)), sg), ((3 + 2 * r) / (3 * (1 + r)), 1 - sg), (1 / (1 + r), 1)])
for r in [0.01, 0.2, 0.5, 1, 2, 5, 100]:
    sg = sW(r)
    HL = MultiPoint(contacts(1 + r, 14, 0, sg) + [(0, 0), (sg, 0)]).convex_hull
    HR = MultiPoint(contacts(r / (1 + r), 14, sg, 1 - sg) + [(sg, 0), (1, 0)]).convex_hull
    t = T(r)
    print(f"r={r}: |HL & T|/|T| = {HL.intersection(t).area/t.area:.3e}, |HR & T|/|T| = {HR.intersection(t).area/t.area:.3e}, "
          f"|HL & HR| = {HL.intersection(HR).area:.2e}")
    if r == 1:
        print("  hull of full subtree:", np.round(np.array(MultiPoint(contacts(r, 14) + [(0, 0), (1, 0)]).convex_hull.exterior.coords), 4).tolist()[:12])
