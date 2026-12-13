# L24 (B-F, c4 > 0), invariant (I_k) along WHOLE sides (LAP 14.4 (ii)). For every Ford level-1 piece A in slot 2/3 of a
# generic X with c4(X) > 0: for every square s of T_X \ A that is edge-adjacent to A (outside squares along A's 4 sides,
# corners excluded), descend from the X-level piece owning s through level-1 subtiles (full_world of the piece) while
# the tile is generic, until the tile owning s is explicit (unit / Ford / Diamond). Record the terminal tile's circle
# relative to A and Y (= A, = Y, a parent of Y, a parent of A, other explicit), its depth below X, and failures
# (no unique owner). Per Y type. Usage: python3 c4ik.py K (L21_DIR as for r1probe.py)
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
    WC = {}
    def subs_of(P):
        key = (P["C"], P["t"], P["al"], P["b"])
        if key not in WC:
            W_ = full_world(quads[P["C"]], P["t"], P["al"], P["b"])
            WC[key] = [p for p in W_ if p["depth"] == 1 and p["pid"] == 0]
        return WC[key]
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        pcs = [p for p in W if p["pid"] == 0]
        TX = set(q.sq)
        for A in pcs:
            if ctype(A["C"]) != "F" or A["lab"][0] == 1: continue
            Ac = A["C"]
            others = [p for p in q.P if p != Ac]
            Y, pred = sorted(others, key=lambda c: c[0])
            yt = ctype(Y)
            Yp = set(quads[Y].P) if Y in quads else set()
            Ap = set(quads[Ac].P)
            SA = set(A["sq"])
            adj = {ga(s, d) for s in SA for d in N4} - SA
            for s in adj:
                if s not in TX:
                    # ring square outside T_X: find X's world translate holding it, then its level-1 piece
                    rts = [p for p in W if p["depth"] == 0 and s in p["sq"]]
                    if len(rts) != 1: st[(yt, "OUT square: world-translate owner count", len(rts))] += 1; continue
                    R = rts[0]
                    o = [p for p in W if p["depth"] == 1 and p["pid"] == W.index(R) and s in p["sq"]]
                    tag = "OUT (in X+lambda)"
                else:
                    o = [p for p in pcs if s in p["sq"]]; tag = "IN T_X"
                if len(o) != 1: st[(yt, tag, "level-1 owner count", len(o))] += 1; continue
                P = o[0]; depth = 1
                while ctype(P["C"]) == "g":
                    o2 = [p for p in subs_of(P) if s in p["sq"]]
                    if len(o2) != 1: P = None; break
                    P = o2[0]; depth += 1
                if P is None: st[(yt, "descent: no unique subtile owner")] += 1; continue
                C_ = P["C"]
                rel = "A" if C_ == Ac else ("pred (explicit)" if C_ == pred else "Y" if C_ == Y else ("parent of Y" if C_ in Yp else ("parent of A" if C_ in Ap else "other " + ctype(C_))))
                st[(yt, tag, "terminal explicit tile", rel)] += 1
                st[(yt, tag, "depth below X", depth)] += 1
                if rel.startswith("other") and len(ex) < 8: ex.append((q.C, Ac, Y, s, C_, depth))
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    for e in ex: print("  other:", e)

main()
