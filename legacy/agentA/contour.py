import json, numpy as np
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours
W = 7200; L = W + 1
d2 = np.load(f"d2_{W}.npz") if False else None
U = np.load(f"U_top_{W}.npy"); R, C = int(0.36*L), int(0.56*L)
U = U[:R+2, :C+2].astype(np.float64); P = np.pad(U, 1)
ab = ((P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2]) - (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1]))[:R, :C].astype(np.float32)
F = json.load(open("ford8_7200_q12.json"))
seam = np.array([[x["S"][1]*L - 1, x["S"][0]*L - 1] for x in F if -1 <= x["c"] <= 0])   # (row, col)
for sig in (4, 8, 16):
    sm = gaussian_filter(ab, sig)
    cs = [c for c in find_contours(sm, 0.0) if len(c) > 50]
    allp = np.vstack(cs); tot = sum(np.sum(np.hypot(*np.diff(c, axis=0).T)) for c in cs)
    dist = np.array([np.min(np.hypot(*(allp - s).T)) for s in seam])
    line = f"sigma={sig:2d}: {len(cs)} contours, total length {tot/L:.2f} L; seam points to nearest zero-contour: median {np.median(dist):.0f} cells, max {dist.max():.0f}"
    print(line)
    # chord angles along contours at several scales (arc-length sampled)
    for s in (8, 16, 32, 64, 128):
        ang, wts = [], []
        for c in cs:
            seg = np.hypot(*np.diff(c, axis=0).T); arc = np.concatenate([[0], np.cumsum(seg)])
            if arc[-1] < 2*s: continue
            grid = np.arange(0, arc[-1], s); pts = np.stack([np.interp(grid, arc, c[:, 0]), np.interp(grid, arc, c[:, 1])], 1)
            dv = np.diff(pts, axis=0); a = np.degrees(np.arctan2(dv[:, 0], dv[:, 1])) % 180
            ang.append(a)
        a = np.concatenate(ang)
        near45 = np.mean((np.abs(a-45) < 7.5) | (np.abs(a-135) < 7.5)); near0 = np.mean((a < 7.5) | (a > 172.5) | (np.abs(a-90) < 7.5))
        hist = np.histogram(a, bins=12, range=(0, 180))[0]/len(a)
        print(f"    chord {s:3d} cells: {len(a):5d} chords, within 7.5 deg of +-45: {near45:.2f} (uniform 0.17), of 0/90: {near0:.2f}; 15-deg histogram {np.round(hist,2)}")
print("fine histogram (5-degree bins, 0..180) of chord angles, weighted by chord count:")
for sig in (8, 16):
    sm = gaussian_filter(ab, sig); cs = [c for c in find_contours(sm, 0.0) if len(c) > 50]
    for s in (16, 64):
        ang = []
        for c in cs:
            seg = np.hypot(*np.diff(c, axis=0).T); arc = np.concatenate([[0], np.cumsum(seg)])
            if arc[-1] < 2*s: continue
            grid = np.arange(0, arc[-1], s); pts = np.stack([np.interp(grid, arc, c[:, 0]), np.interp(grid, arc, c[:, 1])], 1)
            dv = np.diff(pts, axis=0); ang.append(np.degrees(np.arctan2(dv[:, 0], dv[:, 1])) % 180)
        a = np.concatenate(ang); h = np.histogram(a, bins=36, range=(0, 180))[0]
        top = np.argsort(-h)[:4]
        print(f"  sigma {sig} chord {s}: peak bins {[f'{5*i}-{5*i+5}: {h[i]/len(a):.2f}' for i in top]};  median of angles in (0,90): {np.median(a[(a>0)&(a<90)]):.1f}, in (90,180): {np.median(a[(a>90)&(a<180)]):.1f}")
