# L24 route (b) for (B-F, c4 > 0), symbolic part. Ford T4 instances under all rotations, by L23's ratio-cell method
# (annals_fordbase.py at 8870f90, imported read-only from L23_DIR: forms, tile_at, V0, cells, concrete).
# Canonical Ford frame (L23 11.14): F = [0,q)^2, v10 = (-q1,q), v20 = (-q2,-q), v30 = (q,0); frame type sigma = +1
# (v_0i = i v_i0) or -1 (v_0i = -i v_i0). A T4 instance at rotation t: members
#   F,  F + r^t V0[i],  T_i placed with centroid cent(F) + r^t (V0[i] + V0i[i]) / 2,   r = sigma * i,
# exactly annals_succ.instance's T4 pattern read in the canonical frame (an orientation-reversing frame map turns
# multiplication by i into -i). For every (sigma, i in 1..3, t in 0..3) and every ratio cell of THIS configuration's
# forms (exact breakpoints; homogeneous forms, so the order type is constant on a cell):
#   - is it a T4 triple (pairwise EDGE-touching, unique common footprint vertex x)?
#   - which member owns two of the four squares at x; is x a non-corner point of a side of that member, and is the side
#     line-facing (outward normal +-(1,0)) or not?
# T5 instances (F, P_i tile at r^t (v_i0+v_0i)/2, P_j tile at r^t (v_j0-v_0j)/2) are included.
# Claim tested: x is on a line-facing side of the F-copy owning two squares <=> (T4 and t odd) or (T5 and t even).
# Usage: python3 fordt4s.py   (L23_DIR = lines/L23 at 8870f90)
import sys, os, itertools
sys.argv = [sys.argv[0], "4"]
sys.path.insert(0, os.environ["L23_DIR"])
import annals_fordbase as FB
from fractions import Fraction as Fr
from collections import Counter

def rotf(v, n, sigma):
    for _ in range(n):
        v = FB.vi(v) if sigma > 0 else FB.vneg(FB.vi(v))
    return v

def configs():
    for sigma in (1, -1):
        V0i = {k: (FB.vi(v) if sigma > 0 else FB.vneg(FB.vi(v))) for k, v in FB.V0.items()}
        for i in (1, 2, 3):
            for t in range(4):
                O = {"F": [FB.F], "Fcopy": FB.shiftU([FB.F], rotf(FB.V0[i], t, sigma)),
                     "tile": FB.tile_at(i, FB.vadd(FB.CENT, FB.vsc(Fr(1, 2), rotf(FB.vadd(FB.V0[i], V0i[i]), t, sigma))))}
                yield sigma, ("T4", i), t, O
            for j in (1, 2, 3):
                if j == i: continue
                for t in range(4):
                    # T5 pattern of annals_succ.instance: Y = P_i tile at r^t (v_i0 + v_0i)/2, Z = P_j tile at r^t (v_j0 - v_0j)/2
                    O = {"F": [FB.F],
                         "tile": FB.tile_at(i, FB.vadd(FB.CENT, FB.vsc(Fr(1, 2), rotf(FB.vadd(FB.V0[i], V0i[i]), t, sigma)))),
                         "tile2": FB.tile_at(j, FB.vadd(FB.CENT, FB.vsc(Fr(1, 2), rotf(FB.vadd(FB.V0[j], FB.vneg(V0i[j])), t, sigma))))}
                    yield sigma, ("T5", i, j), t, O

def classify(O, Q1, Q2):
    C = {n: FB.concrete(U, Q1, Q2) for n, U in O.items()}
    mem = list(O)
    if not FB.tripleE(*(C[n] for n in mem)): return "not a triple"
    (x,) = tuple(FB.foot(C[mem[0]])[0] & FB.foot(C[mem[1]])[0] & FB.foot(C[mem[2]])[0])
    sq4 = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    cnt = {n: sum(s in C[n][0] for s in sq4) for n in mem}
    two = [n for n, c in cnt.items() if c == 2]
    if len(two) != 1 or two[0].startswith("tile"): return "no F-copy two-square member"
    S = C[two[0]][0]; xs_ = [a for a, b in S]; ys_ = [b for a, b in S]
    x0, x1, y0, y1 = min(xs_), max(xs_) + 1, min(ys_), max(ys_) + 1
    if x[0] in (x0, x1) and y0 < x[1] < y1: return "line"
    if x[1] in (y0, y1) and x0 < x[0] < x1: return "nonline"
    return "corner"

def main():
    st = Counter(); bad = []
    # CONTROL (independent of the cell machinery): 60 integer points q1 > q2 >= 1 (scaled by 2 for half-integers)
    import random
    random.seed(1)
    pts = [(2 * a, 2 * b) for a, b in [(random.randint(2, 40), 0) for _ in range(60)] for b in [random.randint(1, a // 2 + 1)] if a > b] if False else []
    while len(pts) < 60:
        a = random.randint(2, 60); b = random.randint(1, a - 1); pts.append((2 * a, 2 * b))
    ctl_bad = 0; ctl_n = 0; mut_hits = 0
    for sigma, i, t, O in configs():
        seen = set()
        for Q1, Q2 in pts:
            try: c = classify(O, Q1, Q2)
            except AssertionError: continue
            seen.add(c)
            if c in ("line", "nonline"):
                ctl_n += 1
                want_odd = (i[0] == "T4")
                if (c == "line") != ((t % 2 == 1) == want_odd): ctl_bad += 1
                if (c == "line") != ((t % 2 == 0) == want_odd): mut_hits += 1      # MUTANT: parities swapped
        st[("CONTROL random points: classes seen for", sigma, i, t, tuple(sorted(seen)))] += 1
    st[("CONTROL random points: claim violations", ctl_bad, "of", ctl_n)] += 1
    st[("MUTANT (parities swapped) violations (must be > 0)", mut_hits)] += 1
    GATES = [ctl_n > 0 and ctl_bad == 0, mut_hits > 0]
    for sigma, i, t, O in configs():
        xs, ys = FB.forms(O)
        bps, reps = FB.cells(xs, ys)
        for name, r, q1, q2 in reps:
            # scale so that every form is integral at the representative (half-integral centroids)
            C = None
            for k in (1, 2, 4):
                try:
                    C = {n: FB.concrete(U, q1 * k, q2 * k) for n, U in O.items()}; Q1, Q2 = q1 * k, q2 * k; break
                except AssertionError:
                    continue
            if C is None: st[("evaluation failed",)] += 1; continue
            q = Q1 + Q2
            mem = list(O)
            ok = FB.tripleE(*(C[n] for n in mem))
            if not ok:
                st[("sigma", sigma, "i", i, "t", t, "NOT a T4 triple in cell")] += 1; continue
            (x,) = tuple(FB.foot(C[mem[0]])[0] & FB.foot(C[mem[1]])[0] & FB.foot(C[mem[2]])[0])
            sq4 = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            cnt = {n: sum(s in C[n][0] for s in sq4) for n in mem}
            two = [n for n, c in cnt.items() if c == 2]
            if len(two) != 1 or two[0].startswith("tile"):
                st[("sigma", sigma, "i", i, "t", t, "two-square member", tuple(two), "counts", tuple(sorted(cnt.items())))] += 1
                continue
            S = C[two[0]][0]
            xs_ = [a for a, b in S]; ys_ = [b for a, b in S]
            x0, x1, y0, y1 = min(xs_), max(xs_) + 1, min(ys_), max(ys_) + 1
            if x[0] in (x0, x1) and y0 < x[1] < y1: side = "line-facing (vertical side)"
            elif x[1] in (y0, y1) and x0 < x[0] < x1: side = "NON-line (horizontal side)"
            else: side = "corner/other"
            st[("sigma", sigma, i[0], "t parity", "odd" if t % 2 else "even", "side of the two-square F-copy", side)] += 1
            want_odd = (i[0] == "T4")          # T4: line-facing iff t odd;  T5: iff t even (data: T5 terminals have even s)
            claim = (side.startswith("line")) == ((t % 2 == 1) == want_odd)
            st[("CLAIM (T4: line-facing <=> t odd; T5: line-facing <=> t even)", claim)] += 1
            if not claim and len(bad) < 10: bad.append((sigma, i, t, name, x, side))
        st[("configurations (sigma, i, t)",)] += 1
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    for b in bad: print("  counterexample", b)
    nonvac = st[("CLAIM (T4: line-facing <=> t odd; T5: line-facing <=> t even)", True)] > 0
    print("  GATES: control clean & non-vacuous, mutant detected:", GATES, "; cell claim non-vacuous:", nonvac)
    print("RESULT", "PASS" if not bad and nonvac and all(GATES) else "FAIL")

main()
