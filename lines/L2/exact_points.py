"""Build seam_points_exact.json (W=7200, q<=8, exact-contact pairing) and recheck thin intervals (span 20-85 cells) old vs exact."""
import json, numpy as np
from fractions import Fraction as Fr
import baseline as B
from test3 import load, interval, X, Y, neighbours
R = json.load(open("data/seam_W7200_exact.json")); L = R["L"]
old = load("data/seam_W7200.json"); new = load("data/seam_W7200_exact.json")
pts = []
for r in R["rows"]:
    c = Fr(r["p"], r["q"]); So = old[c]["S"] if c in old else None
    pts.append(dict(c=str(c), q=r["q"], S=r["S"], w=r["w"], rho=r["rho"], gapL2=r["gapL2"],
                    pairing=f"exact contact (|gap| min); P sub-piece rank {r['rankP']} ({r['cells'][0]} cells), Y rank {r['rankY']} ({r['cells'][1]} cells) among >= max(100,3q^2+20)-cell sub-pieces",
                    contact_multiplicity=r["nexact"], n_candidate_pairs=r["npairs"],
                    shift_from_old_cells=None if So is None else float(np.abs(np.array(r["S"])-So).max()*L)))
json.dump(dict(W=7200, note="Seam points from exactly touching P/Y sub-piece pairs (|gap|*L^2 < 1e-3). contact_multiplicity = number of exactly touching pairs found; >1 means the point is ambiguous at the lattice scale. shift_from_old_cells = max-coordinate shift vs seam_points.json (largest-component pairing), in cells.", points=pts), open("seam_points_exact.json", "w"), indent=1)
sh = [p["shift_from_old_cells"] for p in pts if p["shift_from_old_cells"] is not None]
print(f"{len(pts)} points; multiplicity >1: {[p['c'] for p in pts if p['contact_multiplicity']>1]}; shift vs old (cells): median {np.median(sh):.1f}, max {max(sh):.1f}; shifted >=1 cell: {sum(s>=0.99 for s in sh)}/{len(sh)}")
for p in pts: print(f"  {p['c']:>6} S ({p['S'][0]:.6f},{p['S'][1]:.6f}) mult {p['contact_multiplicity']} shift {p['shift_from_old_cells']}")
print("\nThin intervals (coordinate span 20-85 cells at 7200), theta old pairing / exact pairing / model:")
for a, b in sorted(neighbours(sorted(new)), key=lambda t: t[0]):
    for nm, f, s in (("X", X, 1), ("Y", Y, -1)):
        span = abs(f(new[b]["S"]-new[a]["S"]))*L
        if not 20 <= span <= 85: continue
        r = b.denominator/a.denominator; th = []
        for d in (old, new):
            if a in d and b in d:
                m, _ = interval(d, a, b); th.append((f(m)-f(d[a]["S"]))/f(d[b]["S"]-d[a]["S"]))
            else: th.append(np.nan)
        flag = "  OUTSIDE [0,1]" if not (0 <= th[1] <= 1) else ""
        print(f"  [{str(a):>5},{str(b):>5}] {nm} span {span:5.1f}: {th[0]:+.3f} / {th[1]:+.3f} / {B.theta(r, s):.3f}{flag}")
