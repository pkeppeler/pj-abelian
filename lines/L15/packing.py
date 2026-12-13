"""The Apollonian band packing (strip 0 <= x <= 2, lines x = 0, x = 2, unit circles at (1, 2n)) in exact
curvature-centre coordinates, and classification of a Hessian A = (a, b, c) (our normalisation, Lap U <= 3):
circle centre (a - b, 2c), radius a + b - 2 (LPS eq. 1.3 shifted by I). The packing of our u* is two band packings,
[0, 2] (seam P / left wall side) and its mirror [-2, 0] (Y / top wall side); x -> -x is a <-> b.
classify(A) -> 'circle' (in the packing), 'point' (radius 0), 'other' (radius < 0, or a circle not in the packing).
"""
from fractions import Fraction as Fr

def _gen(N):
    # quadruple of (k, kx, ky): lines have k = 0 and (kx, ky) = unit inward normal
    root = [(Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(-1), Fr(0)), (Fr(1), Fr(1), Fr(0)), (Fr(1), Fr(1), Fr(2))]
    out = set()
    def add(v):
        k, kx, ky = v
        if k > 0:
            x, y = kx / k, ky / k
            y = y % 2
            out.add((x, y, 1 / k))
    for v in root: add(v)
    # unit circles of the other period are translates; generate inside one period cell, then reduce y mod 2
    stack = [(root, -1)]
    while stack:
        q, last = stack.pop()
        for i in range(4):
            if i == last: continue
            s = [sum(q[j][t] for j in range(4) if j != i) for t in range(3)]
            v = tuple(2 * s[t] - q[i][t] for t in range(3))
            if v[0] <= q[i][0] or v[0] > N: continue
            nq = list(q); nq[i] = v
            add(v)
            stack.append((nq, i))
    return out

_cache = {}
def circles(N=400):
    if N not in _cache: _cache[N] = _gen(N)
    return _cache[N]

def classify(A, N=400):
    a, b, c = (Fr(x) for x in A)
    r = a + b - 2
    if r == 0: return "point"
    if r < 0: return "other"
    x, y = a - b, (2 * c) % 2
    if 1 / r > N: return "unknown(curv>N)"
    S = circles(N)
    if (x, y, r) in S or (-x, y, r) in S: return "circle"
    return "other"

if __name__ == "__main__":
    S = circles(200)
    print(len(S), "circles with curvature <= 200 in one period")
    for A in [(2, 1, 0), (1, 2, 0), (Fr(5, 4), 1, Fr(-1, 2)), (Fr(4, 3), Fr(3, 4), Fr(-1, 2)), (Fr(58, 33), Fr(3, 11), Fr(-5, 11)),
              (Fr(29, 28), Fr(83, 84), Fr(-17, 28)), (Fr(17, 9), 1, -5), (Fr(1, 4), 2, Fr(-1, 2))]:
        print(A, classify(A))
