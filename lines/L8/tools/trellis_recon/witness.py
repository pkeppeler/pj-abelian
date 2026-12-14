import sys; sys.path.insert(0, sys.argv[1])
from collections import Counter
import annals_odo as AO
quads = AO.enumerate_quads(12); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
print("c=4 circles:", [C for C in quads if C[0]==4])
for C in sorted(quads, key=lambda c: c[0]):
    q = quads[C]; AO.build(q, get, Counter())
    if C[0] != 4: continue
    print("C0", C, "parents", q.P)
    h = q.h
    for (x,y) in sorted(q.sq):
        md = h[(x+1,y+1)]-h[(x+1,y)]-h[(x,y+1)]+h[(x,y)]
        owners = [ (u["lab"], u.get("C")) for u in q.subs if not u["deg"] and (x,y) in u["sq"]]
        print("  cell", (x,y), "mixed diff", md, "owners", owners)
    print("  sub keys", sorted(q.subs[0].keys()))
for C in [(4,(1,4)),(4,(7,4))]:
    q = quads[C]; v21,v32,v13 = q.v
    gi = AO.gi
    V = {(2,1):v21,(3,2):v32,(1,3):v13}
    print(C, "P=",q.P, "v21,v32,v13 =", q.v)
    for (i,j,k) in ((1,2,3),(2,3,1),(3,1,2)):
        if q.P[i-1][0] != 1: continue
        print("  string of C%d=%s: T- - R- = v_%d%d = %s ; R+ - T- = i v_%d%d = %s" % (i, q.P[i-1], j,i, V[(j,i)], i,k, gi(V[(i,k)]) if (i,k) in V else "n/a(reverse pair)"))
