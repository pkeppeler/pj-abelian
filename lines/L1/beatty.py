"""Is the cap (or the crease row) an exact rounded line, N(W) = floor(a X + b)?  (X = W for the cap, W+1 for beta)
Feasible (a, b) satisfy N_i <= a X_i + b < N_i + 1 for all widths. LP for min/max a. If infeasible, report the
smallest uniform slack t such that N_i - t <= a X_i + b < N_i + 1 + t is feasible (deviation from the model).
python beatty.py [Wmin]"""
import sys, numpy as np
from scipy.optimize import linprog
from fits import load, series

def feasible_range(X, N, eps=1e-9, slack=0.0):
    A = []; ub = []
    for x, n in zip(X, N):
        A.append([-x, -1]); ub.append(-(n - slack))        # a x + b >= n - slack
        A.append([x, 1]); ub.append(n + 1 + slack - eps)   # a x + b <= n + 1 + slack - eps
    A = np.array(A); ub = np.array(ub)
    out = []
    for s in (1, -1):
        r = linprog([s, 0], A_ub=A, b_ub=ub, bounds=[(None, None), (None, None)], method='highs')
        if r.status != 0: return None
        out.append(r.x[0])
    return out[0], out[1]

def min_slack(X, N):
    # minimise t s.t. n - t <= a x + b <= n + 1 + t
    A = []; ub = []
    for x, n in zip(X, N):
        A.append([-x, -1, -1]); ub.append(-n)
        A.append([x, 1, -1]); ub.append(n + 1)
    r = linprog([0, 0, 1], A_ub=np.array(A), b_ub=np.array(ub), bounds=[(None, None), (None, None), (0, None)], method='highs')
    return r.x

if __name__ == '__main__':
    wmin = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rows = load()
    for key in ('cap', 'beta'):
        Ws, X, Y = series(rows, key)
        N = Y if key == 'cap' else Y - 1.5   # beta: last Y0 row (0-based)
        k = Ws >= wmin
        rng = feasible_range(X[k], N[k])
        print(f'{key}: W>={wmin}, n={k.sum()}, widths {Ws[k].min()}..{Ws[k].max()}')
        if rng:
            lo, hi = rng
            extra = f'ratio in [{2*lo:.7f}, {2*hi:.7f}]' if key == 'cap' else f'ratio(beta) in [{2*np.sqrt(.5-hi*hi):.7f}, {2*np.sqrt(.5-lo*lo):.7f}]'
            print(f'   exact floor model FEASIBLE: a in [{lo:.7f}, {hi:.7f}] (width {hi-lo:.1e}); {extra}')
        else:
            a, b, t = min_slack(X[k], N[k])
            print(f'   exact floor model INFEASIBLE; min extra slack {t:.3f} cells at a={a:.7f}, b={b:.3f}')
