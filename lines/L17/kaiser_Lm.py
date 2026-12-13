"""L17: Kaiser's L_m (arXiv 2612.11003 sec. 7: side of the largest CONCENTRIC square on which the identity is
constant 2) measured on verified square identities, vs the pillar prediction (W1 - 2 XL with XL = W1/(2 tau)) and the
2-component bounding box. usage: python3 kaiser_Lm.py DIR (w{W}_h{W}.raw outside the repo). Log: kaiser_Lm.log (append)."""
import sys, os, glob, re
import numpy as np
from scipy.ndimage import label
from l17core import TAU
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kaiser_Lm.log'), 'a')
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'w*_h*.raw')), key=lambda f: int(re.search(r'w(\d+)', f).group(1))):
    W, H = map(int, re.search(r'w(\d+)_h(\d+)\.raw', f).groups())
    if W != H: continue
    e = np.fromfile(f, np.uint8).reshape(H, W)
    # concentric squares: for even W, rows/cols c-r..c+r-1 with c = W/2 (side 2r); odd W: c-r..c+r (side 2r+1)
    best = 0
    for r in range(1, W // 2 + 1):
        lo = W // 2 - r; hi = W // 2 + r if W % 2 == 0 else W // 2 + r + 1
        if lo < 0 or hi > W: break
        if np.all(e[lo:hi, lo:hi] == 2): best = hi - lo
        else: break
    lab, _ = label(e == 2); ys, xs = np.nonzero(lab == lab[H // 2, W // 2])
    pred = (W + 1) * (1 - 1 / TAU)
    s = (f'W = {W}: L (largest concentric all-2 square) = {best}, L/W = {best / W:.5f}; 2-component bbox side '
         f'{np.ptp(xs) + 1} x {np.ptp(ys) + 1}, defects in bbox {(np.ptp(xs) + 1) * (np.ptp(ys) + 1) - len(xs)}; '
         f'prediction (W+1)(1 - 1/tau) = {pred:.2f}; L - pred = {best - pred:+.2f} cells')
    print(s); out.write(s + '\n')
