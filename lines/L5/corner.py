"""Pillar corner from piece vertices, for every pillar-regime identity in the given dirs.
Cell units: X = x + 1 (distance from the left sink line), Y = y + 1. W1 = W + 1, H1 = H + 1.
XL = vertex of P0L - Q0, YT = vertex of Y0T - Q0. Also the pins (P0L at the left-wall midpoint, Y0T at the
top-wall midpoint) and tangencies, as U-unit residuals.
Laws tested:  (XL + YT) / (W1 + H1) = x0 (const)   and   XL^2 - YT^2 = (H1^2 - W1^2)/4 (wall law at c = 0)."""
import sys, os, glob, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pieces import *

rows = []
files = []
for d in sys.argv[2:]:
    files += glob.glob(f"{d}/w*_h*.raw")
seen = set()
for f in sorted(files, key=lambda f: tuple(map(int, re.search(r"w(\d+)_h(\d+)", f).groups()))):
    W, H = map(int, re.search(r"w(\d+)_h(\d+)", os.path.basename(f)).groups())
    if (W, H) in seen or H < W: continue
    seen.add((W, H))
    a = load(f, W, H)
    if a[H // 2, W // 2] != 2 or np.all(a[H // 2] == 2): continue
    try:
        o = centre_pieces(W, H, f)
    except Exception as e:
        print(W, H, "fail", e); continue
    s = W + 1.0
    W1, H1 = W + 1, H + 1
    XL = -(o['P0L']['coef'][0] + 0.5) * s
    YT = -(o['Y0T']['coef'][1] + H1 / (2 * s)) * s
    XR = (o['P0R']['coef'][0] + 0.5) * s + W1  # vertex of P0R - Q0 measured from left
    YB = (o['Y0B']['coef'][1] + H1 / (2 * s)) * s + H1
    lo, hi, t, b = o['box']
    r = dict(W=W, H=H, XL=XL, YT=YT, XR=XR, YB=YB, box=[lo, hi, t, b], x0=(XL + YT) / (W1 + H1),
             wall=(XL ** 2 - YT ** 2) - (H1 ** 2 - W1 ** 2) / 4, res=max(o[k]['res'] for k in ['Q0', 'P0L', 'Y0T']))
    rows.append(r)
    print(f"{W} {H} rho={H/W:.4f} XL={XL:.1f} YT={YT:.1f} XR'={W1-XR:.1f} YB'={H1-YB:.1f} box={lo+1},{t+1} x0={r['x0']:.6f} wall={r['wall']:.1f} (XL units: {r['wall']/(2*XL):.2f})", flush=True)
json.dump(rows, open(sys.argv[1], "w"), indent=1)
