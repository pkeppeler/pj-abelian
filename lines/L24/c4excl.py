# L24 (EXCL) probe (LAP 14.5). For every Ford slot-2/3 piece A of a generic X with c4(X) > 0 and Y in {U, F, D}: inside
# each X-level pred piece (pred = the newer non-A parent), take its level-1 subtiles whose circle is NOT A and NOT Y
# (the copies of pred's own third parent W, the chain's X_{k-2}). Report:
#  - gap: L-infinity distance in squares between the W-copy's footprint and A's block (EXCL needs gap >= 2, i.e. no
#    W square edge- or corner-adjacent... we report the exact minimum, EXCL proper = no W square edge-adjacent to A);
#  - box margin: (L-inf distance from the W-copy's centroid to A's block) - (L-inf radius of T_W about its centroid),
#    i.e. how much room a centroid-box containment bound leaves;
#  - the radius ratio  L-inf radius of T_W / sqrt(c_W).
# Usage: python3 c4excl.py K (L21_DIR as for r1probe.py)
import sys, os, math
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from collections import Counter
from fractions import Fraction as Fr

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if C not in quads: return "?"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    st = Counter(); worst = {}; rat = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        if 2 * sum(p[0] for p in q.P) - q.C[0] <= 0: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        pcs = [p for p in W if p["pid"] == 0]
        for A in pcs:
            if ctype(A["C"]) != "F" or A["lab"][0] == 1: continue
            Ac = A["C"]
            Y, pred = sorted([p for p in q.P if p != Ac], key=lambda c: c[0])
            yt = ctype(Y)
            if yt not in ("U", "F", "D"): continue
            if ctype(pred) != "g": st[(yt, "pred explicit (chain start)")] += 1; continue
            xs = [s[0] for s in A["sq"]]; ys = [s[1] for s in A["sq"]]
            ax0, ax1, ay0, ay1 = min(xs), max(xs), min(ys), max(ys)
            for P in pcs:
                if P["C"] != pred: continue
                for Wc in [p for p in full_world(quads[pred], P["t"], P["al"], P["b"]) if p["depth"] == 1 and p["pid"] == 0]:
                    if Wc["C"] in (Ac, Y): continue
                    wt = ctype(Wc["C"])
                    gap = min(max(max(ax0 - s[0], s[0] - ax1, 0), max(ay0 - s[1], s[1] - ay1, 0)) for s in Wc["sq"])
                    st[(yt, "W-copy type", wt, "L-inf gap to A (squares)", gap if gap < 6 else ">=6")] += 1
                    # centroid box margin (doubled coordinates)
                    cx = Fr(sum(2 * s[0] + 1 for s in Wc["sq"]), 2 * len(Wc["sq"])); cy = Fr(sum(2 * s[1] + 1 for s in Wc["sq"]), 2 * len(Wc["sq"]))
                    rad = max(max(abs(Fr(2 * s[0] + 1, 2) - cx), abs(Fr(2 * s[1] + 1, 2) - cy)) for s in Wc["sq"]) + Fr(1, 2)
                    dA = max(max(ax0 - cx, cx - (ax1 + 1), 0), max(ay0 - cy, cy - (ay1 + 1), 0))
                    m = dA - rad
                    st[(yt, "box margin >= 1", m >= 1)] += 1
                    if m < 1: st[(yt, "box-margin failure: W type", wt, "margin", str(m), "c_W", Wc["C"][0])] += 1
                    if wt == "g": rat.append(float(rad) / math.sqrt(Wc["C"][0]))
                    # octagon test: W's hull {|x-cx|<=rinf, |y-cy|<=rinf, |x-cx|+|y-cy|<=r1} (exact radii of the square
                    # corners) vs A's 1-neighbourhood (block grown by 1 square): disjoint?
                    cs = [(Fr(s[0] + a), Fr(s[1] + b)) for s in Wc["sq"] for a in (0, 1) for b in (0, 1)]
                    rinf_x = max(abs(p[0] - cx) for p in cs); rinf_y = max(abs(p[1] - cy) for p in cs)
                    r1 = max(abs(p[0] - cx) + abs(p[1] - cy) for p in cs)
                    # A grown by 1: [ax0-1, ax1+2] x [ay0-1, ay1+2] (corner coordinates); octagon open-disjoint iff no
                    # point of the closed box lies strictly inside the octagon -> test the box point nearest in L1
                    bx = min(max(cx, ax0 - 1), ax1 + 2); by = min(max(cy, ay0 - 1), ay1 + 2)
                    dx, dy = abs(bx - cx), abs(by - cy)
                    sep = dx >= rinf_x or dy >= rinf_y or dx + dy >= r1
                    st[(yt, "octagon hull of W disjoint from A's open 1-neighbourhood", sep)] += 1
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    if rat: print("  L-inf radius / sqrt(c_W) for generic W: min %.3f max %.3f (n=%d)" % (min(rat), max(rat), len(rat)))

main()
