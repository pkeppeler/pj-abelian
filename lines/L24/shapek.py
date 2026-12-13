# L24 LAP 14.8 probe (OCT): is "radius <= kappa sqrt(c)" inductive under Def. 7.1 with exact offsets?
# For every generic C <= K: the six level-1 pieces P of T_C (full_world pid == 0) with exact centroid offsets
# o_P = cent(T_P placed) - cent(T_C) (doubled centroids, exact). Induction R(C) <= max_P (|o_P| + R(P)) closes with
# R = kappa sqrt(c) iff kappa >= kappa_req(C) := max_P |o_P| / (sqrt(c) - sqrt(c_P)) for every C (norm = L-inf; also
# L1). Report: sup kappa_req (where it is attained, trend in c), the true radius/sqrt(c) (L-inf and L1, about the
# centroid, square corners), and the base-case ratios (units, Ford, Diamond). Also the one-level-sharper bound
# R(C) <= max_P (|o_P| + R_true(P)) / sqrt(c) to see how much the triangle inequality alone loses.
# Usage: python3 shapek.py K (L21_DIR as for r1probe.py)
import sys, os, math
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from collections import Counter
from fractions import Fraction as Fr

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def radii(sq, D):      # true L-inf and L1 radius of the square set about doubled centroid D (corner points)
        cx, cy = Fr(D[0], 2), Fr(D[1], 2)
        ri = r1 = 0
        for (x, y) in sq:
            for a in (0, 1):
                for b in (0, 1):
                    dx, dy = abs(x + a - cx), abs(y + b - cy)
                    ri = max(ri, dx, dy); r1 = max(r1, dx + dy)
        return ri, r1
    RT = {}
    def rtrue(C):
        if C not in RT:
            P = get(C) if C[0] <= 1 else quads[C]
            RT[C] = radii(P.sq, P.D)
        return RT[C]
    st = Counter(); rows = []
    base = Counter()
    for C, q in sorted(quads.items()):
        if C[0] <= 1: continue
        ri, r1 = rtrue(C); sc = math.sqrt(C[0])
        kind = "g" if not fd.get(C, False) else ("F" if any(p[0] == 0 for p in q.P) else "D")
        if kind != "g":
            base[(kind, "max Linf r/sqrt c")] = max(base[(kind, "max Linf r/sqrt c")], float(ri) / sc)
            base[(kind, "max L1 r/sqrt c")] = max(base[(kind, "max L1 r/sqrt c")], float(r1) / sc)
            continue
        W = full_world(q, (0, 0), (0, 0), 0)
        kreq_i = kreq_1 = 0.0; sharp_i = sharp_1 = 0.0
        for p in W:
            if p["pid"] != 0: continue
            Cp = p["C"]
            if Cp[0] == 0: continue
            Pq = get(Cp) if Cp[0] <= 1 else quads[Cp]
            Dp = (Pq.D[0] + 2 * p["t"][0], Pq.D[1] + 2 * p["t"][1])
            o = (Fr(Dp[0] - q.D[0], 2), Fr(Dp[1] - q.D[1], 2))
            oi, o1 = float(max(abs(o[0]), abs(o[1]))), float(abs(o[0]) + abs(o[1]))
            sp = math.sqrt(Cp[0])
            kreq_i = max(kreq_i, oi / (sc - sp)); kreq_1 = max(kreq_1, o1 / (sc - sp))
            pri, pr1 = rtrue(Cp)
            sharp_i = max(sharp_i, oi + float(pri)); sharp_1 = max(sharp_1, o1 + float(pr1))
        rows.append((C[0], kreq_i, kreq_1, float(ri) / sc, float(r1) / sc, sharp_i / sc, sharp_1 / sc, C))
    def band(c): return "c<=100" if c <= 100 else ("100<c<=300" if c <= 300 else "300<c<=%d" % K)
    agg = {}
    for c, ki, k1, ti, t1, si, s1, C in rows:
        b = band(c); a = agg.setdefault(b, [0, 0, 0, 1e9, 0, 0, 1e9, 0, 0, 0])
        a[0] += 1; a[1] = max(a[1], ki); a[2] = max(a[2], k1)
        a[3] = min(a[3], ti); a[4] = max(a[4], ti); a[5] = max(a[5], t1); a[6] = min(a[6], t1)
        a[7] = max(a[7], si); a[8] = max(a[8], s1); a[9] = max(a[9], si / ti if ti else 0)
    print("generic circles:", len(rows))
    for b in sorted(agg):
        a = agg[b]
        print("  %-14s n=%4d  kappa_req Linf max %.3f  L1 max %.3f | true Linf r/sqrt c in [%.3f, %.3f]  true L1 r/sqrt c in [%.3f, %.3f] | one-level bound / sqrt c: Linf max %.3f L1 max %.3f (worst ratio to true Linf %.3f)"
              % (b, a[0], a[1], a[2], a[3], a[4], a[6], a[5], a[7], a[8], a[9]))
    top = sorted(rows, key=lambda r: -r[1])[:8]
    print("  largest kappa_req (Linf):", [(r[7], round(r[1], 3)) for r in top])
    for k in sorted(base, key=str): print("  base", k, round(base[k], 4))
    # verdict
    kI = max(r[1] for r in rows); tI = max(r[3] for r in rows)
    print("  sup kappa_req(Linf) = %.3f vs sup true Linf r/sqrt c = %.3f" % (kI, tI))

main()
