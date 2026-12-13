import sys, pickle, time
from fractions import Fraction as Fr
from collections import Counter
sys.setrecursionlimit(100000)
import lring as R, lchk as C
D = pickle.load(open("m4_pieces.pkl", "rb")); pieces, HL, canon = D["pieces"], D["HL"], D["canon"]
WS = pickle.load(open("m4_wsign.pkl", "rb"))
for k, pc in pieces.items():
    pc["A"] = R.mul(pc["Qd"], pc["Qd"]); pc["B"] = R.mul(pc["Qn"], pc["Qd"]); pc["D"] = R.mul(pc["Qn"], pc["Qn"])
REC = pickle.load(open("m4_rec.pkl", "rb"))["REC"]
inst = {}
for r in REC:
    for kind, lst in (("P", r["strict"]), ("N", r["nonneg"])):
        for tst in lst:
            key = (r["k"], tst, r["box"], kind)
            inst.setdefault(key, []).append(r["rel"])
def dy(x0, x1):
    w = x1 - x0; kk = 0
    while Fr(1, 2**kk) != w: kk += 1
    a = x0 * 2**kk; assert a.denominator == 1
    return int(a), kk
out = []; fails = []; T0 = time.time()
cache = {}
for n, ((k, tst, box, kind), rels) in enumerate(sorted(inst.items(), key=lambda x: str(x[0]))):
    if tst[0] == "o": _, a, b, x, sg = tst; names = (a, b, a, x)
    else: _, a, b, c, d, sg = tst; names = (a, b, c, d)
    pc = pieces[k]
    ka, kk = dy(box[0], box[1]); kb, kl = dy(box[2], box[3])
    key = names
    if key not in cache:
        e = 1
        for nm in names:
            rl = canon[nm].split(); e *= WS[(rl[0], int(rl[1]))]
        args = sum((HL[nm] for nm in names), [])
        cross = R.crossP4(*args)
        cache[key] = (e, cross)
    e, cross = cache[key]
    if e is None: fails.append(("wsign", k, tst, box)); continue
    Cp = R.mul(R.const(R.ofInt(sg*e)), cross)
    assert R.rowsLe(2, Cp)
    P = R.subst2q(pc["A"], pc["B"], pc["D"], Cp)
    oe = (True, True, pc["ow0"], pc["ow1"])
    tr = C.find_tree(R.toQT(P), oe, ka, kk, kb, kl, kind == "P", maxd=10)
    if tr is None: fails.append(("tree", k, tst, box, kind)); continue
    out.append(dict(k=k, names=names, roles=[canon[nm] for nm in names], sg=sg, e=e, box=(ka, kk, kb, kl), kind=kind,
                    tree=C.tree_lean(tr), rels=rels, ds=R.degS(P), dw=R.degW(P)))
    if n % 200 == 0: print(n, f"{time.time()-T0:.0f}s"); sys.stdout.flush()
print("instances", len(out), "fails", len(fails), f"{time.time()-T0:.0f}s")
print(Counter(o["tree"] != ".leaf" for o in out))
print("max ds", max(o["ds"] for o in out), "mean", sum(o["ds"] for o in out)/len(out))
for f in fails[:10]: print(f)
pickle.dump(dict(out=out, fails=fails), open("m4_inst.pkl", "wb"))
pickle.dump(pieces, open("m4_pieces2.pkl", "wb"))
