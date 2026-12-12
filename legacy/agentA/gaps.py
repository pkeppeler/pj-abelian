import json, numpy as np
from fractions import Fraction as Fr
R = json.load(open("ford8_7200.json"))
pc = {}
for x in R:
    t = Fr(x["p"], x["q"]); q = x["q"]; c = float(t)
    A_P = np.array([[1+1/q**2, c], [c, 1.]]); A_Y = np.array([[1., c], [c, 1+1/q**2]])
    pc[t] = dict(P=(A_P, np.array(x["P"]["g"]), x["P"]["r"]), Y=(A_Y, np.array(x["Y"]["g"]), x["Y"]["r"]), S=np.array(x["S"]), small=min(x["cells"]) < 300)
def gap(p1, p2):
    A = p1[0]-p2[0]; g = p1[1]-p2[1]; r = p1[2]-p2[2]; z = np.linalg.solve(A, -g); return r + 0.5*g@z, z
ts = sorted(pc)
nb, non = [], []
for i, a in enumerate(ts):
    for b in ts[i+1:]:
        if a < -1 or b > 0: continue
        det = b.numerator*a.denominator - a.numerator*b.denominator
        D = float(b - a); sc = D*np.sum((pc[b]["S"]-pc[a]["S"])**2)
        for side in ("P", "Y"):
            gp, z = gap(pc[a][side], pc[b][side])
            # where is the critical point relative to the two seam points (distance in units of chord length)
            ch = np.linalg.norm(pc[b]["S"]-pc[a]["S"])
            rec = (a, b, side, gp, gp/sc, D, pc[a]["small"] or pc[b]["small"])
            (nb if det == 1 else non).append(rec)
nbv = np.array([abs(r[3]) for r in nb if not r[6]]); nonv = np.array([abs(r[3]) for r in non if not r[6]])
nbs = np.array([abs(r[4]) for r in nb if not r[6]]); nons = np.array([abs(r[4]) for r in non if not r[6]])
print(f"Farey neighbours ({len(nbv)} side-pairs): |gap| median {np.median(nbv):.1e}  90% {np.percentile(nbv,90):.1e}  max {nbv.max():.1e};  gap/(Delta|dS|^2) median {np.median(nbs):.1e} max {nbs.max():.1e}")
print(f"non-neighbours ({len(nonv)} side-pairs):   |gap| median {np.median(nonv):.1e}  10% {np.percentile(nonv,10):.1e}  min {nonv.min():.1e};  gap/(Delta|dS|^2) median {np.median(nons):.1e} min {nons.min():.1e}")
print("largest neighbour gaps:")
for r in sorted([r for r in nb if not r[6]], key=lambda r: -abs(r[3]))[:8]: print(f"   [{r[0]},{r[1]}] {r[2]} gap {r[3]:+.1e}  scaled {r[4]:+.1e}")
print("non-neighbour pairs with the smallest scaled gaps:")
for r in sorted([r for r in non if not r[6]], key=lambda r: abs(r[4]))[:6]: print(f"   [{r[0]},{r[1]}] {r[2]} gap {r[3]:+.1e}  scaled {r[4]:+.1e}")
