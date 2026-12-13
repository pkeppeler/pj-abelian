"""R23 (referee_24 sec. 11): discrimination of gen_catalog's pattern comparison for the circle Hessians of the 7801
catalogue. Since all 468 matched, the data pattern equals the generated one up to orientation and translation, so the
statistics are computed on the generated pattern: (i) forced = two value levels with a single minority cell (then the
pattern is fixed by the lattice, which is a function of A, and any shuffle matches); (ii) null rate = fraction of
random permutations of the values over a fundamental domain that pass gen_catalog's own search (8 orientations x
all translations). Cell weights from lines/L15/results/patterns.json.gz (cells summed over L15's widths).
usage (cwd lines/L29): python3 gen_null_7801.py ../L23/annals_odo.py results/gen_catalog_7801.txt [nshuffle]
"""
import sys, os, json, gzip, random, importlib.util
from fractions import Fraction as Fr
from collections import Counter
spec = importlib.util.spec_from_file_location("ao", sys.argv[1]); ao = importlib.util.module_from_spec(spec)
txt = sys.argv[2]; NS = int(sys.argv[3]) if len(sys.argv) > 3 else 40
sys.argv = [sys.argv[0]]; spec.loader.exec_module(ao)
rows = json.loads(open(txt).read().split("circle rows: ", 1)[1].split("\n", 1)[0])
pj = json.load(gzip.open(os.path.join(os.path.dirname(os.path.abspath(txt)), "../../L15/results/patterns.json.gz")))
wt = {tuple(c["A"]): c["cells"] for c in pj["catalogue"]}
K = max(r["c0"] for r in rows)
quads = ao.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = ao.unit_quad(C)
        return units[C]
    return quads[C]
built = {}; stats = Counter()
def odo(C):
    if C in built: return built[C]
    q = quads[C]
    for Pc in q.P:
        if Pc[0] > 1: odo(Pc)
    ao.build(q, get, stats)
    fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
    lap, g = ao.global_check(q, stats, fd); vs, as_ = ao.vi0(q)
    built[C] = (lap, vs); return built[C]
keys = {}
for C in quads: keys.setdefault((C[0], C[1][0]), []).append(C)
S8 = [((sx, 0), (0, sy)) for sx in (1, -1) for sy in (1, -1)] + [((0, sx), (sy, 0)) for sx in (1, -1) for sy in (1, -1)]
rng = random.Random(24)
out = []; agg = Counter()
for r in rows:
    a, b, c = (Fr(x) for x in r["A"]); c0 = r["c0"]
    w1 = c0 * (a - b); w2 = c0 * 2 * c
    if r["transpose"]: w1 = -w1
    C = [C for C in keys.get((c0, int(w1)), []) if (C[1][1] - int(w2)) % (2 * c0) == 0][0]
    lap, vs = odo(C)
    det = vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0]
    def key(x):
        a_ = Fr(x[0] * vs[1][1] - x[1] * vs[1][0], det); b_ = Fr(vs[0][0] * x[1] - vs[0][1] * x[0], det)
        return (a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator))
    gp = {}; rep = {}
    for x, v in lap.items():
        k = key(x); gp[k] = v + 2; rep.setdefault(k, x)
    pts = list(rep.values()); dv = [gp[key(x)] for x in pts]; tl = list(lap.keys())
    cnt = Counter(dv); forced = len(cnt) <= 2 and min(cnt.values()) == 1
    def search(vals):
        for Sm in S8:
            for t in tl:
                if all(gp.get(key((Sm[0][0]*x + Sm[0][1]*y + t[0], Sm[1][0]*x + Sm[1][1]*y + t[1]))) == v for (x, y), v in zip(pts, vals)):
                    return True
        return False
    assert search(dv)
    hits = 0
    if not forced:
        for _ in range(NS):
            sh = dv[:]; rng.shuffle(sh); hits += search(sh)
    rate = 1.0 if forced else hits / NS
    w = wt.get(tuple(r["A"]), 0)
    out.append(dict(A=r["A"], c0=c0, forced=forced, null_rate=rate, cells_L15=w))
    agg["n"] += 1; agg["forced_n"] += forced; agg["w"] += w; agg["forced_w"] += w * forced
    agg["null_ge_0.05_n"] += rate >= 0.05; agg["null_ge_0.05_w"] += w * (rate >= 0.05)
    agg["null_0_n"] += rate == 0
for o in out: print(json.dumps(o))
print("SUMMARY", json.dumps(dict(agg)), "forced curvatures:", sorted(Counter(o["c0"] for o in out if o["forced"]).items()))
