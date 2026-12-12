import sys, time, pickle
sys.path.insert(0, __import__("os").environ.get("REPO", "../../../..") + "/lines/L11")
# ys_base: ystrict_proof.py up to Part 3's main loop, with its log redirected to ./ys_base.log
_src = open(__import__("os").environ.get("REPO", "../../../..") + "/lines/L11/ystrict_proof.py").read()
_src = _src[:_src.index("\nTOT = 0")].replace('os.path.join(HERE, "ystrict_proof.log")', '"ys_base.log"')
exec(_src)
REC = []
_orig = C2.positive
def pos(p, s0=F(0), s1=F(1), w0=F(0), w1=F(1), open_edges=frozenset()):
    c0 = C2.cells; t0 = time.time()
    res = _orig(p, s0, s1, w0, w1, open_edges=open_edges)
    REC.append(dict(p=str(red(p)), box=(s0, s1, w0, w1), oe=open_edges, res=res, cells=C2.cells - c0, dt=time.time()-t0))
    return res
C2.positive = pos
k = 0
open_edges = frozenset({("s", 0), ("s", 1), ("w", 0)})
fans = {}
for key in "PLR":
    opts = sorted([(margin(tests_valid(*fan(key, c), pair), k), c, pair) for c in range(NV) for pair in range(NV - 3)], reverse=True)
    for (mg, c, pair) in opts[:6]:
        if certify_relation([tests_valid(*fan(key, c), pair)], k) is not None:
            fans[key] = fan(key, c); print(key, NAMES[key][c]); break
rels = [("S1", "Z", "L", "out"), ("S3", "gLam", "P", "in"), ("S3", "gLmb", "P", "in"), ("S3", "gRam", "P", "in"), ("S3", "gRmb", "P", "in")]
OUT = {}
for (lab, pnt, cont, how) in rels:
    v, Vs = fans[cont]
    cands = outside_cands(pnt, v, Vs) if how == "out" else inside_cands(pnt, v, Vs)
    REC.clear()
    # record the winning certificate too
    n = certify_strict(cands, k, open_edges)
    good = [r for r in REC if r["res"]]
    print(lab, pnt, cont, "boxes", n, "positive calls", len(REC), "ok", len(good))
    OUT[(lab, pnt, cont)] = (fans[cont], list(REC))
pickle.dump(dict(OUT=OUT, NAMES=NAMES, fans=fans), open("ys_leaves.pkl", "wb"))
