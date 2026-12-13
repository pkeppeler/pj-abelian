"""Same relative corner region (top-left, width W/F) of two identities, rendered at the same pixel size.
Usage: python3 render_corner.py OUT.png F PIX qfileA WA HA qfileB WB HB"""
import sys, numpy as np
import os; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, ROOT)
from sandpile.core import load
from PIL import Image
out, F, PIX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
PAL = np.array([[46, 38, 88], [201, 88, 50], [31, 158, 117], [249, 237, 219]], float)
panels = []
for i in range(2):
    qf, W, H = sys.argv[4 + 3 * i], int(sys.argv[5 + 3 * i]), int(sys.argv[6 + 3 * i])
    q = load(qf, (W + 1) // 2, (H + 1) // 2)
    n = W // F; c = q[:n, :n]
    b = n // PIX
    if b >= 1 and n % PIX == 0:
        img = sum(((c == v).reshape(PIX, b, PIX, b).mean((1, 3)))[..., None] * PAL[v] for v in range(4))
        im = Image.fromarray(np.rint(img).astype(np.uint8))
    else:
        im = Image.fromarray(PAL[c].astype(np.uint8)).resize((PIX, PIX), Image.BOX)
    panels.append(np.asarray(im)); print(qf, 'corner', n, 'cells ->', PIX, 'px')
gap = np.full((PIX, 12, 3), 255, np.uint8)
Image.fromarray(np.concatenate([panels[0], gap, panels[1]], 1)).save(out); print('wrote', out)
