import sys, pickle
sys.setrecursionlimit(100000)
import lring as R, lchk as C
from fractions import Fraction as F
P = pickle.load(open("m4_pieces.pkl", "rb")); HL, canon = P["HL"], P["canon"]
pieces = pickle.load(open("m4_pieces2.pkl", "rb"))
WS = pickle.load(open("m4_wsign.pkl", "rb"))
IP = pickle.load(open("m4_inst.pkl", "rb")); out = IP["out"]
EX = pickle.load(open("extra.pkl", "rb"))
def key(o): return (o["k"], tuple(o["names"]), o["sg"], o["box"], o["kind"])
have = {key(o): i for i, o in enumerate(out)}
added = 0
for ex in EX:
    k = ex["k"]; pc = pieces[k]; idxs = []
    for tst in ex["strict"]:
        _, a, b, x, sg = tst; names = (a, b, a, x)
        kk = (k, names, sg, (0, 0, 0, 0), "P")
        if kk not in have:
            e = 1
            for nm in names:
                rl = canon[nm].split(); e *= WS[(rl[0], int(rl[1]))]
            cross = R.crossP4(*sum((HL[nm] for nm in names), []))
            Cp = R.mul(R.const(R.ofInt(sg * e)), cross)
            Pp = R.subst2q(pc["A"], pc["B"], pc["D"], Cp)
            tr = C.find_tree(R.toQT(Pp), (True, True, pc["ow0"], pc["ow1"]), 0, 0, 0, 0, True, maxd=10)
            assert tr is not None, (ex["rel"], tst)
            out.append(dict(k=k, names=names, roles=[canon[nm] for nm in names], sg=sg, e=e, box=(0, 0, 0, 0), kind="P",
                            tree=C.tree_lean(tr), rels=[ex["rel"]], ds=R.degS(Pp), dw=R.degW(Pp)))
            have[kk] = len(out) - 1; added += 1
        idxs.append(have[kk])
    ex["idx"] = idxs
pickle.dump(IP, open("m4_inst.pkl", "wb")); pickle.dump(EX, open("extra.pkl", "wb"))
print("added", added, "total", len(out))
