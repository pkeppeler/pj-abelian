"""README figure: successive zooms into the top-left corner of a sandpile identity, each by 1/lambda,
lambda = tau^2/(tau^2+tau+1), tau the real root of 2t^3 - t^2 - 3t - 2 (the corner constant, about 0.5200).
Frame k shows the corner square of side s_k = S0 * lambda^k cells, scaled to PIX pixels: area-averaged in the README
palette while s_k >= PIX, nearest-neighbour (cells visible) below that.
Usage: python3 render_zoom.py QFILE W H OUT.png PIX S0 NFRAMES COLS"""
import sys, os, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, ROOT)
from sandpile.core import load
from PIL import Image, ImageDraw, ImageFont
qf, W, H, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
PIX, S0, NF, COLS = (int(a) for a in sys.argv[5:9])
tau = max(r.real for r in np.roots([2, -1, -3, -2]) if abs(r.imag) < 1e-12)
lam = tau * tau / (tau * tau + tau + 1)
Wq, Hq = (W + 1) // 2, (H + 1) // 2
q = load(qf, Wq, Hq)                     # top-left quarter; q[0, 0] is the grid corner
PAL = np.array([[46, 38, 88], [201, 88, 50], [31, 158, 117], [249, 237, 219]], float)  # as render_hero.py
LAB = 28; GAP = 8; BG = (255, 255, 255)
try: font = ImageFont.load_default(size=16)
except TypeError: font = ImageFont.load_default()
rows = (NF + COLS - 1) // COLS
canvas = Image.new('RGB', (COLS * PIX + (COLS - 1) * GAP, rows * (PIX + LAB) + (rows - 1) * GAP), BG)
dr = ImageDraw.Draw(canvas)
for k in range(NF):
    s = int(round(S0 * lam ** k)); assert s <= min(Wq, Hq), (s, Wq, Hq)
    win = q[:s, :s]
    if s >= PIX:
        frac = [np.asarray(Image.fromarray(((win == v) * 255).astype(np.uint8)).resize((PIX, PIX), Image.BOX), float) / 255 for v in range(4)]
        img = sum(f[..., None] * PAL[v] for v, f in enumerate(frac))
    else:
        img = PAL[np.asarray(Image.fromarray(win).resize((PIX, PIX), Image.NEAREST))]
    x0, y0 = (k % COLS) * (PIX + GAP), (k // COLS) * (PIX + LAB + GAP)
    canvas.paste(Image.fromarray(np.clip(np.rint(img), 0, 255).astype(np.uint8)), (x0, y0))
    dr.text((x0 + 2, y0 + PIX + 5), ('x%.1f' if lam ** -k < 100 else 'x%.0f') % lam ** -k + '  (%d cells)' % s if k else 'corner, %d cells' % s, fill=(40, 40, 40), font=font)
    print('frame', k, 'side', s, 'zoom %.2f' % lam ** -k)
canvas.save(out); print('wrote', out, canvas.size, 'lambda %.10f' % lam)
