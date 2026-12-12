"""Check Gamma-bar normalisation on the identity: local quadratic fits of U_id on k x k windows;
for well-fitted windows compare t = a + b with 2 + m(z), z = (a - b, 2c)."""
import numpy as np, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
from sandpile.core import load, exact_U
from apollo import circles, m_func
W, H, k = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
a = load(f"/tmp/claude-0/s/341368454067/scratchpad/ids/w{W}_h{H}.raw", W, H)
U = exact_U(a).astype(float)
yy, xx = np.mgrid[0:k, 0:k].astype(float)
xx -= xx.mean(); yy -= yy.mean()
A = np.stack([xx**2 / 2, yy**2 / 2, xx * yy, xx, yy, np.ones_like(xx)], -1).reshape(-1, 6)
pinv = np.linalg.pinv(A)
from numpy.lib.stride_tricks import sliding_window_view
win = sliding_window_view(U[: H // 2], (k, k))[::4, ::4]
sh = win.shape[:2]
Y = win.reshape(sh[0], sh[1], -1)
coef = Y @ pinv.T
res = Y - coef @ A.T
rms = np.sqrt((res ** 2).mean(-1))
aa, bb, cc = coef[..., 0], coef[..., 1], coef[..., 2]
m = m_func(circles(1 / 400))
t = aa + bb
z1, z2 = aa - bb, 2 * cc
good = rms < float(sys.argv[4])
exc = (t - 2 - m(z1, z2))[good]
print("windows", good.size, "good", good.sum())
print("excess t-2-m: max %.4f  quantiles" % exc.max(), np.quantile(exc, [0.01, 0.1, 0.5, 0.9, 0.99]).round(4))
print("t range", t[good].min().round(3), t[good].max().round(3))
# windows with t>2.05: show a few
idx = np.argsort(-t[good])[:10]
print(np.stack([aa[good][idx], bb[good][idx], cc[good][idx], t[good][idx], m(z1, z2)[good][idx]], 1).round(3))
