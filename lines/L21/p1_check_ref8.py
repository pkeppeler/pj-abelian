"""L21 P1, second implementation: the same hypotheses and steps as p1_check.py, on the tiles of
analysis/referee_8/ref8_tiles.py (which shares no code with lines/L20/gtiles.py). Squares by lower-left corner,
vertices integer points. Only build() and the tile records are imported from ref8_tiles; all checks are written here.
Checks per circle with Q := T_1^+ cap T_1^- nonempty:
  rho T_1^+ = T_1^- (rho = rotation about cent T_0); Q, A = T_1^+ - Q, B = T_1^- - Q are pinch-free discs; rho Q = Q; the only overlap among the subtiles is Q;
  (E) every edge-neighbour of Q lies in T_1^+ cup T_1^-;
  the vertices of dQ touching both A and B (= the label-change vertices) are exactly 2 and form a rho-orbit;
  X := W cap foot(Q) lies within them; |X| recorded.
Usage: python3 p1_check_ref8.py K [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8"))
import ref8_tiles as R

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def at(v):   # squares (lower-left corners) at vertex v, cyclic
    return [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]

def conn(S):
    S = set(S)
    if not S: return False
    s0 = next(iter(S)); st = [s0]; seen = {s0}
    while st:
        a = st.pop()
        for e in N4:
            b = (a[0] + e[0], a[1] + e[1])
            if b in S and b not in seen: seen.add(b); st.append(b)
    return len(seen) == len(S)

def pf_disc(S):
    S = set(S)
    if not conn(S): return False
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)}
    if not conn(box - S): return False
    for v in R.foot(S):
        m = [q in S for q in at(v)]
        if m == [True, False, True, False] or m == [False, True, False, True]: return False
    return True

def main(K):
    quads, tiles, get = R.build(K)
    st = Counter(); fails = []
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]
        pcs = [(i, R.shift(get(P).S, sh)) for i, (P, sh, pt) in enumerate(T.subs) if sh is not None]
        if T.subs[0][1] is None or T.subs[1][1] is None: st["T_1 degenerate"] += 1; continue
        Tp = R.shift(get(T.subs[0][0]).S, T.subs[0][1]); Tm = R.shift(get(T.subs[1][0]).S, T.subs[1][1])
        p = T.cen2
        rho = lambda q: (p[0] - 1 - q[0], p[1] - 1 - q[1])
        if {rho(q) for q in Tp} != set(Tm): fails.append(("rho T_1^+ != T_1^-", C)); continue
        st["rho T_1^+ = T_1^- checked"] += 1
        Q = Tp & Tm
        cnt = Counter(q for i, S in pcs for q in S)
        if {q for q, n in cnt.items() if n > 1} != set(Q): fails.append(("overlap other than Q", C)); continue
        if not Q: st["no overlap"] += 1; continue
        if {rho(q) for q in Q} != set(Q): fails.append(("rho Q != Q", C)); continue
        A = Tp - Q; B = Tm - Q
        if not (pf_disc(Q) and pf_disc(A) and pf_disc(B)): fails.append(("Q, A, B pinch-free discs", C)); continue
        if any((q[0] + e[0], q[1] + e[1]) not in (Tp | Tm) for q in Q for e in N4): fails.append(("(E)", C)); continue
        inQ = R.inner(Q); bdQ = R.foot(Q) - inQ
        ch = {v for v in bdQ if any(s in A for s in at(v)) and any(s in B for s in at(v))}
        if len(ch) != 2: fails.append(("label changes != 2", C, len(ch))); continue
        a, b = sorted(ch)
        if (a[0] + b[0], a[1] + b[1]) != p: fails.append(("not a rho-orbit", C)); continue
        Z = R.inner(T.S); Fs = set()
        for i, S in pcs: Fs |= R.inner(S)
        X = (Z - Fs) & R.foot(Q)
        if not X <= ch: fails.append(("X not within the label-change vertices", C)); continue
        st[f"overlap: all checks pass, |X| = {len(X)}"] += 1
    out = [f"p1_check_ref8.py: {len(tiles)} circles with 1 < c <= {K} (analysis/referee_8/ref8_tiles.py tiles)"]
    for k, v in sorted(st.items()): out.append(f"  {k}: {v}")
    for k, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    smallest: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"p1_check_ref8_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 200))
