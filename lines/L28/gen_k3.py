"""Search K3 exclusion certificates: c(W) = floor(F(W)) on [W0, Wmax] (optionally on one residue class mod m), with
F a real polynomial of degree <= d (d = 1..4) or F = aW + b + g/W. Uses Lemma (St) of k3lib on arithmetic progressions
X = W, W+s, ..., (s a multiple of m). Float search, exact verification by check_k3.py. Writes certs/k3.json."""
import json, os
import numpy as np
from common import load_c, HERE
from k3lib import poly_stencil, null_weights, verify, FAMILIES

c = load_c(); Ws = sorted(c); W1, Wmax = Ws[0], Ws[-1]
C = np.array([c.get(w, 0) for w in range(Wmax + 1)], dtype=np.int64)
out = {'table': 'data/c_W.tsv', 'W_range': [W1, Wmax], 'certs': []}
for fam, d in [('poly1', 1), ('poly2', 2), ('poly3', 3), ('poly4', 4), ('lin_inv', None)]:
    for m in (1, 2):
        best = None
        npts = (d + 2) if d else 4
        for s in range(m, (Wmax - W1) // (npts - 1) + 1, m):
            if d:
                w = np.array(poly_stencil(d), dtype=np.int64)
                pos, neg = w[w > 0].sum(), -w[w < 0].sum()
                Wst = np.arange(max(W1, 3), Wmax - (npts - 1) * s + 1)
                S = sum(int(wi) * C[Wst + k * s] for k, wi in enumerate(w))
                ok = np.nonzero((S >= neg) | (S <= -pos))[0]
                if len(ok):
                    W0 = int(Wst[ok[-1]])
                    if best is None or W0 > best['X'][0]:
                        best = {'fam': fam, 'm': m, 'X': [W0 + k * s for k in range(npts)]}
            else:
                # weights depend on W: approximate float null vector per start, then verify exactly the top candidates
                Wst = np.arange(max(W1, 3), Wmax - 3 * s + 1).astype(float)
                X = np.stack([Wst + k * s for k in range(4)])
                # null vector of [[1..],[x..],[1/x..]] via cross-product-like determinant expansion
                M = np.stack([np.ones_like(X), X, 1 / X])   # 3 x 4 x n
                wv = np.zeros((4, X.shape[1]))
                for k in range(4):
                    idx = [j for j in range(4) if j != k]
                    sub = M[:, idx, :]
                    det = (sub[0, 0] * (sub[1, 1] * sub[2, 2] - sub[1, 2] * sub[2, 1])
                           - sub[0, 1] * (sub[1, 0] * sub[2, 2] - sub[1, 2] * sub[2, 0])
                           + sub[0, 2] * (sub[1, 0] * sub[2, 1] - sub[1, 1] * sub[2, 0]))
                    wv[k] = (-1) ** k * det
                Cx = np.stack([C[(Wst + k * s).astype(int)] for k in range(4)]).astype(float)
                S = (wv * Cx).sum(0); pos = np.where(wv > 0, wv, 0).sum(0); neg = np.where(wv < 0, -wv, 0).sum(0)
                ok = np.nonzero((S >= neg * (1 + 1e-9)) | (S <= -pos * (1 + 1e-9)))[0]
                for i in ok[::-1][:3]:
                    Xs = [int(Wst[i]) + k * s for k in range(4)]
                    if verify(c, fam, Xs)[0]:
                        if best is None or Xs[0] > best['X'][0]:
                            best = {'fam': fam, 'm': m, 'X': Xs}
                        break
        out['certs'].append(best)
        print(fam, 'm=%d' % m, best, flush=True)
json.dump(out, open(os.path.join(HERE, 'certs', 'k3.json'), 'w'), indent=0)
