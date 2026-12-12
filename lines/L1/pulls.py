"""Per-width table and fits against the two candidates (orchestrator request).
Model (constant tau): h = 0.681397069933, beta = 0.188939231201. Alternative (L2 tau_X): h = 0.681472, beta = 0.188671.
python lines/L1/pulls.py -> pulls.md, pulls.json"""
import json, math, os, numpy as np
from fits import load
HERE = os.path.dirname(os.path.abspath(__file__))
CAND = {'model': (0.681397069933, 0.188939231201), 'alt': (0.681472, 0.188671)}
rows = []
for m in load():
    W = m['W']; L = W + 1
    g0 = m.get('gap_lattice(0)'); touch = g0 is not None and abs(g0) < 0.5
    b = m.get('beta_crease')
    needle = (m['crease_first_P0_row'] - m['crease_last_Y0_row'] - 1) if 'crease_first_P0_row' in m else None
    s1 = m.get('S(-1)') if (m.get('gap_lattice(-1)') is not None and abs(m['gap_lattice(-1)']) < 0.5) else None
    r = dict(W=W, H=m['H'], cap=m['cap'], touch=touch, gap0=g0, needle_rows=needle, beta=b,
             X0=0.5 + b if b else None, X1=(s1[0] + s1[1]) if s1 else None,
             S1=s1, S2=m.get('S(-2)') if (m.get('gap_lattice(-2)') is not None and abs(m['gap_lattice(-2)']) < 0.5) else None)
    for k, (h, bb) in CAND.items():
        r[f'cap-hL_{k}'] = m['cap'] - h * L
        r[f'dbeta_cells_{k}'] = (bb - b) * L if b else None
    rows.append(r)

def fit(xs, ys, cols):
    A = np.stack([np.ones_like(xs)] + [xs ** p for p in cols], 1)
    c, *_ = np.linalg.lstsq(A, ys, rcond=None); res = ys - A @ c
    s2 = res @ res / max(len(ys) - A.shape[1], 1); cov = s2 * np.linalg.inv(A.T @ A)
    return c[0], math.sqrt(cov[0, 0]), math.sqrt(s2)

out = dict(rows=rows, fits=[])
lines = ['| W | cap | cap-hL model | cap-hL alt | beta | touch (gap0) | needle rows | dbeta cells model | dbeta cells alt | X(0) | X(-1) |', '|' + '---|' * 11]
for r in rows:
    f = lambda v, p=6: '' if v is None else (f'{v:.{p}f}' if isinstance(v, float) else str(v))
    lines.append(f"| {r['W']} | {r['cap']} | {r['cap-hL_model']:+.2f} | {r['cap-hL_alt']:+.2f} | {f(r['beta'])} | {'yes' if r['touch'] else 'no'} ({f(r['gap0'],1)}) | {f(r['needle_rows'])} | {f(r['dbeta_cells_model'],2)} | {f(r['dbeta_cells_alt'],2)} | {f(r['X0'])} | {f(r['X1'])} |")
lines.append('\nFits of beta = a + b/L (+ c/L^2); quantisation treated as noise (sigma from residuals). Pull = (a - candidate)/se.\n')
lines.append('| set | model | n | a | se | rms (cells) | pull model | pull alt |'); lines.append('|---|---|---|---|---|---|---|---|')
for wmin in (840, 2000, 3000, 4800):
    sel = [r for r in rows if r['W'] >= wmin and r['beta']]
    for touch_only in (False, True):
        s = [r for r in sel if r['touch'] or not touch_only]
        L = np.array([r['W'] + 1 for r in s], float); y = np.array([r['beta'] for r in s])
        for cols, name in (([-1], 'a+b/L'), ([-1, -2], 'a+b/L+c/L^2')):
            if len(s) < len(cols) + 3: continue
            a, se, rms = fit(L, y, cols)
            # residual rms in cells ~ rms*L; report with typical L
            pm, pa = (a - CAND['model'][1]) / se, (a - CAND['alt'][1]) / se
            tag = f"W>={wmin}{' touch-only' if touch_only else ''}"
            out['fits'].append(dict(set=tag, model=name, n=len(s), a=a, se=se, pull_model=pm, pull_alt=pa))
            lines.append(f'| {tag} | {name} | {len(s)} | {a:.6f} | {se:.6f} | {rms*np.median(L):.2f} | {pm:+.1f} | {pa:+.1f} |')
# cap: h from fit cap = h L + c
lines.append('\nFits of cap = h (W+1) + c [+ d/L].\n'); lines.append('| set | model | n | h | se | ratio 2h | pull model | pull alt |'); lines.append('|---|---|---|---|---|---|---|---|')
for wmin in (840, 2000, 3000, 4800):
    s = [r for r in rows if r['W'] >= wmin]
    L = np.array([r['W'] + 1 for r in s], float); y = np.array([r['cap'] for r in s], float)
    for name, extra in (('lin', []), ('lin+1/L', [1 / L])):
        A = np.stack([L, np.ones_like(L)] + extra, 1); c, *_ = np.linalg.lstsq(A, y, rcond=None)
        res = y - A @ c; s2 = res @ res / (len(y) - A.shape[1]); se = math.sqrt(s2 * np.linalg.inv(A.T @ A)[0, 0])
        pm, pa = (c[0] - CAND['model'][0]) / se, (c[0] - CAND['alt'][0]) / se
        out['fits'].append(dict(set=f'cap W>={wmin}', model=name, n=len(s), h=c[0], se=se, pull_model=pm, pull_alt=pa))
        lines.append(f'| W>={wmin} | {name} | {len(s)} | {c[0]:.6f} | {se:.6f} | {2*c[0]:.6f} | {pm:+.1f} | {pa:+.1f} |')
open(os.path.join(HERE, 'pulls.md'), 'w').write('\n'.join(lines) + '\n')
json.dump(out, open(os.path.join(HERE, 'pulls.json'), 'w'), indent=1, default=float)
print('\n'.join(lines))
