"""Band packing between the lines x = 0 and x = 2, period 2 in y (brief/LPS coordinates: Hessian (a, b, c) <-> circle
centre z = (a - b, 2c), radius t - 2 = a + b - 2). Exact generation by Vieta reflection of the complex Descartes
relation: in a gap bounded by a, b, c and created opposite o, the new circle is (k, w) = 2(a + b + c) - o, where k is
the bend and w = k * centre (for a line: k = 0, w = inward unit normal). Integer bends, so k is exact; centres are
float. Returns circles (k, x, y) with 0 <= y < 2 and k <= kmax."""
import math
from fractions import Fraction

def generate(kmax):
    L0 = (0, complex(1, 0)); L2 = (0, complex(-1, 0))
    C0 = (1, complex(1, 0)); C1 = (1, complex(1, 2))
    out = [(1, 1.0, 0.0)]
    stack = [((L0, C0, C1), L2), ((L2, C0, C1), L0)]
    while stack:
        (a, b, c), o = stack.pop()
        k = 2 * (a[0] + b[0] + c[0]) - o[0]
        if k > kmax:
            continue
        w = 2 * (a[1] + b[1] + c[1]) - o[1]
        d = (k, w)
        z = w / k
        out.append((k, z.real, z.imag % 2.0))
        stack += [((a, b, d), c), ((b, c, d), a), ((a, c, d), b)]
    return out

def is_line_tangent(cir, tol=1e-9):
    k, x, y = cir
    r = 1.0 / k
    return abs(x - r) < tol or abs(x - (2 - r)) < tol

def periodic(cs):
    """Add y-translates by -2, +2 (enough for points with 0 <= y < 2)."""
    res = []
    for (k, x, y) in cs:
        for dy in (-2.0, 0.0, 2.0):
            res.append((k, x, y + dy))
    return res
