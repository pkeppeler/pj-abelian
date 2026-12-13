"""WINDOW.md sec. 10: upper barriers from whole records, no domains. Exact integers.

U convention on the full W x H grid. Each record F_i (integer quadratic + LPS periodic part) is a function on all of
Z^2 with Lap F_i <= 3 everywhere (checked here on one full period block). Let s_i = max(0, -min_{sink} F_i), the least
shift making F_i + s_i >= 0 on the sink (sink = the ring X in {0, W+1} or Y in {0, H+1}). Then
    w = min_i (F_i + s_i)   (over the records and their mirror images in both symmetry axes)
has Lap w <= 3 on the grid and w >= 0 on the sink, so w >= U* [proved: min of functions with Lap <= 3 has Lap <= 3].
No gluing is needed. Reports, per record kind, the shifts s_i in units of L and L^2, and the barrier error w - U*
at the axis points y = b/2 (inside Y0) and y = floor(0.45 L) (inside P0). Also the lower bound u_R (Poisson,
Lap = 3, zero sink; L29) at the same points.
usage: python3 global_records.py pieces.json v<W>.bin
"""
import sys, json, math
from fractions import Fraction as Fr
import numpy as np


def val(t):
    return eval(t) if isinstance(t, str) and t[:1] in '[{' else t


class Rec:
    def __init__(self, rec):
        A = [Fr(t) for t in val(rec['A'])]; be = [Fr(t) for t in val(rec['beta'])]; ga = Fr(val(rec['gamma']))
        self.p = {tuple(map(int, k.split(','))): Fr(v) for k, v in val(rec['p']).items()}
        self.hnf = [int(t) for t in val(rec['lattice_hnf'])]
        coef = [A[0] / 2, A[2], A[1] / 2, be[0], be[1], ga] + list(self.p.values())
        D = 1
        for q in coef: D = D * q.denominator // math.gcd(D, q.denominator)
        self.D = D; self.k = [int(q * D) for q in coef[:6]]
        self.A = tuple(val(rec['A'])); self.id = rec['id']

    def __call__(self, X, Y):   # X, Y integer arrays (any sign); quarter row = Y-1, col = X-1
        X = np.asarray(X, dtype=np.int64); Y = np.asarray(Y, dtype=np.int64)
        rows, cols = Y - 1, X - 1
        ha, hb, hd = self.hnf
        i = rows % ha; kk = (rows - i) // ha; j = (cols - kk * hb) % hd
        P = np.zeros(np.broadcast(X, Y).shape, dtype=np.int64)
        for (ii, jj), pv in self.p.items(): P[(i == ii) & (j == jj)] = int(pv * self.D)
        a, c, b, bx, by, g = self.k
        Fd = a * X * X + c * X * Y + b * Y * Y + bx * X + by * Y + g + P
        assert (Fd % self.D == 0).all()
        return Fd // self.D


d = json.load(open(sys.argv[1])); meta = d['meta']; W, H = int(meta['W']), int(meta['H']); L = W + 1
a = np.fromfile(sys.argv[2], dtype=np.int32); c = a.size // W; vcap = a.reshape(c, W).astype(np.int64)
xc = W // 2 + 1
col = [xc * (W + 1 - xc)] + [int(vcap[y - 1, xc - 1]) for y in range(1, c + 1)]
n = {j: col[j - 1] + (col[j + 1] if j + 1 <= c else 0) - 2 * col[j] for j in range(1, c + 1)}
b = max(j for j in n if n[j] == 2)
pts = {'Y0 (b/2)': max(1, b // 2), 'P0 (0.45L)': (45 * L) // 100}
Ustar = {k: xc * (xc - L) + col[y] for k, y in pts.items()}

# sink ring
sx = np.concatenate([np.zeros(H + 2, np.int64), np.full(H + 2, W + 1, np.int64), np.arange(W + 2), np.arange(W + 2)])
sy = np.concatenate([np.arange(H + 2), np.arange(H + 2), np.zeros(W + 2, np.int64), np.full(W + 2, H + 1, np.int64)])

recs = [Rec(r) for r in d['pieces']]
rows_out = []
for R in recs:
    # Lap <= 3 on Z^2: check one full period block (plus margin)
    ha, hb, hd = R.hnf
    BX, BY = np.meshgrid(np.arange(0, hd * ha + 4), np.arange(0, ha * hd + 4))
    F = R(BX, BY)
    lap = F[:-2, 1:-1] + F[2:, 1:-1] + F[1:-1, :-2] + F[1:-1, 2:] - 4 * F[1:-1, 1:-1]
    assert lap.max() <= 3, ('record with Lap > 3', R.id)
    for mirror in ((False, False), (True, False), (False, True), (True, True)):
        fx = (lambda X: W + 1 - X) if mirror[0] else (lambda X: X)
        fy = (lambda Y: H + 1 - Y) if mirror[1] else (lambda Y: Y)
        s = max(0, -int(R(fx(sx), fy(sy)).min()))
        vals = {k: int(R(fx(np.array(xc)), fy(np.array(y)))) + s for k, y in pts.items()}
        rows_out.append((R.A, mirror, s, vals))
print(f'W={W} H={H} c={c} b={b} records={len(recs)} (x4 mirrors); axis points {pts}')
for k in pts:
    best = min(rows_out, key=lambda t: t[3][k])
    err = best[3][k] - Ustar[k]
    print(f'  {k}: barrier min_i(F_i + s_i) - U* = {err} = {err / L:.2f} L = {err / L**2:.4f} L^2, '
          f'attained by A={best[0]} mirror={best[1]} with shift s = {best[2]} ({best[2] / L**2:.4f} L^2)')
shifts = sorted(((t[2], t[0]) for t in rows_out if t[1] == (False, False)))
print('  shifts (no mirror), smallest 5:', [(s, A) for s, A in shifts[:5]])
print('  shifts / L^2 quartiles:', [round(float(np.quantile([t[0] for t in shifts], q)) / L**2, 4) for q in (0, .25, .5, .75, 1)])
P0 = [t for t in rows_out if t[0] == ('2', '1', '0') and t[1] == (False, False)]
for t in P0: print(f'  P0-type record (2,1,0): shift {t[2]} = {t[2] / L**2:.4f} L^2 (needed on the top sink row, where X(X-L) < 0)')
# u_R via direct 1D solves: for each odd mode m, f'' - lam f = 3 * a_m with f(0) = f(H+1) = 0 (discrete)
am_list = [0.0] + [2 / L * float(np.sin(m * np.pi * np.arange(1, W + 1) / L).sum()) for m in range(1, W + 1)]
def uR_at(X0, Y0):
    s = 0.0
    for m in range(1, W + 1):
        am = am_list[m]  # coefficient of the constant 1 in the discrete sine basis
        if abs(am) < 1e-14: continue
        lam = 4 * math.sin(m * math.pi / (2 * L)) ** 2
        mu = math.acosh(1 + lam / 2)
        # discrete solution of f(y+1)+f(y-1)-(2+lam)f(y) = 3 am, f(0)=f(H+1)=0
        part = -3 * am / lam
        t, M = abs(Y0 - (H + 1) / 2), (H + 1) / 2
        ratio = math.exp(mu * (t - M)) * (1 + math.exp(-2 * mu * t)) / (1 + math.exp(-2 * mu * M))  # cosh(mu t)/cosh(mu M)
        hom = part * ratio
        s += (part - hom) * math.sin(m * math.pi * X0 / L)
    return s
for k, y in pts.items():
    u = uR_at(xc, y)
    print(f'  lower bound u_R at {k}: U* - u_R = {Ustar[k] - u:.0f} = {(Ustar[k] - u) / L**2:.4f} L^2')
