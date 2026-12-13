"""L17: pillar box (the centre component of 2s) on freshly generated identities, vs the closed form.
usage: python3 fresh_check.py DIR   (DIR holds w{W}_h{H}.raw files, made with `python -m sandpile.identity brute/from-coarse`
outside the repo).  Log: fresh_check.log (appended)."""
import sys, os, glob, re
import numpy as np
from scipy.ndimage import label
from l17core import pillar_corner
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fresh_check.log'), 'a')
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'w*_h*.raw'))):
    W, H = map(int, re.search(r'w(\d+)_h(\d+)\.raw', f).groups())
    e = np.fromfile(f, np.uint8).reshape(H, W)
    lab, _ = label(e == 2); ys, xs = np.nonzero(lab == lab[H // 2, W // 2])
    W1, H1 = W + 1., H + 1.; xl, et = pillar_corner(H1 / W1)
    s = (f'{W} x {H} (rho = {H1 / W1:.5f}): pillar box XL = {xs.min() + 0.5}, YT = {ys.min() + 0.5} '
         f'(defect cells inside the box: {(np.ptp(xs) + 1) * (np.ptp(ys) + 1) - len(xs)}); closed form XL = {xl * W1:.2f}, YT = {et * W1:.2f}; '
         f'diff {xs.min() + 0.5 - xl * W1:+.2f}, {ys.min() + 0.5 - et * W1:+.2f} cells')
    print(s); out.write(s + '\n')
