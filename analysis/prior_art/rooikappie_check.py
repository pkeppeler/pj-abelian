"""Check the rooikappie project's constants and data against this repository's closed forms.

Their repository is not copied here. Fetch it at the commit we checked and pass its path:
    git init rk && cd rk && git fetch --depth 1 https://github.com/rooikappie/abelian-sandpile-identity main
    git checkout FETCH_HEAD     # we checked 717cac5d46974cd2d5de12f61455338c293bc482 (tag v1.0)
    python3 -I analysis/prior_art/rooikappie_check.py <path to rk> lines/L28/data/c_W.tsv

1. Symbolic: their exact relations (STATUS.md, "exact (patch algebra)") evaluated on our closed forms
   s = 1 - 1/tau, lambda = tau^2/(tau^2+tau+1), h = (tau^2+2tau-1)/(2(tau^2+1)), mu = 1/(tau^2+tau+1),
   reduced modulo our cubic 2t^3 - t^2 - 3t - 2.
2. Data: their half-strip end-zone widths w(a) (data/halfstrip_widths.txt) against our caps; our table
   lines/L28/data/c_W.tsv stores c = cap - 1, so the cap is c + 1.
3. Data: their certified square sides (data/sides_cloud_upto10240.txt, data/sides_pc.txt) against slope 1 - 1/tau.
"""
import sys, collections
import numpy as np, sympy as sp

rk, ours = sys.argv[1], sys.argv[2]

t = sp.symbols('t', positive=True)
f = 2*t**3 - t**2 - 3*t - 2
lam = t**2/(t**2 + t + 1); s = 1 - 1/t; h = (t**2 + 2*t - 1)/(2*(t**2 + 1)); mu = 1/(t**2 + t + 1)
num = lambda e: sp.factor(sp.numer(sp.together(e)))
print('1. symbolic')
print('   k = (3 lam - 1)/(2(1 - lam)) versus 1 - s: numerator of the difference =', num((3*lam - 1)/(2*(1 - lam)) - (1 - s)))
print('   x*(s) = (2 - s^2)/(2(2 - 2s + s^2)) minus h, simplified =', sp.simplify((2 - s**2)/(2*(2 - 2*s + s**2)) - h))
print('   their mu = (7 - 13 lam)/(5 - 7 lam) minus 1/(tau^2+tau+1): numerator =', num((7 - 13*lam)/(5 - 7*lam) - mu))
tau = float(sp.nsolve(f, t, 1.7))
S, L, H = 1 - 1/tau, tau**2/(tau**2 + tau + 1), (tau**2 + 2*tau - 1)/(2*(tau**2 + 1))
print('   tau = %.12f: s = %.9f, lambda = %.9f (their window [0.51993, 0.519996]), h = %.9f (their 0.68142 +- 0.0001)' % (tau, S, L, H))

print('2. half-strip end zone versus our cap')
w = {}
for l in open(rk + '/data/halfstrip_widths.txt'):
    if l.startswith('#') or not l.strip(): continue
    p = l.split(); w[int(p[0])] = int(p[1])
cap = {}
for l in open(ours):
    p = l.split()
    if p and p[0].isdigit(): cap[int(p[0])] = int(p[1]) + 1
common = sorted(set(w) & set(cap))
print('   their widths a = %d..%d (%d); shared with our table: %d' % (min(w), max(w), len(w), len(common)))
print('   w(a) - cap(a) over shared widths:', dict(collections.Counter(w[a] - cap[a] for a in common)))
rest = sorted(a for a in w if a not in cap)
print('   their widths beyond our table:', [(a, w[a], round(w[a] - H*(a + 1), 3)) for a in rest], '(a, w, w - h(a+1))')

print('3. central square side versus slope 1 - 1/tau')
side = {}
for fn in ['sides_cloud_upto10240.txt', 'sides_pc.txt']:
    for l in open(rk + '/data/' + fn):
        p = l.split()
        if len(p) >= 2 and p[0].isdigit(): side[int(p[0])] = int(p[1])
N = np.array(sorted(n for n in side if n >= 1000), dtype=float); Y = np.array([side[int(n)] for n in N], dtype=float)
r = Y - S*N
(a1, b1), *_ = np.linalg.lstsq(np.vstack([N, np.ones_like(N)]).T, Y, rcond=None)
print('   %d sizes n = %d..%d' % (len(N), N.min(), N.max()))
print('   fixed slope %.7f: offset mean %.3f, rms about the mean %.3f, trend of residuals %.2e per unit n' % (S, r.mean(), r.std(), np.polyfit(N, r, 1)[0]))
print('   free fit: slope %.7f, offset %.3f; free slope minus 1 - 1/tau = %.2e' % (a1, b1, a1 - S))
