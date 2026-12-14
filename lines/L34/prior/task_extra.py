"""Extras [exploratory, post hoc]: (a) p(n) of u without the single letter 2, linear vs quadratic fit, compared with nulls;
(b) what the data can say at s = eps = 470.917: supertile slots and their common factors."""
import os
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
w, carr, fl, phi, psi = words()
lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def pn(s, nmax=16, drop=None):
    out = []
    for n in range(1, nmax + 1):
        S = {bytes(s[i:i + n].astype(np.uint8)) for i in range(len(s) - n + 1) if drop is None or drop not in s[i:i + n]}
        out.append(len(S))
    return np.array(out)
P('(a) p(n) fits on n = 1..16 (and 1..12): residual rms of the best linear a n + b and quadratic a n^2 + b n + c fits; quadratic coefficient')
n = np.arange(1, 17)
cases = {'u (factors without the letter 2)': pn(w['u'][200:], drop=2), 'u (all)': pn(w['u'][200:]), 'k': pn(w['k'][200:] + 1), 'null sturm': pn(w['sturm'][200:]),
         'null torusA': pn(w['torusA'][200:]), 'null torusB': pn(w['torusB'][200:]), 'null torusC': pn(w['torusC'][200:]), 'null torusA_k': pn(w['torusA_k'][200:] + 1),
         'calib trib_bin': pn(w['trib_bin'][200:]), 'calib subK_bin': pn(w['subK_bin'][200:])}
for nm, p in cases.items():
    r = []
    for hi in (16, 12):
        l = np.polyfit(n[:hi], p[:hi], 1); q = np.polyfit(n[:hi], p[:hi], 2)
        r.append((np.sqrt(np.mean((np.polyval(l, n[:hi]) - p[:hi])**2)), np.sqrt(np.mean((np.polyval(q, n[:hi]) - p[:hi])**2)), q[0]))
    P(f'  {nm:34s} p = {p.tolist()}')
    P(f'  {"":34s} n<=16: rms lin {r[0][0]:6.2f} quad {r[0][1]:5.2f} a2 = {r[0][2]:.3f} | n<=12: rms lin {r[1][0]:5.2f} quad {r[1][1]:5.2f} a2 = {r[1][2]:.3f} | first diffs {np.diff(p).tolist()}')

P('\n(b) s = eps = 470.917. Level-1 supertile slots inside the data: positions n = 1..7 map to [eps n, eps (n+1)) = ' + ', '.join(f'{int(470.917 * i)}..{int(470.917 * (i + 1))}' for i in range(1, 8)))
u = w['u']
P('    base letters u(1..8) (c(0) := 0): ' + ''.join(map(str, u[1:9])) + '   k(1..8): ' + ' '.join(map(str, w['k'][1:9])))
def lcf_aligned(a0, b0, L, dmax):
    """longest common factor between u[a0:a0+L] and u[b0:b0+L] at relative alignment |d| <= dmax."""
    best = 0
    for d in range(-dmax, dmax + 1):
        x = u[a0:a0 + L]; y = u[b0 + d:b0 + d + L]
        m = min(len(x), len(y)); eq = (x[:m] == y[:m]).astype(np.int8)
        run = 0; mx = 0
        for e in eq:
            run = run + 1 if e else 0
            if run > mx: mx = run
        best = max(best, mx)
    return best
eps = 470.917187
P('    longest common factor between slots i and j at relative alignment |d| <= 40 (rows/cols n = 1..7; under an exact letter-to-block substitution acting on u, same-letter slots would share ~hundreds):')
M = np.zeros((8, 8), dtype=int)
for i in range(1, 8):
    for j in range(i + 1, 8):
        a0 = int(round(eps * i)); b0 = int(round(eps * j)); L = min(471, 3800 - b0 - 41)
        M[i, j] = lcf_aligned(a0, b0, L, 40)
for i in range(1, 8):
    P('     n=%d (u=%d): ' % (i, u[i]) + ' '.join(f'{M[i, j]:4d}' if j > i else '   .' for j in range(1, 8)))
same = [M[i, j] for i in range(1, 8) for j in range(i + 1, 8) if u[i] == u[j]]; diff = [M[i, j] for i in range(1, 8) for j in range(i + 1, 8) if u[i] != u[j]]
P(f'    same base letter: {len(same)} pairs, LCF mean {np.mean(same):.1f} max {max(same)}; different letter: {len(diff)} pairs, mean {np.mean(diff):.1f} max {max(diff)}')
rng = np.random.default_rng(5)
ctl = []
for _ in range(400):
    a0 = int(rng.integers(200, 3300)); b0 = int(rng.integers(200, 3300))
    if abs(a0 - b0) < 600: continue
    ctl.append(lcf_aligned(a0, b0, min(471, 3800 - max(a0, b0) - 41), 40))
P(f'    control (random pairs of 471-windows, same alignment freedom, {len(ctl)} pairs): LCF mean {np.mean(ctl):.1f}, q95 {np.quantile(ctl, 0.95):.0f}, max {max(ctl)}')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'task_extra_out.txt'), 'w').write('\n'.join(lines) + '\n')
