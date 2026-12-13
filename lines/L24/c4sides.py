# L24 (B-F, c4 > 0): for EVERY Ford level-1 piece A in slot 2/3 of a generic X with c4(X) > 0 (not only those at a
# junction), walk each of A's four sides (A is a q x q block) and record the owners of the outside squares along the
# side: X-level pieces (pid == 0 of X's full world; 'out' if the square is not in T_X; 'ovl' if > 1 owner).
# Line-facing sides: those whose outward neighbour in A's world is the line translate (axis vector of length q).
# Report per side kind: number of owner changes at interior vertices of the side between two X-pieces (each such
# change with both squares in T_X is a k = 3 junction of X's web with A the two-square owner).
# (B-F) predicts: no such change on a non-line side. Usage: python3 c4sides.py K (L21_DIR as for r1probe.py)
import sys, os, math
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from collections import Counter

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if C not in quads: return "?"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        TX = set(q.sq)
        def own(s):
            if s not in TX: return "out"
            o = [i for i in subs if s in W[i]["sq"]]
            return o[0] if len(o) == 1 else "ovl"
        for Ai in subs:
            A = W[Ai]
            if ctype(A["C"]) != "F" or A["lab"][0] == 1: continue
            Ac = A["C"]; qq = math.isqrt(Ac[0])
            xs = [s[0] for s in A["sq"]]; ys = [s[1] for s in A["sq"]]
            x0, y0 = min(xs), min(ys)
            if len(A["sq"]) != qq * qq or max(xs) - x0 != qq - 1: st[("A not a q-block",)] += 1; continue
            WA = full_world(quads[Ac], A["t"], A["al"], A["b"])
            trA = {gs(p["t"], A["t"]) for p in WA if p["depth"] == 0} - {(0, 0)}
            line = {v for v in trA if (abs(v[0]), abs(v[1])) in ((qq, 0), (0, qq))}
            st[("Ford slot-2/3 pieces A",)] += 1
            others = [p for p in q.P if p != Ac]
            Y, pred = sorted(others, key=lambda c: c[0])
            role = lambda o: o if isinstance(o, str) else ("Y" if W[o]["C"] == Y else ("pred" if W[o]["C"] == pred else "?"))
            # orientation: A's world vectors in units of q, line first
            sidekinds = []
            # sides: outward normal n, outside squares along the side in order
            sides = {(1, 0): [(x0 + qq, y0 + i) for i in range(qq)], (-1, 0): [(x0 - 1, y0 + i) for i in range(qq)],
                     (0, 1): [(x0 + i, y0 + qq) for i in range(qq)], (0, -1): [(x0 + i, y0 - 1) for i in range(qq)]}
            for n, sqs in sides.items():
                kind = "line-facing" if (n[0] * qq, n[1] * qq) in line else "non-line"
                seq = [own(s) for s in sqs]
                ch = sum(1 for a, b in zip(seq, seq[1:]) if a != b and a not in ("out", "ovl") and b not in ("out", "ovl"))
                st[(kind, "X-piece changes at interior side vertices", ch)] += 1
                st[(kind, "owner roles along side", tuple(sorted({role(o) for o in seq})), "Y type", ctype(Y))] += 1
                sidekinds.append((kind, tuple(sorted({role(o) for o in seq}))))
            st[("side pattern of A (sorted)", tuple(sorted(sidekinds)))] += 1
    for k, v in sorted(st.items(), key=str): print(" ", k, v)

main()
