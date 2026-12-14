"""Check, on our annals_odo build, the TileOdometer.decompose side conditions not asserted by annals_odo itself:
 CENT  D0 (formula) == doubled actual centroid of allsq (Trellis TileCentroid from cells)
 LINEPT line-piece point pt lies in verts(allsq) (= domain of h0)  [Trellis hfoot/hdom for the line constructor]
 SQ    squares-with-4-corners-in-domain (Trellis PartialOdometerSquares) == cells, for h0 and canonical tiles
 SLOPE_T Trellis-style slope (over domain squares) of h0 == sigma"""
import sys, time; sys.path.insert(0, sys.argv[1])
from collections import Counter
from fractions import Fraction as Fr
import annals_odo as AO
K = int(sys.argv[2]); t0=time.time()
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
st = Counter(); bad = []
def dsq(h):
    D = set(h); return {(x,y) for (x,y) in D if (x+1,y) in D and (x,y+1) in D and (x+1,y+1) in D}
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    AO.build(q, get, Counter()); st["circles"] += 1
    n = len(q.sq); sx = sum(2*x+1 for x,y in q.sq); sy = sum(2*y+1 for x,y in q.sq)
    if (Fr(sx, n), Fr(sy, n)) != (q.D[0], q.D[1]): st["CENT fail"] += 1; bad.append(("CENT", q.C))
    V = AO.verts_of(q.sq)
    if set(q.h) != V: st["domain != verts"] += 1
    for u in q.subs:
        if u["deg"]:
            st["line pieces"] += 1
            if u["pt"] not in V: st["LINEPT fail"] += 1; bad.append(("LINEPT", q.C, u["lab"]))
    S = dsq(q.h)
    if S != q.sq:
        st["SQ: domain squares != cells"] += 1
        if AO.slope(q.h, S) != q.S: st["SLOPE_T fail"] += 1; bad.append(("SLOPE_T", q.C))
print(dict(st), bad[:10], "%.1fs" % (time.time()-t0))
