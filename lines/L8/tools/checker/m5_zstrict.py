"""Strict orientation tests for the hexagon Z on each piece: sg*orient(Z_i, Z_(i+1), Z_(i+2)) > 0 (whole box)."""
import sys, pickle
sys.setrecursionlimit(100000)
import lring as R, lchk as C
P = pickle.load(open("m4_pieces.pkl", "rb")); HL, canon = P["HL"], P["canon"]
pieces = pickle.load(open("m4_pieces2.pkl", "rb"))
WS = pickle.load(open("m4_wsign.pkl", "rb"))
IP = pickle.load(open("m4_inst.pkl", "rb")); out = IP["out"]
TT = ["Z", "ca", "ZL", "cm", "ZR", "cb"]
def key(o): return (o["k"], tuple(o["names"]), o["sg"], o["box"], o["kind"])
have = {key(o): i for i, o in enumerate(out)}
ZS = {}
for k, pc in sorted(pieces.items()):
    res = []
    for i in range(6):
        a, b, x = TT[i], TT[(i + 1) % 6], TT[(i + 2) % 6]
        names = (a, b, a, x); got = None
        for sg in (1, -1):
            kk = (k, names, sg, (0, 0, 0, 0), "P")
            if kk in have: got = (sg, have[kk]); break
            e = 1
            for nm in names:
                rl = canon[nm].split(); e *= WS[(rl[0], int(rl[1]))]
            Cp = R.mul(R.const(R.ofInt(sg * e)), R.crossP4(*sum((HL[nm] for nm in names), [])))
            Pp = R.subst2q(pc["A"], pc["B"], pc["D"], Cp)
            tr = C.find_tree(R.toQT(Pp), (True, True, pc["ow0"], pc["ow1"]), 0, 0, 0, 0, True, maxd=10)
            if tr is not None:
                out.append(dict(k=k, names=names, roles=[canon[nm] for nm in names], sg=sg, e=e, box=(0, 0, 0, 0),
                                kind="P", tree=C.tree_lean(tr), rels=[(k, "Zstrict", i)], ds=R.degS(Pp), dw=R.degW(Pp)))
                have[kk] = len(out) - 1; got = (sg, len(out) - 1); break
        res.append(got)
        print(k, i, got); sys.stdout.flush()
    ZS[k] = res
pickle.dump(IP, open("m4_inst.pkl", "wb")); pickle.dump(ZS, open("zstrict.pkl", "wb"))
print("total", len(out))
