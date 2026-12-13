import sys, pickle
sys.path.insert(0, "__REPO__/lines/L11")
exec(open("ys_base2.py").read())
exec(open("ys_main2.py").read().split("TOT = 0")[0])  # nothing (defs are in base2) 
D = pickle.load(open("m4_rec.pkl", "rb")); REC = D["REC"]; FANS = D["FANS"]
def ctype(r):
    st, nn = r["strict"], r["nonneg"]; kind = r["rel"][1]
    if kind in ("S1", "S2", "S4"): return "line" if (len(st) == 1 and nn) else "region"
    if kind == "S3": return "tri" if len(st) == 3 else ("two" if len(st) == 4 and nn else "near")
targets = [r for r in REC if r["rel"][1] in ("S1","S2","S3","S4") and ctype(r) in ("region", "near")]
print(len(targets))
for r in targets:
    k = r["k"]; lab, pnt, cont = r["rel"][1:]
    v, Vs = FANS[k][0][cont]
    oe = {("s",0),("s",1)}
    if k == 0: oe |= {("w",0),("w",1)}
    if k == NB-1: oe.add(("w",1))
    oe = frozenset(oe)
    CUR.clear(); CUR.update(FANS[k][1])
    if ctype(r) == "region":
        # per fan triangle j: p strictly outside one of its three edges (each triangle certified separately, splits allowed)
        ok = True
        for j in range(len(Vs) - 1):
            tri = (v, Vs[j], Vs[j+1])
            cands = [([("o", tri[e], tri[(e+1) % 3], pnt, -1)], []) for e in range(3)]
            n = certify_strict(cands, k, oe)
            if n is None: ok = False; break
        print(r["rel"], "region -> per-triangle avoidance:", ok)
    else:
        C = []
        for i in range(len(Vs) - 1):
            C.append(([("o", v, Vs[i], pnt, 1), ("o", Vs[i], Vs[i+1], pnt, 1), ("o", Vs[i+1], v, pnt, 1)], []))
        for i in range(len(Vs) - 2):
            C.append(([("o", v, Vs[i], pnt, 1), ("o", v, Vs[i+2], pnt, -1), ("o", Vs[i], Vs[i+1], pnt, 1),
                       ("o", Vs[i+1], Vs[i+2], pnt, 1)], []))
        n = certify_strict(C, k, oe)
        print(r["rel"], "near -> one/two triangles with splits:", n)
