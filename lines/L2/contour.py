"""Task 1a: P/Y boundary as the zero contour of smoothed (dxx - dyy) (agentA's construction), chord-angle statistics at chord lengths
given in units of L, at W = 4800 and 7200 (same physical scales). Restricted to the seam region c in [-1, 0]: xi in [0.19, 0.52], eta in [0.12, 0.26]."""
import json, numpy as np
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours
out = {}
for W in (4800, 7200):
    L = W+1; U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy")
    r0, r1, c0, c1 = int(0.12*L), int(0.26*L), int(0.19*L), int(0.52*L)
    P = np.pad(U, 1)
    ab = ((P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2]) - (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1]))[r0:r1, c0:c1].astype(np.float32)
    for sigL in (0.001, 0.002, 0.004):          # smoothing in units of L
        sm = gaussian_filter(ab, sigL*L); cs = [c for c in find_contours(sm, 0.0) if len(c) > 30]
        tot = sum(np.sum(np.hypot(*np.diff(c, axis=0).T)) for c in cs)/L
        line = []
        for sL in (0.002, 0.004, 0.008, 0.016, 0.032):
            s = sL*L; ang = []; wt = []
            for c in cs:
                seg = np.hypot(*np.diff(c, axis=0).T); arc = np.concatenate([[0], np.cumsum(seg)])
                if arc[-1] < 2*s: continue
                g = np.arange(0, arc[-1], s); pts = np.stack([np.interp(g, arc, c[:, 0]), np.interp(g, arc, c[:, 1])], 1)
                dv = np.diff(pts, axis=0); ang.append(np.degrees(np.arctan2(dv[:, 0], dv[:, 1])) % 180)
            if not ang: line.append((sL, None, None, 0)); continue
            a = np.concatenate(ang)
            n45 = float(np.mean((np.abs(a-45) < 7.5) | (np.abs(a-135) < 7.5))); n0 = float(np.mean((a < 7.5) | (a > 172.5) | (np.abs(a-90) < 7.5)))
            line.append((sL, n45, n0, len(a)))
        out[f"{W}_{sigL}"] = dict(total_length_L=tot, ncont=len(cs), chords=line)
        print(f"W={W} smooth {sigL}L: {len(cs)} contours, length {tot:.3f} L | " + "  ".join(f"s={x[0]}L: 45:{x[1]:.2f} 0/90:{x[2]:.2f} (n={x[3]})" if x[1] is not None else f"s={x[0]}L: -" for x in line), flush=True)
json.dump(out, open("data/contour_stats.json", "w"), indent=1)
print("uniform angle distribution: 0.167 in each class")
