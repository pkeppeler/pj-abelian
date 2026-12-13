"""Continuum statistics of one gap fill (no data): per piece bend, generation, size (max side of its parent-contact
triangle, L units), patch area (curvilinear triangle, depth-4 arcs) and period-lattice pmax.
Outputs a compact table (npz) used by stats.py:  python3 continuum.py a b side min_size out.npz"""
import sys, os
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline, region_outline, poly_area  # noqa
from lattice import period_lattice  # noqa


def table(a, b, side, min_size):
    pcs, z, worst = build(Fr(a), Fr(b), side, min_size=min_size, check=False)
    R = region_outline(pcs, z); AR = poly_area(R)
    rows = []
    for p in pcs[3:]:
        tri = np.array(list(p.contacts.values()))
        s = max(np.linalg.norm(tri[i] - tri[j]) for i in range(3) for j in range(i + 1, 3))
        ar = poly_area(patch_outline(p, pcs, z, depth=4))
        v1, v2, idx = period_lattice(*p.circ.hess())
        rows.append((p.gen, float(p.circ.k), s, ar, max(np.hypot(*v1), np.hypot(*v2))))
    return np.array(rows), AR, worst


if __name__ == "__main__":
    a, b, side, ms, out = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5]
    T, AR, worst = table(a, b, side, ms)
    np.savez(out, T=T, AR=AR, worst=worst)
    print(len(T), "pieces; region area", AR, "check", worst)
