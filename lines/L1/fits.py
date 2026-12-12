"""Finite-size fits for the cap height, beta and seam points (line L1).

All quantities are cell counts that are quantised (half-integer contacts, integer cap), so we regress
the cell count on the size:  N(W) = a * W' + b [+ c / W']  with W' = W (cap) or W + 1 (continuum coords),
for several minimum widths. The slope a is the limit (h, beta, S components). Error bars:
  * OLS standard error from the residual scatter (residuals are O(1) cells, roughly iid),
  * jackknife over widths,
  * spread over ansaetze and minimum width (systematic).
python lines/L1/fits.py  -> prints tables, writes lines/L1/fits.json
"""
import json, glob, os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = dict(beta=0.188939, ratio=1.362794)


def load():
    rows = []
    for f in glob.glob(os.path.join(HERE, 'results', 'w*_h*.json')):
        m = json.load(open(f))
        rows.append(m)
    rows.sort(key=lambda m: m['W'])
    return rows


def ols(x, y, model):
    x = np.asarray(x, float); y = np.asarray(y, float)
    cols = [x, np.ones_like(x)] + ([1 / x] if model == 'lin+1/W' else [])
    A = np.stack(cols, 1)
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    res = y - A @ coef
    dof = max(len(y) - A.shape[1], 1)
    s2 = res @ res / dof
    cov = s2 * np.linalg.inv(A.T @ A)
    # jackknife
    jk = []
    for i in range(len(y)):
        k = np.ones(len(y), bool); k[i] = False
        c, *_ = np.linalg.lstsq(A[k], y[k], rcond=None); jk.append(c[0])
    jk = np.array(jk); n = len(y)
    jse = math.sqrt((n - 1) / n * ((jk - jk.mean()) ** 2).sum()) if n > 2 else float('nan')
    return dict(a=float(coef[0]), se=float(math.sqrt(cov[0, 0])), jse=jse, rms=float(math.sqrt(s2)), n=n,
                coef=[float(c) for c in coef], maxres=float(np.abs(res).max()))


def series(rows, key):
    xs, ys, Ws = [], [], []
    for m in rows:
        W = m['W']; L = W + 1
        if key == 'cap':
            v = m['cap']; x = W
        elif key == 'beta':
            if m.get('beta_crease') is None: continue
            v = m['beta_crease'] * L; x = L
        elif key == 'y0':
            if m.get('y0_fit') is None: continue
            v = m['y0_fit'] * L; x = L
        elif key.startswith('S'):
            n, comp = key[1], int(key[3])
            s = m.get(f'S(-{n})'); g = m.get(f'gap_lattice(-{n})')
            if s is None or g is None or abs(g) > 0.5: continue  # only exact contacts
            v = s[comp] * L; x = L
        xs.append(x); ys.append(v); Ws.append(W)
    return np.array(Ws), np.array(xs, float), np.array(ys, float)


def main():
    rows = load()
    out = {}
    for key in ['cap', 'beta', 'y0', 'S1_0', 'S1_1', 'S2_0', 'S2_1']:
        Ws, xs, ys = series(rows, key)
        out[key] = []
        print(f'\n== {key}: {len(Ws)} widths {list(Ws)}')
        for wmin in (840, 1440, 2400, 3000, 4800, 6000):
            k = Ws >= wmin
            for model in ('lin', 'lin+1/W'):
                need = 4 if model == 'lin' else 6
                if k.sum() < need: continue
                f = ols(xs[k], ys[k], model)
                f.update(wmin=wmin, model=model)
                out[key].append(f)
                extra = ''
                if key == 'cap': extra = f'ratio = {2 * f["a"]:.6f} +- {2 * max(f["se"], f["jse"]):.6f}'
                if key == 'beta': extra = f'ratio(beta) = {2 * math.sqrt(0.5 - f["a"] ** 2):.6f}'
                if key == 'y0': extra = f'ratio(y0) = {2 * f["a"]:.6f}'
                print(f'  W>={wmin:5d} {model:8s} n={f["n"]:2d} slope {f["a"]:.6f} se {f["se"]:.6f} jk {f["jse"]:.6f} '
                      f'rms {f["rms"]:.2f} cells maxres {f["maxres"]:.2f}  {extra}')
    json.dump(out, open(os.path.join(HERE, 'fits.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
