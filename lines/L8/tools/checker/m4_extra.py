"""Winding-free certificates for the 11 S1-S4 relation-pieces: per-triangle avoidance (outside) or one/two triangles
(inside), each test on the whole box. Output extra.pkl."""
import sys, pickle
sys.path.insert(0, "__REPO__/lines/L11")
exec(open("ys_base2.py").read())
D = pickle.load(open("m4_rec.pkl", "rb")); REC = D["REC"]; FANS = D["FANS"]
def ctype(r):
    st, nn = r["strict"], r["nonneg"]; kind = r["rel"][1]
    if kind in ("S1", "S2", "S4"): return "line" if (len(st) == 1 and nn) else "region"
    if kind == "S3": return "tri" if len(st) == 3 else ("two" if len(st) == 4 and nn else "near")
BOX = (F(0), F(1), F(0), F(1))
out = []
for r in REC:
    if r["rel"][1] not in ("S1", "S2", "S3", "S4") or ctype(r) not in ("region", "near"): continue
    k = r["k"]; lab, pnt, cont = r["rel"][1:]
    v, Vs = FANS[k][0][cont]
    oe = {("s", 0), ("s", 1)}
    if k == 0: oe |= {("w", 0), ("w", 1)}
    if k == NB - 1: oe.add(("w", 1))
    oe = frozenset(oe)
    CUR.clear(); CUR.update(FANS[k][1])
    ok1 = lambda tests: all(strict_ok(t, k, BOX, oe) for t in tests)
    if ctype(r) == "region":
        tris = []
        for j in range(len(Vs) - 1):
            tri = (v, Vs[j], Vs[j + 1]); found = None
            for e in range(3):
                t = ("o", tri[e], tri[(e + 1) % 3], pnt, -1)
                if ok1([t]): found = (e, t); break
            D_t = ("o", v, Vs[j], Vs[j + 1], 1)
            assert found and ok1([D_t]), (r["rel"], j)
            tris.append((j, found[0], found[1], D_t))
        out.append(dict(rel=r["rel"], k=k, kind="avoid", tris=tris, v=v, Vs=Vs, strict=[x[2] for x in tris] + [x[3] for x in tris]))
    else:
        got = None
        for i in range(len(Vs) - 1):
            ts = [("o", v, Vs[i], pnt, 1), ("o", Vs[i], Vs[i + 1], pnt, 1), ("o", Vs[i + 1], v, pnt, 1)]
            if ok1(ts): got = ("tri", ts); break
        if not got:
            for i in range(len(Vs) - 2):
                ts = [("o", v, Vs[i], pnt, 1), ("o", v, Vs[i + 2], pnt, -1), ("o", Vs[i], Vs[i + 1], pnt, 1), ("o", Vs[i + 1], Vs[i + 2], pnt, 1)]
                if ok1(ts): got = ("two", ts); break
        assert got, r["rel"]
        out.append(dict(rel=r["rel"], k=k, kind=got[0], strict=got[1], v=v, Vs=Vs))
    print(out[-1]["rel"], out[-1]["kind"], len(out[-1]["strict"]))
pickle.dump(out, open("extra.pkl", "wb"))
