"""R26 (docs/referee_27.md sec. 1.3): independent check of JC 2.52's 'Setting' and 'Points' on real tiles.
For every generic C0 <= K (no line parent, at most one unit parent), with T0's level-1 subtiles from L27's full_world
(read-only import; non-degenerate pieces only):
  J   = vertices x of T0 whose four squares lie in T0 and are owned by three distinct level-1 subtiles, each square by
        exactly one (JC 2.52 'junction'),
  AMB = vertices whose four squares lie in T0, some square with 0 or >= 2 level-1 owners, and >= 3 owners in all
        (a junction whose ownership would be ambiguous),
  K3  = vertices x with all four squares in T0 and exactly 3 level-1 subtiles having x on their boundary (LAP's k = 3).
Gates (exit 1 on any failure): |J| = 4 for every circle; AMB empty; J = K3; at every J the two-square subtile A owns
two EDGE-ADJACENT squares and exactly one neighbour y of x lies outside T(A); at every c4 = 0 centre each of T1+-
owns exactly two squares, edge-adjacent, with exactly one exit y. Non-vacuity: every (order, unit-parent) class
{annals, mirror} x {0, 1} occurs with junctions, and some c4 = 0 centre occurs.
--mutant: count 'junctions' as points with >= 2 distinct owners (a wrong definition); the |J| = 4 gate must fail.
Usage: python3 r27_junction_scope.py K [--mutant]"""
import sys, os
from collections import Counter
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
if os.environ.get("R27_REPO"): REPO = os.environ["R27_REPO"]
sys.path.insert(0, os.path.join(REPO, "lines", "L27")); sys.path.insert(0, os.path.join(REPO, "lines", "L24"))
from boundary_check import full_world
from l24common import build_all, sqs_at
from annals_odo import verts_of, N4, ga

K = int(sys.argv[1]); MUT = "--mutant" in sys.argv
quads, units, globs, laps, fd, get = build_all(K)
st = Counter(); bad = []
def order(q):
    c = [p[0] for p in q.P]
    return "annals" if c[0] > c[1] > c[2] else ("mirror" if c[0] > c[2] > c[1] else "other:%s" % (c,))
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    nunit = sum(1 for p in q.P if p[0] == 1); cls = (order(q), nunit)
    W = full_world(q, (0, 0), (0, 0), 0)
    subs = [i for i, p in enumerate(W) if p["pid"] == 0]
    V = {i: set(verts_of(W[i]["sq"])) for i in subs}
    J = []; K3 = []
    for x in verts_of(q.sq):
        sq4 = sqs_at(x)
        if not all(s in q.sq for s in sq4): continue
        own = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
        allo = {i for o in own.values() for i in o}
        uniq = all(len(o) == 1 for o in own.values())
        if MUT:
            if uniq and len(allo) >= 2: J.append((x, own))
        elif uniq and len(allo) == 3: J.append((x, own))
        elif not uniq and len(allo) >= 3: bad.append(("AMB", q.C, x)); st["AMB"] += 1
        kb = [i for i in subs if x in V[i] and not all(s in W[i]["sq"] for s in sq4)]
        if len(kb) == 3: K3.append(x)
    st[("junctions per circle", len(J))] += 1
    if len(J) != 4: bad.append(("count", q.C, len(J)))
    if not MUT and sorted(x for x, _ in J) != sorted(K3): bad.append(("J != K3", q.C)); st["J != K3"] += 1
    if J: st[("class with junctions",) + cls] += 1
    for x, own in J:
        cnt = Counter(o[0] for o in own.values())
        for Ai, m in cnt.items():
            if m != 2: continue
            s2 = [s for s, o in own.items() if o[0] == Ai]
            adj = abs(s2[0][0] - s2[1][0]) + abs(s2[0][1] - s2[1][1]) == 1
            ys = [ga(x, e) for e in N4 if ga(x, e) not in V[Ai]]
            st[("junction A: edge-adjacent pair", adj, "exits", len(ys))] += 1
            if not adj or len(ys) != 1: bad.append(("junction A shape", q.C, x, adj, len(ys)))
    c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
    if c4 == 0 and q.D[0] % 2 == 0 and q.D[1] % 2 == 0:
        x = (q.D[0] // 2, q.D[1] // 2); sq4 = sqs_at(x)
        own = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
        cnt = Counter(i for o in own.values() for i in o)
        twos = [i for i, m in cnt.items() if m == 2]
        st[("centre: subtiles owning exactly 2", len(twos), "squares uniquely owned", all(len(o) == 1 for o in own.values()))] += 1
        if len(twos) != 2 or not all(len(o) == 1 for o in own.values()): bad.append(("centre owners", q.C))
        for Ai in twos:
            s2 = [s for s, o in own.items() if Ai in o]
            adj = abs(s2[0][0] - s2[1][0]) + abs(s2[0][1] - s2[1][1]) == 1
            ys = [ga(x, e) for e in N4 if ga(x, e) not in V[Ai]]
            st[("centre A: edge-adjacent pair", adj, "exits", len(ys), "A circle", "T1" if W[Ai]["C"] == q.P[0] else "other")] += 1
            if not adj or len(ys) != 1: bad.append(("centre A shape", q.C, adj, len(ys)))
    elif c4 == 0: st["c4 = 0 with non-integral centre"] += 1
need = [("class with junctions", o, u) for o in ("annals", "mirror") for u in (0, 1)]
gates = {"every circle has exactly 4 junctions": not any(b[0] == "count" for b in bad),
         "no ambiguous (overlap) junction": st["AMB"] == 0,
         "J = LAP k = 3 points": st["J != K3"] == 0,
         "A shape (edge-adjacent pair, one exit) at junctions and centres": not any("shape" in b[0] or b[0] == "centre owners" for b in bad),
         "non-vacuity: all 4 (order, unit-parent) classes witnessed": all(st[k] > 0 for k in need),
         "non-vacuity: some c4 = 0 centre": any(k[0] == "centre: subtiles owning exactly 2" for k in st if isinstance(k, tuple))}
out = ["r27_junction_scope.py K = %d%s" % (K, " MUTANT" if MUT else "")]
out += ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
out += ["  first bad: %s" % (b,) for b in bad[:6]]
out += ["GATE %s: %s" % (g, "PASS" if v else "FAIL") for g, v in gates.items()]
OK = all(gates.values()); out.append("RESULT " + ("PASS" if OK else "FAIL"))
print("\n".join(out)); sys.exit(0 if OK else 1)
