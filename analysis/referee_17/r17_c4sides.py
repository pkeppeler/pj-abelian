"""R17: independent side table for L24 LAP 14.3 (3630ece), on L23's builder (annals_odo), no L21/L24/L27 code.
For every generic X (no line parent, <= 1 unit parent) with c4(X) = 2(c1+c2+c3) - c0 > 0, c0 <= K, and every level-1
piece A of X in slot 2 or 3 whose circle is Ford (A's quadruple has a line parent; A is then a q x q block):
  sides: the 4 sides of A's bounding square; a side is LINE-FACING if its outward normal is parallel to A's line
         vector v(L, C_A) (axis-parallel, length q), else NON-LINE;
  for each side, the owner sequence of the q outside squares along it: set of X level-1 pieces owning the square
         (overlap kept), or 'out' (not in T_X);
  CHANGE at an interior vertex of a side: two consecutive outside squares owned by two different SINGLE pieces;
         also counted: consecutive squares with different owner sets involving an overlap square ('overlap change'),
         and "side meets >= 2 distinct pieces" (L24's (S)) separately from CHANGE ((S'));
  junctions (own definition, as L21's base): vertices x with all 4 squares single-owned by level-1 pieces, 3 distinct
         owners, A owning 2; compared BY IDENTITY of points with the set of CHANGE vertices on A's sides.
  roles: X's parents other than C_A: Y = the one with smaller curvature (older), pred = the larger (newer).
Usage: python3 r17_c4sides.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2]); K = int(sys.argv[1]); sys.argv = sys.argv[:1]
from collections import Counter
import annals_odo as AO
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter(); bad = []
def sq4(v): return [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]
for q in sorted(quads.values(), key=lambda q: q.C):
    if any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) > 1: continue
    if 2 * sum(p[0] for p in q.P) - q.C[0] <= 0: continue
    own = {}; pcs = {}
    for u in q.subs:
        if u["deg"]: continue
        pcs[u["lab"]] = u
        for s in u["sq"]: own.setdefault(s, set()).add(u["lab"])
    # own junction set: (vertex, two-square owner)
    junc = set()
    xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]
    for vx in range(min(xs), max(xs) + 2):
        for vy in range(min(ys), max(ys) + 2):
            S4 = sq4((vx, vy))
            if not all(s in own and len(own[s]) == 1 for s in S4): continue
            ow = [next(iter(own[s])) for s in S4]
            if len(set(ow)) != 3: continue
            for A in set(ow):
                if ow.count(A) == 2: junc.add(((vx, vy), A))
    others = {m: p for m, p in enumerate(q.P)}
    for lab, u in pcs.items():
        if lab[0] not in (2, 3): continue
        CA = u["C"]; QA = quads.get(CA)
        if QA is None or not any(p[0] == 0 for p in QA.P): continue          # A must be Ford (c >= 4)
        st["Ford slot-2/3 piece A"] += 1
        rest = [p for m, p in enumerate(q.P) if m != lab[0] - 1]
        Y, pred = sorted(rest, key=lambda p: p[0])
        role = lambda L_: "A" if pcs[L_]["C"] == CA else ("Y" if pcs[L_]["C"] == Y else ("pred" if pcs[L_]["C"] == pred else "X1"))
        Sq = u["sq"]; x0 = min(a for a, b in Sq); y0 = min(b for a, b in Sq); x1 = max(a for a, b in Sq) + 1; y1 = max(b for a, b in Sq) + 1
        n = x1 - x0
        if not (y1 - y0 == n and len(Sq) == n * n): bad.append(("A not a square block", q.C, lab)); continue
        vs, _ = AO.vi0(QA); lv = [vs[m] for m, p in enumerate(QA.P) if p[0] == 0][0]
        if not (lv[0] == 0 or lv[1] == 0): bad.append(("line vector not axis-parallel", q.C, lab, lv)); continue
        # sides: (name, outward normal, outside squares in order, interior vertices between consecutive squares)
        sides = [("E", (1, 0), [(x1, y) for y in range(y0, y1)], [(x1, y) for y in range(y0 + 1, y1)]),
                 ("W", (-1, 0), [(x0 - 1, y) for y in range(y0, y1)], [(x0, y) for y in range(y0 + 1, y1)]),
                 ("N", (0, 1), [(x, y1) for x in range(x0, x1)], [(x, y1) for x in range(x0 + 1, x1)]),
                 ("S", (0, -1), [(x, y0 - 1) for x in range(x0, x1)], [(x, y0) for x in range(x0 + 1, x1)])]
        fullout_line = 0; pat_line = []; pat_non = []; changes_here = set()
        for nm, nrm, osq, iv in sides:
            linef = (nrm[0] * lv[1] - nrm[1] * lv[0]) == 0
            seq = [frozenset(own.get(s, {"out"})) for s in osq]
            ch = 0; ovch = 0
            for k_, v in enumerate(iv):
                a, b = seq[k_], seq[k_ + 1]
                if a == b: continue
                if len(a) == 1 and len(b) == 1 and "out" not in a and "out" not in b: ch += 1; changes_here.add(v)
                elif (len(a) > 1 or len(b) > 1): ovch += 1
            pieces = set().union(*seq) - {"out"}
            meets2 = len(pieces) >= 2
            kind = "line-facing" if linef else "non-line"
            st[(kind, "single-piece changes", ch)] += 1
            if ovch: st[(kind, "overlap-involving changes", ovch)] += 1
            st[(kind, "(S) side meets >= 2 pieces", meets2)] += 1
            if linef:
                if all(s_ == frozenset({"out"}) for s_ in seq): fullout_line += 1
                pat_line.append(tuple(sorted({role(L_) for L_ in pieces})) + (("out",) if any("out" in s_ for s_ in seq) else ()))
            else:
                pat_non.append(tuple(sorted({role(L_) for L_ in pieces})) + (("out",) if any("out" in s_ for s_ in seq) else ()))
        st[("A: line-facing sides entirely out", fullout_line)] += 1
        st[("pattern", tuple(sorted(pat_line)), tuple(sorted(pat_non)))] += 1
        jA = {v for (v, B) in junc if B == lab}
        st[("junctions of A == change vertices on A's sides (identity)", jA == changes_here)] += 1
        st["junctions (A two-square owner)"] += len(jA)
        if jA != changes_here: bad.append(("junction/change mismatch", q.C, lab, sorted(jA ^ changes_here)[:3]))
for k_ in sorted(st, key=str): print(k_, st[k_])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
