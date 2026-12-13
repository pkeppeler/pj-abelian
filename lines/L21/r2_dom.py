"""L21 R2: test the DOMINATION property behind the proof of Lap g_C <= 1 (lines/L21/R2_upper.md).

For a circle C with c > 1, g = g_C (integer odometer, from analysis/referee_10/ref10_web.py: ceil(q_A + b.x) + torus
toppling, located so that T_C sits at its canonical ref8 position). The level-1 pieces of the plane are the
non-degenerate subtiles of all tiles T_C + lambda. For a piece S (circle P, placed by shift t) the EXTENSION g~_S is
g_P(. - t) + (affine), the affine part fitted so that g~_S = g on foot(S) (the sec. 9 restriction says this is
possible; checked here). g_P is the toppled odometer of P (c_P > 1) or, for a unit circle P = (1, 1+2z),
g_U(x) = (1+r) x1(x1-1)/2 - r x2(x2-1)/2 + m x1 x2 (r = Re z, m = Im z; Lap g_U = 1 everywhere).
For a vertex x, P(x) = the pieces whose footprint contains x.
  D-some(x): some S in P(x) has g <= g~_S on the four neighbours of x.  Then Lap g(x) <= Lap g~_S(x) = Lap g_P(x - t).
  D-all(x):  every S in P(x) has that property  (equivalently g = min_{S in P(x)} g~_S on Nbar(x)).
Checked at every vertex of foot(T_C) (interior points and the web), for every circle with 1 < c <= K.
Also: Lap g <= 1 at every vertex checked (for c = 4, the base case, this is the direct check).
Usage: python3 r2_dom.py K [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_10"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8"))
import ref8_tiles as R8
import ref10_web as R10

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, b): return (a[0] - b[0], a[1] - b[1])

def unit_odo(P):
    w = P[1]; z = ((w[0] - 1) // 2, w[1] // 2); r, m = z
    return lambda x: (1 + r) * x[0] * (x[0] - 1) // 2 - r * x[1] * (x[1] - 1) // 2 + m * x[0] * x[1]

def main(K):
    quads, tiles, get = R8.build(K)
    order = sorted(tiles, key=lambda C: (C[0], C[1]))
    G = {}; st = Counter(); fails = []
    for C in order:
        T = tiles[C]; T.lap = R8.lap_pattern(T, get)
        fI = R8.inner(T.S); fT = R8.foot(T.S)
        g = R10.odometer(T, {x: (T.lap[x] if x in fI else 1) for x in fT})
        if g is None: fails.append(("no odometer", C)); continue
        G[C] = g
    def godo(P):
        return unit_odo(P) if P[0] == 1 else G[P]
    for C in order:
        if C not in G: continue
        T = tiles[C]; g = G[C]
        v10, v20, v30 = R8.lattice_of(T)
        lams = [(0, 0), v10, v20, v30, gs((0, 0), v10), gs((0, 0), v20), gs((0, 0), v30)]
        pieces = []
        for lam in lams:
            for (P, sh, pt) in T.subs:
                if sh is None: continue
                t = ga(sh, lam); S = R8.shift(get(P).S, t); V = R8.foot(S)
                gp = godo(P)
                # fit the affine part on foot(S)
                d = {y: g(y) - gp(gs(y, t)) for y in V}
                y0 = min(V); ex = ey = None; ok = True
                for y in V:
                    if ga(y, (1, 0)) in d:
                        e = d[ga(y, (1, 0))] - d[y]
                        if ex is None: ex = e
                        elif e != ex: ok = False
                    if ga(y, (0, 1)) in d:
                        e = d[ga(y, (0, 1))] - d[y]
                        if ey is None: ey = e
                        elif e != ey: ok = False
                if not ok: fails.append(("restriction not affine (sec. 9)", C, P)); continue
                d0 = d[y0]
                ext = (lambda y, gp=gp, t=t, d0=d0, ex=ex, ey=ey, y0=y0:
                       gp(gs(y, t)) + d0 + ex * (y[0] - y0[0]) + ey * (y[1] - y0[1]))
                pieces.append((V, ext, P, R8.inner(S)))
        fT = R8.foot(T.S); fI = R8.inner(T.S)
        for x in fT:
            Px = [p for p in pieces if x in p[0]]
            if any(x in p[3] for p in Px): st["x interior to a piece (trivial)"] += 1; continue
            where = "interior" if x in fI else "web"
            nb = [ga(x, e) for e in N4]
            good = [all(g(y) <= ext(y) for y in nb) for (V, ext, P, I) in Px]
            L = sum(g(y) for y in nb) - 4 * g(x)
            st[f"{where}: points"] += 1
            if L > 1: fails.append(("Lap g > 1 (!)", C, x))
            if not any(good):
                if C[0] <= 4: st[f"base case c = 4, {where}: D-some fails (handled directly; Lap = {L})"] += 1
                else: fails.append(("D-some fails", C, x, where, L)); st[f"{where}: D-some FAILS"] += 1
            elif not all(good): st[f"{where}: D-some holds, D-all fails"] += 1
            else: st[f"{where}: D-all holds"] += 1
    out = [f"r2_dom.py: {len(order)} circles with 1 < c <= {K}"]
    for k, v in sorted(st.items()): out.append(f"  {k}: {v}")
    for k, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"r2_dom_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 100))
