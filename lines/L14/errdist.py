"""Distribution of U_exact - V (V = evaluator) by region kind, on the quarter.  usage: errdist.py W Ufile [d D WD NL fill_cells]"""
import sys, time, json, pickle
import numpy as np
import ueval
W = int(sys.argv[1]); H = 3 * W // 2; Uf = sys.argv[2]
d, D, WD, NL = (int(a) for a in sys.argv[3:7]) if len(sys.argv) > 6 else (3, 4, 4, 12)
fc = float(sys.argv[7]) if len(sys.argv) > 7 else 4.0
wm = float(sys.argv[8]) if len(sys.argv) > 8 else None
L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
t = time.time()
dom = ueval.base_cached(d, D, WD, NL, wm)
ueval.add_fills(dom, L_, fc)
V, K = ueval.rasterize(dom, W, H)
U = np.fromfile(Uf, np.int64).reshape(Hq, Wq)
E = U - V            # >0: evaluator below the exact potential (safe side)
cov = np.isfinite(V)
print("coverage %.6f, build+raster %.0fs" % (cov.mean(), time.time() - t))
res = {}
for k, name in enumerate(ueval.KINDS):
    m = (K == k) & cov
    if not m.any(): continue
    e = E[m] / L_
    res[name] = dict(frac=float(m.mean()), min=float(e.min()), q01=float(np.quantile(e, .01)), median=float(np.median(e)),
                     mean=float(e.mean()), q99=float(np.quantile(e, .99)), max=float(e.max()))
    print("%-9s frac %.4f  (U-V)/L: min %+.4f q01 %+.4f med %+.4f mean %+.4f q99 %+.4f max %+.4f" % ((name,) + tuple(res[name].values())))
e = E[cov] / L_
print("ALL      min %+.4f q01 %+.4f med %+.4f mean %+.4f q99 %+.4f max %+.4f" % (e.min(), np.quantile(e, .01), np.median(e), e.mean(), np.quantile(e, .99), e.max()))
np.save("/tmp/claude-0/s/550345135559/scratchpad/V%d.npy" % W, V)
np.save("/tmp/claude-0/s/550345135559/scratchpad/E%d.npy" % W, np.where(cov, E, np.nan).astype(np.float32))
np.save("/tmp/claude-0/s/550345135559/scratchpad/K%d.npy" % W, K)
json.dump(dict(W=W, params=[d, D, WD, NL, fc], coverage=float(cov.mean()), kinds=res, stats={k: len(v) for k, v in dom.stats.items()}), open("/tmp/claude-0/s/550345135559/scratchpad/errdist_%d.json" % W, "w"), indent=1)
