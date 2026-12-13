"""L20 step 2: cross-check the general tiles and the Lemma 10.3 Laplacian pattern against the independent tile-free
odometer of lines/L13/odometer_cert_general.py (least-action stabilisation on the torus Z^2 / L_C).

For every circle C of B with 1 < curvature <= K in one vertical period (Ford, mirrored Ford, gasket, Diamond, ...):
  (1) gtiles.build_all checks: |T_C| = c, T_C a disc, 90-degree symmetric, Lambda_C in L_C, det = c, translates disjoint;
  (2) the pattern P (Lemma 10.3 inside, 1 on dT_C) is well defined on Z^2 / Lambda_C: every torus class is hit by the
      footprint and all hits agree; Lambda_C = L_C (index 1);
  (3) sum of P over a period = c * trace(A_C) = 1;
  (4) P equals, up to a translation, the Laplacian of the stabilised odometer of odometer_cert_general.py.
Usage: python3 crosscheck.py K     (exit status nonzero on any failure). Log: crosscheck.log
"""
import sys, os
from fractions import Fraction as F
import gtiles as G
import certodo as CO
HERE = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]) if len(sys.argv) > 1 else 150
out = open(os.path.join(HERE, "crosscheck.log"), "w")
def log(*a):
    t = " ".join(str(v) for v in a); print(t, flush=True); out.write(t + "\n"); out.flush()

def classify(C):
    c, w = C; x = F(w[0], c)
    if x == F(1, c) or x == 2 - F(1, c): return "Ford"
    return "gasket"

nodes = G.build_all(K)
log(f"crosscheck.py: circles of B with 1 < c <= {K} in one vertical period: {len(nodes)} (tile checks (1) passed)")
fails = []; counts = {}
for C in sorted(nodes):
    nd = nodes[C]; c = nd.c
    P = G.periodic_lap(nd)
    par = G.placed_vertex_parity(nd)
    Pi = {((x[0] - par[0]) // 2, (x[1] - par[1]) // 2): v for x, v in P.items()}
    res = CO.stabilised(CO.A_of(c, F(C[1][0], c), F(C[1][1], c)))
    if res is None: fails.append((C, "no stabilised odometer")); continue
    o, T, L = res
    cls = {}
    bad = False
    for x, v in Pi.items():
        r = o.red(x)
        if cls.setdefault(r, v) != v: bad = True
    if bad or len(cls) != c: fails.append((C, "pattern not well defined on Z^2/L_C", len(cls))); continue
    if sum(cls.values()) != 1: fails.append((C, "period sum", sum(cls.values()))); continue
    hit = None
    for t in T:
        if all(L[o.red((r[0] + t[0], r[1] + t[1]))] == v for r, v in cls.items()):
            hit = t; break
    if hit is None: fails.append((C, "pattern != Lap of the certified odometer up to translation")); continue
    kind = classify(C); counts[kind] = counts.get(kind, 0) + 1
    ks = sorted(set(nd.lap.values()))
    log(f"  {kind:6s} c={c:4d} w={C[1]}: tile ok, Lambda = L_C, Lap values {ks}, matches certified odometer (shift {hit})")
# coverage: the gasket circles certified by L13 (gasket_circles.py enumeration, x < 1 side, mod vertical period 2)
import io, contextlib
gsrc = open(os.path.join(HERE, "..", "L13", "gasket_circles.py")).read()
gsrc = gsrc.replace('out = open(os.path.join(HERE, "gasket_circles.log"), "w")', 'out = io.StringIO()')
gsrc = gsrc.replace('sys.exit(1 if ford_like else 0)', '')
gl = {"__name__": "gc", "__file__": os.path.join(HERE, "..", "L13", "gasket_circles.py"), "io": io}
_argv = sys.argv; sys.argv = ["gc", str(K)]
with contextlib.redirect_stdout(io.StringIO()): exec(gsrc, gl)
sys.argv = _argv
have = {(C[0], F(C[1][0], C[0]), F(C[1][1], C[0]) % 2) for C in nodes}
gk = set(gl["circles"])
miss = gk - have
log(f"  L13 gasket circles of curvature <= {K}: {len(gk)}, all covered above: {not miss}")
if miss: fails.append(("L13 gasket circles missing", sorted(miss)[:5]))
for f in fails: log("  FAIL", f)
log(f"RESULT: {'PASS' if not fails else 'FAIL'} {counts}")
out.close()
sys.exit(1 if fails else 0)
