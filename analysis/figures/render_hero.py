"""README figures. Palette fitted by least squares to docs/img/hero.webp (rms 9/255 vs the 4800 identity).
Render a sandpile identity (quarter file, L1 format) as an area-averaged image in the README palette.
Usage: python3 render_hero.py QFILE W H OUT.png PIXW"""
import sys, numpy as np
import os; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, ROOT)
from sandpile.core import load
from PIL import Image
qf, W, H, out, PW = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
Wq, Hq = (W + 1) // 2, (H + 1) // 2
q = load(qf, Wq, Hq)
print('quarter', q.shape, np.bincount(q.ravel(), minlength=4))
PAL = np.array([[46, 38, 88], [201, 88, 50], [31, 158, 117], [249, 237, 219]], float)  # fitted to docs/img/hero.webp
b = Wq // (PW // 2); assert Wq % b == 0 and Hq % b == 0, (Wq, Hq, b)
img = np.zeros((Hq // b, Wq // b, 3))
for v in range(4):
    cnt = (q == v).reshape(Hq // b, b, Wq // b, b).sum((1, 3), dtype=np.int64) / (b * b)
    img += cnt[..., None] * PAL[v]
row = np.concatenate([img, img[:, ::-1]], 1); full = np.concatenate([row, row[::-1]], 0)
Image.fromarray(np.clip(np.rint(full), 0, 255).astype(np.uint8)).save(out)
print('wrote', out, full.shape, 'block', b)
